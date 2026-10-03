#!/usr/bin/env python3
"""lena-chron.py — extract comment chronology from sources/mmi-thread/lena.txt.

Extracts every (timestamp, author) comment marker from the qntm page dump,
counts comments per year, and counts per-year register markers:
  present-referent markers: google, fruit fly, flywire, pain, play/paper refs
  future-referent markers: will be, someday, if this ever, when this, someday
Writes LENA-CHRON-RESULTS.json alongside. Read-only over the source file.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SRC = Path("/Users/curtisfox/agentworld/sources/mmi-thread/lena.txt")
OUT = SRC.parent / "lena-chron-results.json"

text = SRC.read_text(encoding="utf-8", errors="replace")

# Comment markers in the extraction look like: "2021-01-04 21:04:41 \n by qntm:"
pat = re.compile(r"(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}):(\d{2})\s*\n\s*by ([^\n:]+):")
comments = []
for m in pat.finditer(text):
    year = int(m.group(1))
    month = int(m.group(2))
    day = int(m.group(3))
    author = m.group(7).strip()
    # capture the comment body: from end of this match to the next marker (or +4000 chars)
    start = m.end()
    nxt = pat.search(text, start)
    end = nxt.start() if nxt else min(start + 4000, len(text))
    body = text[start:end].lower()
    comments.append({
        "date": f"{m.group(1)}-{m.group(2)}-{m.group(3)}",
        "year": year, "month": month, "day": day,
        "author": author,
    })
    comments[-1]["_body"] = body  # transient, used for marker counts

by_year = Counter(c["year"] for c in comments)

present_markers = ["google", "fruit fly", "flywire", "pain", "emulat", "startup",
                   "app that", "running"]
future_markers = ["will be", "will happen", "someday", "if this ever", "if it ever",
                  "when this becomes", "when it becomes", "when brain scanning",
                  "if brain scanning", "future society", "in the future",
                  "would be", "if we ever", "if ever"]

reg_counts = defaultdict(Counter)
for c in comments:
    b = c.pop("_body")
    for kw in present_markers:
        if kw in b:
            reg_counts[c["year"]]["present_referent"] += 1
            break
    for kw in future_markers:
        if kw in b:
            reg_counts[c["year"]]["future_referent"] += 1
            break

# listing of dated comments per year for the deliverable table
listing = defaultdict(list)
for c in comments:
    listing[c["year"]].append({"date": c["date"], "author": c["author"]})

results = {
    "source": str(SRC),
    "total_comments": len(comments),
    "comments_per_year": dict(sorted(by_year.items())),
    "register_markers_by_year": {str(y): dict(v) for y, v in sorted(reg_counts.items())},
    "comments_by_year": {str(y): v for y, v in sorted(listing.items())},
}
OUT.write_text(json.dumps(results, indent=1), encoding="utf-8")
print(f"total comment markers: {len(comments)}")
for y in sorted(by_year):
    print(f"  {y}: {by_year[y]:3d} comments | present_referent {reg_counts[y]['present_referent']:2d} | future_referent {reg_counts[y]['future_referent']:2d}")
print(f"written: {OUT}")