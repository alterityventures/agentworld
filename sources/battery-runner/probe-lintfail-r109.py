#!/usr/bin/env python3
"""probe-lintfail-r109.py — the lint's BLOCKS FAIL diagnosed (which
file, which sentinel form)."""
import os

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
e = open(os.path.join(HERE, "entry-block-r109.md"),
         encoding="utf-8").read()
h = open(os.path.join(HERE, "handoff-block-r109.md"),
         encoding="utf-8").read()
print("entry: RUN109-END count:", e.count("%%RUN109-END%%"),
      "| bare %% count:", e.count("%%"))
print("handoff: %% count:", h.count("%%"))
print("entry tail:", repr(e[-40:]))
print("handoff head:", repr(h[:60]))