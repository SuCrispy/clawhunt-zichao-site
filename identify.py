#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Print a stable fingerprint for this task package.

The fingerprint combines the semantic content, the two locked design mockups
(desktop/mobile), the four poster assets and the design brief. It is meant for
cross-task deduplication.

Usage:
    python identify.py [--json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text_normalized(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    content = json.loads((ROOT / "input" / "content.json").read_text(encoding="utf-8"))
    semantic = {
        "event": content.get("event"),
        "nav": content.get("nav"),
        "hero": content.get("hero"),
        "program": content.get("program"),
        "artists": content.get("artists"),
        "tickets": content.get("tickets"),
        "theme": content.get("theme"),
        "footer": content.get("footer"),
        "copyNotes": content.get("copyNotes"),
    }
    semantic_hash = hashlib.sha256(
        json.dumps(semantic, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    design = {}
    for name in ["desktop.png", "tablet.png", "mobile.png"]:
        p = ROOT / "input" / "reference" / name
        design[name] = sha256_file(p) if p.exists() else None
    posters = {}
    for name in ["poster-main.png", "poster-night.png", "poster-workshop.png", "poster-forum.png"]:
        p = ROOT / "input" / "assets" / "posters" / name
        posters[name] = sha256_file(p) if p.exists() else None

    design_hash = hashlib.sha256(json.dumps(design, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    posters_hash = hashlib.sha256(json.dumps(posters, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    brief_hash = sha256_text_normalized(ROOT / "input" / "design-brief.md")
    fingerprint = hashlib.sha256(f"{semantic_hash}:{design_hash}:{posters_hash}:{brief_hash}".encode("utf-8")).hexdigest()

    out = {
        "id": "zichao-2027-site-replica",
        "title": content.get("task", {}).get("title"),
        "scene": content.get("task", {}).get("scene"),
        "semantic_sha256": semantic_hash,
        "design_sha256": design_hash,
        "posters_sha256": posters_hash,
        "design_brief_sha256": brief_hash,
        "fingerprint": fingerprint,
        "design": design,
        "posters": posters,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"id: {out['id']}")
        print(f"title: {out['title']}")
        print(f"scene: {out['scene']}")
        print(f"fingerprint: {fingerprint}")
        print(f"semantic_sha256: {semantic_hash}")
        print(f"design_sha256: {design_hash}")
        print(f"posters_sha256: {posters_hash}")
        print(f"design_brief_sha256: {brief_hash}")


if __name__ == "__main__":
    main()
