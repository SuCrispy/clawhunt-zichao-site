/* 字潮 ZICHAO 2027 · 官网首页参考实现（零依赖）
 * 数据来自 window.ZICHAO_SITE_CONTENT（由 input/content.json 生成）。
 */
(function () {
  "use strict";
  const DATA = window.ZICHAO_SITE_CONTENT;
  if (!DATA) throw new Error("content.js is missing; run reference/tools/sync_content.py");

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  function valueAt(path) {
    return path.split(".").reduce((obj, key) => (obj == null ? undefined : obj[key]), DATA);
  }
  function bindText() {
    $$("[data-bind]").forEach((el) => {
      const v = valueAt(el.dataset.bind);
      if (v !== undefined) el.textContent = String(v);
    });
  }

  function renderNav() {
    const links = DATA.nav.map((n) => `<a href="${esc(n.href)}">${esc(n.label)}</a>`).join("");
    $("#desktopNav").innerHTML = links;
    $("#mobileNav").innerHTML = `${links}<a class="btn btn-primary" href="#tickets" data-mobile-ticket="1">购票</a>`;
  }

  function renderHeroPosters() {
    const html = DATA.program.items.map((p, i) => `
      <figure class="poster-card">
        <img src="../input/assets/posters/${esc(p.poster)}" alt="${esc(p.label)}海报" width="1024" height="1280" loading="eager">
        <figcaption><span>${esc(p.label)}</span><span>${String(i + 1).padStart(2, "0")} / 04</span></figcaption>
      </figure>`).join("");
    $("#heroPosters").innerHTML = html;
    const parts = [DATA.event.latin, DATA.event.subtitle, `${DATA.event.city}·${DATA.event.site}`, DATA.event.dates.replace(/^2027\./, "")];
    const block = `<span>${parts.map(esc).join(' <i aria-hidden="true"></i> ')}</span>`;
    $("#tickerTrack").innerHTML = block + block + block;
  }

  function renderProgram() {
    const filters = DATA.program.filters.map((f) => `<button type="button" class="filter-btn" data-filter="${esc(f.id)}" aria-pressed="${f.id === "all"}">${esc(f.label)}</button>`).join("");
    $("#programFilters").innerHTML = filters;
    $("#programGrid").innerHTML = DATA.program.items.map((p) => `
      <article class="program-card" data-kind="${esc(p.kind)}" data-card="${esc(p.id)}">
        <div class="poster-wrap">
          <img src="../input/assets/posters/${esc(p.poster)}" alt="${esc(p.label)}海报" width="1024" height="1280" loading="eager">
          <span class="poster-tag">${esc(p.label)}</span>
        </div>
        <div class="program-body">
          <span class="program-kind">${esc(p.kind).toUpperCase()}</span>
          <span class="program-date" data-role="program-date">${esc(p.date)}</span>
          <span class="program-venue">${esc(p.venue)}</span>
          <span class="program-blurb">${esc(p.blurb)}</span>
        </div>
      </article>`).join("");
  }

  function renderArtists() {
    $("#artistGrid").innerHTML = DATA.artists.items.map((a, i) => `
      <article class="artist-card" data-artist="${esc(a.id)}" data-tone="${esc(a.tone)}">
        <div class="artist-top">
          <div class="artist-monogram" aria-hidden="true">${esc(a.monogram)}</div>
          <span class="artist-index">${String(i + 1).padStart(2, "0")} / 04</span>
        </div>
        <div class="artist-meta">
          <div><span class="artist-name" data-role="artist-name">${esc(a.name)}</span><span class="artist-latin">${esc(a.latin)}</span></div>
          <span class="artist-role">${esc(a.role)}</span>
          <p class="artist-quote">${esc(a.quote)}</p>
        </div>
      </article>`).join("");
  }

  function renderTickets() {
    $("#ticketGrid").innerHTML = DATA.tickets.items.map((t) => `
      <article class="ticket-card" data-ticket-card="${esc(t.id)}">
        <span class="ticket-name">${esc(t.name)}</span>
        <strong class="ticket-price">${esc(t.price)}</strong>
        <span class="ticket-note">${esc(t.note)}</span>
        <button type="button" class="btn" data-ticket="${esc(t.id)}">选择 ${esc(t.name)}</button>
      </article>`).join("");
    $("#dialogTiers").innerHTML = DATA.tickets.items.map((t, i) => `
      <label class="tier-option">
        <input type="radio" name="ticket" value="${esc(t.id)}" ${i === 0 ? "checked" : ""}>
        <span>${esc(t.name)}</span><strong>${esc(t.price)}</strong>
      </label>`).join("");
  }

  function applyFilter(id) {
    $$(".filter-btn").forEach((b) => b.setAttribute("aria-pressed", b.dataset.filter === id ? "true" : "false"));
    let visible = 0;
    $$(".program-card").forEach((c) => {
      const on = id === "all" || c.dataset.kind === id;
      c.hidden = !on;
      if (on) visible += 1;
    });
    $("#programEmpty").hidden = visible !== 0;
  }

  const dialog = $("#ticketDialog");
  const form = $("#ticketForm");
  const dialogResult = $("#dialogResult");
  const dialogResultTitle = $("#dialogResultTitle");
  const dialogResultText = $("#dialogResultText");
  const guestName = $("#guestName");
  const guestNameError = $("#guestNameError");

  function resetDialog() {
    form.reset();
    const first = $('input[name="ticket"]', form);
    if (first) first.checked = true;
    guestNameError.hidden = true;
    dialogResult.hidden = true;
    $$(".tier-fieldset, .field-label, .field-input, .field-error, #ticketForm > .dialog-actions").forEach((el) => { if (el) el.hidden = false; });
    guestName.value = "";
  }
  function openDialog(ticketId) {
    resetDialog();
    if (ticketId) {
      const radio = $(`input[name="ticket"][value="${CSS.escape(ticketId)}"]`, form);
      if (radio) radio.checked = true;
    }
    if (typeof dialog.showModal === "function") dialog.showModal(); else dialog.setAttribute("open", "");
    setTimeout(() => guestName.focus(), 30);
  }
  function closeDialog() {
    if (typeof dialog.close === "function") dialog.close(); else dialog.removeAttribute("open");
  }
  function numberFor(name, ticketId) {
    let h = 2166136261;
    const s = `${name}|${ticketId}|2027`;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return String((h >>> 0) % 9000 + 1000);
  }
  function submitTicket(ev) {
    ev.preventDefault();
    const name = guestName.value.trim();
    if (name.length < 1 || name.length > 24) {
      guestNameError.hidden = false;
      guestName.focus();
      return;
    }
    guestNameError.hidden = true;
    const ticketId = $('input[name="ticket"]:checked', form)?.value || "pass";
    const ticket = DATA.tickets.items.find((t) => t.id === ticketId) || DATA.tickets.items[0];
    dialogResultTitle.textContent = `${DATA.tickets.successPrefix} ZC-2027-${numberFor(name, ticketId)}`;
    dialogResultText.textContent = `${name} · ${ticket.name} · ${ticket.price} · ${ticket.note}`;
    $$(".tier-fieldset, .field-label, .field-input, .field-error, #ticketForm > .dialog-actions").forEach((el) => { if (el) el.hidden = true; });
    dialogResult.hidden = false;
    $("#dialogDone").focus();
  }

  bindText();
  renderNav();
  renderHeroPosters();
  renderProgram();
  renderArtists();
  renderTickets();
  applyFilter("all");

  const themeToggle = $("#themeToggle");
  function setTheme(dark) {
    if (dark) document.documentElement.dataset.theme = "dark"; else delete document.documentElement.dataset.theme;
    themeToggle.textContent = dark ? DATA.theme.toLight : DATA.theme.toDark;
    themeToggle.setAttribute("aria-pressed", dark ? "true" : "false");
    themeToggle.setAttribute("aria-label", dark ? DATA.theme.ariaDark : DATA.theme.ariaLight);
  }
  setTheme(false);
  themeToggle.addEventListener("click", () => setTheme(document.documentElement.dataset.theme !== "dark"));

  $$(".filter-btn").forEach((b) => b.addEventListener("click", () => applyFilter(b.dataset.filter)));
  $$("[data-ticket]").forEach((b) => b.addEventListener("click", () => openDialog(b.dataset.ticket)));
  ["#openTicketsTop", "#openTicketsHero"].forEach((sel) => $(sel)?.addEventListener("click", () => openDialog("pass")));
  $("#dialogClose").addEventListener("click", closeDialog);
  $("#dialogCancel").addEventListener("click", closeDialog);
  $("#dialogDone").addEventListener("click", closeDialog);
  form.addEventListener("submit", submitTicket);
  dialog.addEventListener("click", (e) => { if (e.target === dialog) closeDialog(); });
  // Explicit focus trap (expert): native <dialog> usually traps, but we keep it deterministic.
  dialog.addEventListener("keydown", (e) => {
    if (e.key !== "Tab") return;
    const focusables = $$('button, input, a[href], [tabindex]:not([tabindex="-1"])', dialog).filter((el) => !el.hidden && !el.disabled && el.offsetParent !== null);
    if (!focusables.length) return;
    const first = focusables[0], last = focusables[focusables.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });

  const menuToggle = $("#menuToggle");
  const mobileNav = $("#mobileNav");
  function setMenu(open) {
    mobileNav.hidden = !open;
    menuToggle.setAttribute("aria-expanded", open ? "true" : "false");
    menuToggle.textContent = open ? "关闭" : "菜单";
  }
  menuToggle.addEventListener("click", () => setMenu(mobileNav.hidden));
  mobileNav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !mobileNav.hidden) setMenu(false); });

  window.__site = { filter: applyFilter, openDialog, closeDialog, setMenu, setTheme };
  window.__siteReady = false;
  const imgs = $$("img");
  const imgReady = Promise.all(imgs.map((img) => img.complete ? Promise.resolve() : new Promise((res) => { img.addEventListener("load", res, { once: true }); img.addEventListener("error", res, { once: true }); })));
  Promise.all([document.fonts.ready, imgReady]).then(() => { window.__siteReady = true; document.documentElement.dataset.ready = "true"; });
})();
