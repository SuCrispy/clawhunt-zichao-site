#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate reference/src/content.js from input/content.json."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
src = ROOT / "input" / "content.json"
dst = ROOT / "reference" / "src" / "content.js"
data = json.loads(src.read_text(encoding="utf-8"))
dst.write_text(
    "/* AUTO-GENERATED from input/content.json by reference/tools/sync_content.py. Do not edit. */\n"
    "window.ZICHAO_SITE_CONTENT = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
    encoding="utf-8",
)
print(f"wrote {dst.relative_to(ROOT)} ({dst.stat().st_size} bytes)")
