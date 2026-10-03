#!/opt/homebrew/bin/python3.14
"""pin-arm2-batch.py — title/abstract extract for the six arm-2 seed
papers queued in run #21-recovery's HANDOFF (both reference lists:
Bigelow's + Lubana's). Abs-first: parse each abs-<id>.html, print
title/published/updated/authors + first 900 chars of abstract.
Per correction-6 option 2: does NOT write the shared arm2-abs-verified.txt
— the output text is the append-block source, applied by patch().
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDS = ["2506.17859", "2111.02080", "2503.01822", "2506.03093", "2505.18235", "2510.08638"]

for pid in IDS:
    raw = (HERE / f"abs-{pid}.html").read_text()
    entries = re.findall(r"<entry>(.*?)</entry>", raw, re.S)
    if not entries:
        print(f"== {pid}: NO ENTRY ==")
        continue
    e = entries[0]
    title = re.search(r"<title>(.*?)</title>", e, re.S)
    pub = re.search(r"<published>(.*?)</published>", e)
    upd = re.search(r"<updated>(.*?)</updated>", e)
    summ = re.search(r"<summary>(.*?)</summary>", e, re.S)
    auths = re.findall(r"<name>(.*?)</name>", e)
    version_ids = re.findall(r"<id>http://arxiv\.org/abs/([^<]+)</id>", e)
    rev = re.search(r"last revised.*?<a href=[^>]*>(v\d+)</a>", raw, re.S)
    print("=" * 90)
    print(pid, "|", re.sub(r"\s+", " ", title.group(1)).strip() if title else "NONE")
    print("PUBLISHED:", pub.group(1)[:10] if pub else "?", "| UPDATED:", upd.group(1)[:10] if upd else "?")
    print("AUTHORS:", ", ".join(auths[:6]) + (" et al." if len(auths) > 6 else ""))
    print("VERSION IDS:", ", ".join(dict.fromkeys(version_ids)))
    abs_txt = re.sub(r"\s+", " ", summ.group(1)).strip() if summ else ""
    print("ABS:", abs_txt[:900])
    print()