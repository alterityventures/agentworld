#!/opt/homebrew/bin/python3.14
"""verify-25021-dateline.py — abs-page dateline check for Maczan 2609.25021.
The sweep feed showed published 2026-08-09 for a 2609-prefixed id — either
a version backdate (v1 resubmitted) or a feed oddity. Pin the truth per the
id-discipline law (memory/feed anomalies get an abs-page verify).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "abs-2609.25021.html").read_text()
tm = re.search(r"<title>(.*?)</title>", raw, re.S)
pub = re.search(r"<published>(.*?)</published>", raw)
upd = re.search(r"<updated>(.*?)</updated>", raw)
ids = re.findall(r"<id>http://arxiv\.org/abs/([^<]+)</id>", raw)
hist = re.findall(r"\[v(\d+)\][^<]*?(\w{3}, \d+ \w+ \d{4})", raw)
print("TITLE:", re.sub(r"\s+", " ", tm.group(1)).strip() if tm else "NONE")
print("PUBLISHED:", pub.group(1) if pub else "?")
print("UPDATED:", upd.group(1) if upd else "?")
print("IDS:", ids)
print("SUBMISSION HISTORY raw hits:", hist[:5])