#!/usr/bin/env python3
"""read-posts2-r129.py — fg tail + att remainder (persisted, zero
fetches)."""
BASE = ("/Users/curtisfox/agentworld/sources/harness-probe/"
        "sweep-2026-10/")
fg = open(BASE + "fg-render-r129.md", encoding="utf-8").read()
print("==== FG TAIL (7000..) ====")
print(fg[7000:])
att = open(BASE + "att-render-r129.md", encoding="utf-8").read()
print("==== ATT (2200..6000) ====")
print(att[2200:6000])