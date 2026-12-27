#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verification suite for the ZICHAO 2027 website design-replica task package.

Run from anywhere:
    python tests/check.py

Captures the locked desktop (1440) and mobile (390) full-page designs, compares
the reference implementation with the input design PNGs, exercises the filter,
ticket-dialog and mobile-menu interactions, and writes evidence/.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "input" / "reference"
SCREENSHOTS = ROOT / "evidence" / "screenshots"
EVIDENCE = ROOT / "evidence"
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]
BROWSER_CHANNELS = ["msedge", "chrome"]
RESULTS = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))


def load_content() -> dict:
    return json.loads((ROOT / "input" / "content.json").read_text(encoding="utf-8"))


def load_js_content() -> dict:
    text = (ROOT / "reference" / "src" / "content.js").read_text(encoding="utf-8")
    m = re.search(r"window\.ZICHAO_SITE_CONTENT\s*=\s*(\{.*\});\s*$", text, re.S)
    if not m:
        raise ValueError("content.js does not contain window.ZICHAO_SITE_CONTENT")
    return json.loads(m.group(1))


def launch_browser(p):
    last = None
    for channel in BROWSER_CHANNELS:
        try:
            return p.chromium.launch(channel=channel, headless=True)
        except Exception as exc:
            last = exc
    raise RuntimeError(f"no usable browser channel {BROWSER_CHANNELS}: {last}")


def gray_for_ssim(p: Path, size=(256, 320)) -> np.ndarray:
    im = Image.open(p).convert("L").resize(size, Image.Resampling.LANCZOS)
    return np.asarray(im, dtype=np.float64)


def ssim(a: np.ndarray, b: np.ndarray, win: int = 7) -> float:
    from numpy.lib.stride_tricks import sliding_window_view

    p = win // 2
    ap = np.pad(a, p, mode="reflect")
    bp = np.pad(b, p, mode="reflect")
    wa = sliding_window_view(ap, (win, win)).mean(axis=(-1, -2))
    wb = sliding_window_view(bp, (win, win)).mean(axis=(-1, -2))
    wa2 = sliding_window_view(ap * ap, (win, win)).mean(axis=(-1, -2))
    wb2 = sliding_window_view(bp * bp, (win, win)).mean(axis=(-1, -2))
    wab = sliding_window_view(ap * bp, (win, win)).mean(axis=(-1, -2))
    va = wa2 - wa * wa
    vb = wb2 - wb * wb
    cov = wab - wa * wb
    c1 = (0.01 * 255) ** 2
    c2 = (0.03 * 255) ** 2
    s = ((2 * wa * wb + c1) * (2 * cov + c2)) / ((wa * wa + wb * wb + c1) * (va + vb + c2))
    return float(s.mean())


def grid_mae(ref_path: Path, impl_path: Path, size=(16, 20)) -> float:
    a = np.asarray(Image.open(ref_path).convert("RGB").resize(size, Image.Resampling.BOX), dtype=float)
    b = np.asarray(Image.open(impl_path).convert("RGB").resize(size, Image.Resampling.BOX), dtype=float)
    return float(np.abs(a - b).mean())


