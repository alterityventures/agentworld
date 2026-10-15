#!/usr/bin/env python3
"""fg-rest + att-strip + census instruments on persisted bytes (zero
fetches): (1) fg render full print; (2) attunement strip; (3) the
zero-stem census over all r129-research-leg captures; (4) fetch-census
reconciliation."""
import html
import json
import re

BASE = ("/Users/curtisfox/agentworld/sources/harness-probe/"
        "sweep-2026-10/")

# --- 1. the fg render's remainder ---
fg = open(BASE + "fg-render-r129.md", encoding="utf-8").read()
print("==== FG RENDER (chars 3000..) ====")
print(fg[3000:7000])

# --- 2. attunement strip ---
raw = open(BASE + "att-index-r129.html", encoding="utf-8").read()
txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
txt = re.sub(r"<(p|div|li|h[1-6]|tr|section)[^>]*>", "\n", txt)
txt = re.sub(r"<[^>]+>", "", txt)
txt = html.unescape(txt)
txt = re.sub(r"\n\s*\n+", "\n\n", txt)
open(BASE + "att-render-r129.md", "w").write(txt)
print("\n==== ATTUNEMENT RENDER (%d chars), head ====" % len(txt))
print(txt[:2200])