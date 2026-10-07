#!/bin/bash
# RUN 57 fetch — Steinmetz Yalon/Goldstein/Mudrik/Geva 2602.02467 "Belief Dominance"
# Fetch-first ladder: live abs (drift check vs run-56 disk copy) + submission history
# + PDF at version read + HTML render. All stamps/MD5s recorded in-run.
set -e
cd /Users/curtisfox/agentworld/sources/will-thread

echo "=== 1. LIVE ABS FETCH (drift check vs run-6 disk copy) ==="
curl -sL --max-time 90 "https://arxiv.org/abs/2602.02467" -o abs-2602.02467-live.html
ls -la abs-2602.02467-live.html abs-2602.02467.html
md5 -q abs-2602.02467-live.html; md5 -q abs-2602.02467.html

echo "=== 2. SUBMISSION HISTORY (version state) ==="
grep -o "\[v[0-9]\]" abs-2602.02467-live.html | sort | uniq -c || echo "no version markers"
grep -oE "Submission history[^<]*" abs-2602.02467-live.html | head -3
# submission history block
python3 - <<'PYEOF'
import re
h = open('/Users/curtisfox/agentworld/sources/will-thread/abs-2602.02467-live.html').read()
m = re.search(r'Submission history(.*?)</div>', h, re.S)
if m:
    t = re.sub(r'<[^>]+>', ' ', m.group(1))
    t = re.sub(r'\s+', ' ', t)
    print("HISTORY:", t[:600])
else:
    print("no Submission history block found")
# from: line
m2 = re.search(r'<div class="dateline">(.*?)</div>', h, re.S)
if m2:
    print("DATELINE:", re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m2.group(1))))
PYEOF

echo "=== 3. PDF AT VERSION READ ==="
curl -sL --max-time 180 "https://export.arxiv.org/pdf/2602.02467" -o 2602.02467.pdf
ls -la 2602.02467.pdf
file 2602.02467.pdf
md5 -q 2602.02467.pdf
strings -a 2602.02467.pdf 2>/dev/null | grep -m5 -iE "arXiv:2602.02467|2602.02467v" || echo "no inline id-stamp found in raw bytes"