def make_diff(ref_path: Path, impl_path: Path, out: Path) -> None:
    ref = Image.open(ref_path).convert("RGB")
    imp = Image.open(impl_path).convert("RGB")
    diff = ImageChops.difference(ref, imp)
    w = 360
    h = int(w * ref.height / ref.width)
    panels = [im.resize((w, h), Image.Resampling.LANCZOS) for im in (ref, imp, diff)]
    sheet = Image.new("RGB", (w * 3 + 32, h + 32), "#111318")
    for i, im in enumerate(panels):
        sheet.paste(im, (8 + i * (w + 8), 8))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def make_contact_sheet(paths: list[Path], out: Path) -> None:
    thumbs = [Image.open(p).convert("RGB") for p in paths]
    h = 900
    panels = [im.resize((int(im.width * h / im.height), h), Image.Resampling.LANCZOS) for im in thumbs]
    gap = 24
    w = sum(im.width for im in panels) + gap * (len(panels) - 1) + 48
    sheet = Image.new("RGB", (w, h + 48), "#111318")
    x = 24
    for im in panels:
        sheet.paste(im, (x, 24))
        x += im.width + gap
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def main() -> int:
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    data = load_content()

    required = [
        "TASK.md", "rubric.md", "SOURCES.md", "LICENSE", "identify.py", "README.md",
        "input/content.json", "input/design-brief.md", "input/README.md",
        "input/reference/desktop.png", "input/reference/tablet.png", "input/reference/mobile.png",
        "input/assets/posters/poster-main.png", "input/assets/posters/poster-night.png",
        "input/assets/posters/poster-workshop.png", "input/assets/posters/poster-forum.png",
        "input/assets/posters/prompts.json",
        "reference/index.html", "reference/src/styles.css", "reference/src/app.js",
        "reference/src/content.js", "reference/tools/sync_content.py", "tests/check.py",
    ]
    missing = [p for p in required if not (ROOT / p).exists()]
    check("static.required_files", not missing, f"missing={missing}")
    check("static.content_json_sync", load_js_content() == data, "reference/src/content.js matches input/content.json")

    for name, w, h in VIEWPORTS:
        p = REFERENCE / f"{name}.png"
        ok = p.exists() and Image.open(p).size[0] == w and Image.open(p).size[1] >= h
        check(f"static.reference_{name}", ok, str(Image.open(p).size) if p.exists() else "missing")

    primary = (ROOT / "reference" / "index.html").read_text(encoding="utf-8")
    app_js = (ROOT / "reference" / "src" / "app.js").read_text(encoding="utf-8")
    styles = (ROOT / "reference" / "src" / "styles.css").read_text(encoding="utf-8")
    check("static.reference_not_in_impl", "desktop.png" not in primary + app_js + styles and "tablet.png" not in primary + app_js + styles and "mobile.png" not in primary + app_js + styles, "no full-page design image in implementation")
    check("a11y.focus_visible_css", ":focus-visible" in styles, "focus-visible")
    check("a11y.reduced_motion_css", "prefers-reduced-motion" in styles, "reduced motion")
    check("a11y.skip_link", 'class="skip-link"' in primary and "跳到主内容" in primary, "skip link")
    check("a11y.dialog_semantics", "<dialog" in primary and 'aria-labelledby="dialogTitle"' in primary, "dialog + label")
    check("a11y.form_roles", 'role="alert"' in primary and 'role="status"' in primary, "alert + status")
    check("sources.prompts", (ROOT / "input" / "assets" / "posters" / "prompts.json").exists(), "poster prompts.json")

    with sync_playwright() as p:
        browser = launch_browser(p)
        metrics = {}
        external_requests = []
        console_errors = []
        for name, vw, vh in VIEWPORTS:
            ctx = browser.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=1)
            page = ctx.new_page()
            page.on("request", lambda r: external_requests.append(r.url) if not r.url.startswith(("file:", "data:")) else None)
            page.on("pageerror", lambda e: console_errors.append(str(e)))
            page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
            page.goto((ROOT / "reference" / "index.html").as_uri(), wait_until="load")
            page.wait_for_function("window.__siteReady === true", timeout=60000)
            shot = SCREENSHOTS / f"{name}.png"
            page.screenshot(path=str(shot), full_page=True)
            ref = REFERENCE / f"{name}.png"
            ref_size = Image.open(ref).size
            shot_size = Image.open(shot).size
            check(f"render.{name}.viewport", shot_size[0] == vw and shot_size[1] >= vh, str(shot_size))
            check(f"render.{name}.matches_reference_height", shot_size == ref_size, f"actual={shot_size} ref={ref_size}")
            overflow = page.evaluate("() => ({w: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight, iw: innerWidth, ih: innerHeight})")
            check(f"render.{name}.no_horizontal_overflow", overflow["w"] <= overflow["iw"], str(overflow))
            ref_arr = np.asarray(Image.open(ref).convert("RGB"), dtype=float)
            shot_arr = np.asarray(Image.open(shot).convert("RGB"), dtype=float)
            if ref_arr.shape == shot_arr.shape:
                mae = float(np.abs(ref_arr - shot_arr).mean())
                s = ssim(gray_for_ssim(ref), gray_for_ssim(shot))
                g = grid_mae(ref, shot)
                metrics[name] = {"mae": round(mae, 3), "ssim_256x320": round(s, 5), "grid_mae_16x20": round(g, 3), "size": list(shot_size)}
                check(f"metric.{name}.mae", mae <= 3, f"{mae:.3f} <= 3")
                check(f"metric.{name}.ssim", s >= 0.985, f"{s:.5f} >= 0.985")
                check(f"metric.{name}.grid_mae", g <= 3, f"{g:.3f} <= 3")
            else:
                metrics[name] = {"size": list(shot_size), "shape_mismatch": True}
                check(f"metric.{name}.mae", False, f"shape mismatch {ref_arr.shape} vs {shot_arr.shape}")

            # text / DOM assertions
            doc = page.evaluate("""() => ({
              title: document.title,
              lang: document.documentElement.lang,
              h1: document.querySelector('h1')?.textContent.replace(/\\s+/g, ''),
              h2s: [...document.querySelectorAll('h2')].map(e => e.textContent.trim()),
              nav: [...document.querySelectorAll('#desktopNav a')].map(e => e.textContent.trim()),
              programDates: [...document.querySelectorAll('[data-role="program-date"]')].map(e => e.textContent.trim()),
              programCards: document.querySelectorAll('.program-card').length,
              tickets: [...document.querySelectorAll('.ticket-card')].map(e => e.textContent.replace(/\\s+/g,' ').trim()),
              posterCards: document.querySelectorAll('.poster-card').length,
              footer: document.querySelector('[data-role="footer"]')?.textContent.replace(/\\s+/g,' ').trim(),
              heroDates: document.querySelector('[data-role="hero-dates"]')?.textContent.trim(),
              heroVenue: document.querySelector('[data-role="hero-venue"]')?.textContent.trim(),
              dialogTitle: document.querySelector('#dialogTitle')?.textContent.trim(),
              filterLabels: [...document.querySelectorAll('.filter-btn')].map(e => e.textContent.trim()),
              sectionIds: [...document.querySelectorAll('main section[id]')].map(e => e.id),
              artistCards: document.querySelectorAll('.artist-card').length,
              artistNames: [...document.querySelectorAll('[data-role="artist-name"]')].map(e => e.textContent.trim()),
              artistRoles: [...document.querySelectorAll('.artist-role')].map(e => e.textContent.trim()),
              artistMonograms: [...document.querySelectorAll('.artist-monogram')].map(e => e.textContent.trim()),
              themeText: document.querySelector('#themeToggle')?.textContent.trim(),
              themePressed: document.querySelector('#themeToggle')?.getAttribute('aria-pressed'),
            })""")
            check(f"text.{name}.title", doc["title"] == "字潮 ZICHAO 2027 · 城市字体艺术周", doc["title"])
            check(f"text.{name}.lang", doc["lang"] == "zh-CN", doc["lang"])
            check(f"text.{name}.hero_title", doc["h1"] == "字潮", doc["h1"])
            check(f"text.{name}.h2s", doc["h2s"][:4] == ["日程", "阵容", "预约", "字潮"], str(doc["h2s"]))
            check(f"text.{name}.nav", doc["nav"] == [n["label"] for n in data["nav"]], str(doc["nav"]))
            check(f"text.{name}.program_dates", doc["programDates"] == [i["date"] for i in data["program"]["items"]], str(doc["programDates"]))
            check(f"text.{name}.program_cards", doc["programCards"] == 4, str(doc["programCards"]))
            check(f"text.{name}.poster_cards", doc["posterCards"] == 4, str(doc["posterCards"]))
            check(f"text.{name}.tickets", len(doc["tickets"]) == 4 and all(t["name"] in " ".join(doc["tickets"]) for t in data["tickets"]["items"]), str(doc["tickets"])[:200])
            check(f"text.{name}.hero_dates", doc["heroDates"] == data["event"]["dates"], doc["heroDates"])
            check(f"text.{name}.hero_venue", doc["heroVenue"] == data["event"]["city"], doc["heroVenue"])
            check(f"text.{name}.dialog_title", doc["dialogTitle"] == data["tickets"]["dialogTitle"], doc["dialogTitle"])
            check(f"text.{name}.filters", doc["filterLabels"] == [f["label"] for f in data["program"]["filters"]], str(doc["filterLabels"]))
            check(f"text.{name}.sections", doc["sectionIds"] == ["hero", "program", "artists", "tickets", "about"], str(doc["sectionIds"]))
            check(f"text.{name}.footer", doc["footer"] and data["footer"]["left"] in doc["footer"] and data["footer"]["note"] in doc["footer"], doc["footer"])
            check(f"text.{name}.artists_count", doc["artistCards"] == 4, str(doc["artistCards"]))
            check(f"text.{name}.artist_names", doc["artistNames"] == [a["name"] for a in data["artists"]["items"]], str(doc["artistNames"]))
            check(f"text.{name}.artist_roles", doc["artistRoles"] == [a["role"] for a in data["artists"]["items"]], str(doc["artistRoles"]))
            check(f"text.{name}.artist_monograms", doc["artistMonograms"] == [a["monogram"] for a in data["artists"]["items"]], str(doc["artistMonograms"]))
            check(f"text.{name}.theme_default", doc["themePressed"] == "false" and doc["themeText"] == data["theme"]["toDark"], str(doc["themePressed"]) + " " + doc["themeText"])

            # key boxes
            boxes = page.evaluate("""() => {
              const r = (s) => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.x), Math.round(b.y + scrollY), Math.round(b.width), Math.round(b.height)]; };
              return {header: r('.site-header'), hero: r('#hero'), title: r('.hero-title'), posters: r('#heroPosters'), program: r('#program'), programGrid: r('#programGrid'), artists: r('#artists'), tickets: r('#tickets'), about: r('#about'), footer: r('#siteFooter')};
            }""")
            if name == "desktop":
                check("layout.desktop.header", boxes["header"] and 84 <= boxes["header"][3] <= 86, str(boxes["header"]))
                check("layout.desktop.hero_title", boxes["title"] and boxes["title"][0] <= 80 and boxes["title"][2] >= 500, str(boxes["title"]))
                check("layout.desktop.posters", boxes["posters"] and boxes["posters"][2] >= 500, str(boxes["posters"]))
                check("layout.desktop.program", boxes["program"] and boxes["program"][3] > 600, str(boxes["program"]))
                check("layout.desktop.artists", boxes["artists"] and boxes["artists"][3] > 400, str(boxes["artists"]))
                check("layout.desktop.tickets", boxes["tickets"] and boxes["tickets"][3] > 400, str(boxes["tickets"]))
            elif name == "tablet":
                check("layout.tablet.header", boxes["header"] and 72 <= boxes["header"][3] <= 74, str(boxes["header"]))
                check("layout.tablet.hero_title", boxes["title"] and boxes["title"][2] >= 300, str(boxes["title"]))
                check("layout.tablet.posters", boxes["posters"] and boxes["posters"][2] >= 500, str(boxes["posters"]))
                check("layout.tablet.program", boxes["program"] and boxes["program"][3] > 1000, str(boxes["program"]))
                check("layout.tablet.artists", boxes["artists"] and boxes["artists"][3] > 400, str(boxes["artists"]))
                check("layout.tablet.tickets", boxes["tickets"] and boxes["tickets"][3] > 600, str(boxes["tickets"]))
                check("tablet.menu_button_visible", page.locator("#menuToggle").is_visible(), "menu button")
                check("tablet.desktop_nav_hidden", not page.locator("#desktopNav").is_visible(), "desktop nav hidden")
                check("tablet.program_two_columns", page.evaluate("() => { const c=[...document.querySelectorAll('.program-card')].filter(x=>x.offsetParent); return new Set(c.map(x=>Math.round(x.getBoundingClientRect().x))).size === 2; }"), "program cards two columns")
                check("tablet.ticket_two_columns", page.evaluate("() => new Set([...document.querySelectorAll('.ticket-card')].map(x=>Math.round(x.getBoundingClientRect().x))).size === 2"), "ticket cards two columns")
                check("tablet.artists_two_columns", page.evaluate("() => new Set([...document.querySelectorAll('.artist-card')].map(x=>Math.round(x.getBoundingClientRect().x))).size === 2"), "artist cards two columns")
            else:
                check("layout.mobile.header", boxes["header"] and 68 <= boxes["header"][3] <= 70, str(boxes["header"]))
                check("layout.mobile.hero_title", boxes["title"] and boxes["title"][2] >= 250, str(boxes["title"]))
                check("layout.mobile.program", boxes["program"] and boxes["program"][3] > 1500, str(boxes["program"]))
                check("layout.mobile.artists", boxes["artists"] and boxes["artists"][3] > 500, str(boxes["artists"]))
                check("layout.mobile.tickets", boxes["tickets"] and boxes["tickets"][3] > 800, str(boxes["tickets"]))
                check("mobile.menu_button_visible", page.locator("#menuToggle").is_visible(), "menu button")
                check("mobile.desktop_nav_hidden", not page.locator("#desktopNav").is_visible(), "desktop nav hidden")
                check("mobile.program_one_column", page.evaluate("() => { const c=[...document.querySelectorAll('.program-card')].filter(x=>x.offsetParent); return new Set(c.map(x=>Math.round(x.getBoundingClientRect().x))).size === 1; }"), "program cards single column")
                check("mobile.ticket_one_column", page.evaluate("() => new Set([...document.querySelectorAll('.ticket-card')].map(x=>Math.round(x.getBoundingClientRect().x))).size === 1"), "ticket cards single column")
                check("mobile.artists_one_column", page.evaluate("() => new Set([...document.querySelectorAll('.artist-card')].map(x=>Math.round(x.getBoundingClientRect().x))).size === 1"), "artist cards single column")
            check(f"color.{name}.paper_pixels", (lambda im: (lambda rgb, exp: np.abs(np.median(rgb.reshape(-1,3),axis=0) - np.array([0xF3,0xF0,0xE5])).max() <= 20)(np.asarray(im.crop((0, 0, 20, 20)).convert("RGB"), dtype=float), None))(Image.open(shot)), "paper background")
            ctx.close()

        # interaction checks on desktop
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        page = ctx.new_page()
        page.goto((ROOT / "reference" / "index.html").as_uri(), wait_until="load")
        page.wait_for_function("window.__siteReady === true", timeout=60000)
        page.click('[data-filter="night"]')
        check("filter.night_visible", page.evaluate("() => [...document.querySelectorAll('.program-card')].filter(c => !c.hidden && c.offsetParent).length") == 1, "1 visible")
        check("filter.night_pressed", page.get_attribute('[data-filter="night"]', "aria-pressed") == "true" and page.get_attribute('[data-filter="all"]', "aria-pressed") == "false", "aria-pressed")
        for fid in ["main", "workshop", "forum"]:
            page.click(f'[data-filter="{fid}"]')
            n = page.evaluate("() => [...document.querySelectorAll('.program-card')].filter(c => !c.hidden && c.offsetParent).length")
            check(f"filter.{fid}_visible", n == 1, str(n))
        page.click('[data-filter="all"]')
        check("filter.all_visible", page.evaluate("() => [...document.querySelectorAll('.program-card')].filter(c => !c.hidden && c.offsetParent).length") == 4, "4 visible")
        page.click("#openTicketsTop")
        check("dialog.opens_top", page.evaluate("() => document.querySelector('#ticketDialog').open"), "open")
        check("dialog.default_ticket", page.evaluate("() => document.querySelector('input[name=ticket]:checked')?.value") == "pass", "default pass")
        page.click("#dialogClose")
        check("dialog.close_button", not page.evaluate("() => document.querySelector('#ticketDialog').open"), "closed")
        page.click('[data-ticket="night"]')
        check("dialog.preselect_from_card", page.evaluate("() => document.querySelector('input[name=ticket]:checked')?.value") == "night", "night")
        page.click('#ticketForm button[type="submit"]')
        check("dialog.required_error", page.evaluate("() => !document.querySelector('#guestNameError').hidden"), "error shown")
        page.fill("#guestName", "林同学")
        page.click('#ticketForm button[type="submit"]')
        result = page.evaluate("() => ({visible: !document.querySelector('#dialogResult').hidden, title: document.querySelector('#dialogResultTitle').textContent, text: document.querySelector('#dialogResultText').textContent})")
        check("dialog.success_visible", result["visible"], str(result))
        check("dialog.success_number", bool(re.search(r"ZC-2027-\d{4}$", result["title"])) and "预约成功" in result["title"], result["title"])
        check("dialog.success_content", "林同学" in result["text"] and "夜场票" in result["text"], result["text"])
        page.click("#dialogDone")
        check("dialog.done_closes", not page.evaluate("() => document.querySelector('#ticketDialog').open"), "closed")
        page.click("#openTicketsHero")
        check("dialog.hero_opens", page.evaluate("() => document.querySelector('#ticketDialog').open"), "open")
        page.keyboard.press("Escape")
        check("dialog.escape_closes", not page.evaluate("() => document.querySelector('#ticketDialog').open"), "closed")
        check("keyboard.focus_visible_defined", ":focus-visible" in styles, "css")

        # expert: theme toggle
        bg_light = page.evaluate("() => getComputedStyle(document.body).backgroundColor")
        page.click("#themeToggle")
        check("theme.dark_attr", page.evaluate("() => document.documentElement.dataset.theme === 'dark'"), "dark")
        check("theme.dark_bg", page.evaluate("() => getComputedStyle(document.body).backgroundColor") == "rgb(17, 17, 15)", "dark bg")
        check("theme.dark_label", page.inner_text("#themeToggle").strip() == data["theme"]["toLight"] and page.get_attribute("#themeToggle", "aria-pressed") == "true", page.inner_text("#themeToggle"))
        check("theme.dark_aria", page.get_attribute("#themeToggle", "aria-label") == data["theme"]["ariaDark"], str(page.get_attribute("#themeToggle", "aria-label")))
        page.click("#themeToggle")
        check("theme.light_restored", page.evaluate("() => !document.documentElement.dataset.theme") and page.evaluate("() => getComputedStyle(document.body).backgroundColor") == bg_light and page.inner_text("#themeToggle").strip() == data["theme"]["toDark"], page.inner_text("#themeToggle"))
        check("theme.light_paper", bg_light == "rgb(243, 240, 229)", bg_light)

        # expert: dialog focus trap
        page.click("#openTicketsTop")
        page.wait_for_timeout(80)
        page.focus("#dialogClose")
        page.keyboard.press("Shift+Tab")
        trapped_back = page.evaluate("() => document.querySelector('#ticketDialog').contains(document.activeElement)")
        check("focus.trap_back", trapped_back, "Shift+Tab stays in dialog")
        page.keyboard.press("Tab"); page.keyboard.press("Tab")
        for _ in range(14):
            page.keyboard.press("Tab")
        trapped_forward = page.evaluate("() => document.querySelector('#ticketDialog').contains(document.activeElement)")
        check("focus.trap_forward", trapped_forward, "Tab stays in dialog")
        page.keyboard.press("Escape")
        check("focus.escape_closes", not page.evaluate("() => document.querySelector('#ticketDialog').open"), "closed")
        ctx.close()

        # mobile interaction: menu
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1)
        page = ctx.new_page()
        page.goto((ROOT / "reference" / "index.html").as_uri(), wait_until="load")
        page.wait_for_function("window.__siteReady === true", timeout=60000)
        check("mobile.menu_initially_closed", page.evaluate("() => document.querySelector('#mobileNav').hidden"), "hidden")
        page.click("#menuToggle")
        check("mobile.menu_opens", page.evaluate("() => !document.querySelector('#mobileNav').hidden") and page.get_attribute("#menuToggle", "aria-expanded") == "true", "open")
        page.click('#mobileNav a[href="#program"]')
        check("mobile.menu_closes_on_link", page.evaluate("() => document.querySelector('#mobileNav').hidden"), "closed")
        page.click("#menuToggle")
        page.keyboard.press("Escape")
        check("mobile.menu_escape_closes", page.evaluate("() => document.querySelector('#mobileNav').hidden"), "closed")
        ctx.close()
        check("console.no_errors", len(console_errors) == 0, str(console_errors[:3]))
        check("network.no_external_requests", len(external_requests) == 0, str(external_requests[:3]))
        browser.close()

    # ---- source / license / provenance ---------------------------------
    sources = (ROOT / "SOURCES.md").read_text(encoding="utf-8") if (ROOT / "SOURCES.md").exists() else ""
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").exists() else ""
    rubric = (ROOT / "rubric.md").read_text(encoding="utf-8") if (ROOT / "rubric.md").exists() else ""
    check("sources.training_eval_modify", all(w in sources.lower() for w in ["training", "evaluation", "modify"]), "SOURCES.md")
    check("license.file", bool(license_text.strip()), "LICENSE exists")
    check("rubric.sections", all(k in rubric for k in ["V1", "F1", "Q1", "S1"]), "rubric V/F/Q/S")
    try:
        proc = subprocess.run([sys.executable, str(ROOT / "identify.py"), "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        ident = json.loads(proc.stdout)
        check("identify.fingerprint", proc.returncode == 0 and len(ident.get("fingerprint", "")) == 64, ident.get("fingerprint", "")[:16] + "…")
    except Exception as exc:
        check("identify.fingerprint", False, str(exc))

    # ---- evidence -------------------------------------------------------
    make_contact_sheet([SCREENSHOTS / f"{n}.png" for n, _, _ in VIEWPORTS], EVIDENCE / "contact-sheet.png")
    for name, _, _ in VIEWPORTS:
        make_diff(REFERENCE / f"{name}.png", SCREENSHOTS / f"{name}.png", EVIDENCE / f"diff-{name}.png")
    (EVIDENCE / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    (EVIDENCE / "checks.txt").write_text("\n".join(f"{'PASS' if r['ok'] else 'FAIL'}\t{r['name']}\t{r['detail']}" for r in RESULTS) + "\n", encoding="utf-8")
    failed = [r for r in RESULTS if not r["ok"]]
    print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed")
    if failed:
        print("FAILED:")
        for r in failed:
            print(" -", r["name"], r["detail"])
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
