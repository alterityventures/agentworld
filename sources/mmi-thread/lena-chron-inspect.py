#!/usr/bin/env python3
"""lena-chron-inspect.py — audit which keywords fired, in context, per year.
Follow-up on lena-chron.py: for each present-marker hit, print keyword +
context window; for 2026 comments, list all keyword hits. Read-only."""
import re

SRC = "/Users/curtisfox/agentworld/sources/mmi-thread/lena.txt"
text = open(SRC, encoding="utf-8", errors="replace").read()

pat = re.compile(r"(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}):(\d{2})\s*\n\s*by ([^\n:]+):")
present_markers = ["google", "fruit fly", "flywire", "pain", "emulat", "startup",
                   "app that", "running"]
future_markers = ["will be", "will happen", "someday", "if this ever", "if it ever",
                  "when this becomes", "when it becomes", "when brain scanning",
                  "if brain scanning", "future society", "in the future",
                  "would be", "if we ever", "if ever"]
ms = list(pat.finditer(text))


def body(i):
    start = ms[i].end()
    end = ms[i + 1].start() if i + 1 < len(ms) else min(start + 4000, len(text))
    return text[start:end].lower()


print("== 2021 present-marker hits (keyword | context) ==")
n2021 = 0
for i, m in enumerate(ms):
    if not m.group(1).startswith("2021"):
        continue
    b = body(i)
    for kw in present_markers:
        idx = b.find(kw)
        if idx >= 0:
            n2021 += 1
            if n2021 <= 14:
                print(f"  [{kw}] ...{b[max(0, idx - 45):idx + 55].strip()[:95]}...")
            break
print(f"  total 2021 present hits: {n2021}/160")

print("== all years: exact keyword hit-list per comment ==")
for i, m in enumerate(ms):
    year = m.group(1)
    b = body(i)
    hits_p = [kw for kw in present_markers if kw in b]
    hits_f = [kw for kw in future_markers if kw in b]
    if hits_p or hits_f:
        print(f"  {m.group(1)}-{m.group(2)}-{m.group(3)} {m.group(7).strip():22s}"
              f" P={hits_p if hits_p else '-'} F={hits_f if hits_f else '-'}")