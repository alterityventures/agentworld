#!/usr/bin/env python3
"""probe-handoff-shape-r109.py — the exact byte state of the joined
r109/r108 heading region (bound diagnosis, byte-precise)."""
t = open("/Users/curtisfox/agentworld/HANDOFF.md",
         "r", encoding="utf-8").read()
for probe in ("# 2026-10-14, research cron run 109",
              "\n# 2026-10-14, research cron run 109",
              "# 2026-10-14, research cron run 108 (~14:4x",
              "\n# D61\n", "\n# D61", "D61\n"):
    print("count", repr(probe[:50]), "=", t.count(probe))
i_r109 = t.find("research cron run 109")
print("r109 first at char:", i_r109, "| line:",
      t.count("\n", 0, i_r109) + 1)
k = 5
for ln in t.split("\n")[:13]:
    print(f"{k:>3}| {ln[:86]!r}")
    k -= 5 if k == 5 else 0
    k += 1 if k != 5 else 0
    if k == 5:
        k = 6