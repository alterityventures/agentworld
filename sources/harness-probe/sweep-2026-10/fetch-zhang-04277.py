#!/usr/bin/env python3
"""RUN #25 fetch-discipline script: Zhang 2607.04277 (Self-Reference in LLMs).

Run-#18 law: a claim enters the record only through a fetch/verify step
that happened in the run claiming it. This run:
  1. Fetch arxiv.org/abs/2607.04277 -> verify title + current version.
  2. Fetch export.arxiv.org/pdf/2607.04277v2 (the version-read pin).
  3. `file`-verify PDF + raw-byte stamp scan (arxiv.org/abs/2607.04277v2).
Writes: abs-2607.04277.html, 2607.04277-v2.pdf, stamps -> stdout.
"""
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)

ok = True

# --- 1. ABS PAGE -----------------------------------------------------------
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/2607.04277' -o abs-2607.04277.html")
print("ABS fetch rc=%d size=%d" % (r.returncode, os.path.getsize("abs-2607.04277.html") if os.path.exists("abs-2607.04277.html") else -1))

with open("abs-2607.04277.html", "r", errors="ignore") as f:
    abs_html = f.read()

# Title check
m = re.search(r'<title>(.*?)</title>', abs_html, re.S)
title = m.group(1).strip() if m else "NO-TITLE-FOUND"
print("ABS title: %s" % title)

expected = "[2607.04277]"
if expected not in abs_html:
    print("FAIL: %s not in abs page" % expected); ok = False

# Version detection
vm = re.findall(r'\[v(\d+)\]', abs_html)
vm2 = re.findall(r'submission-history.*?v(\d+)', abs_html, re.S)
print("ABS version markers: %s (submission-history scan: %s)" % (sorted(set(vm))[:8], sorted(set(vm2))[:8]))

# Author line
am = re.search(r'authors.*?<a href="/a/[^"]*">([^<]+)</a>', abs_html)
print("ABS author-match: %s" % (am.group(1) if am else "regex-miss (check manually)"))

# Dateline
dm = re.search(r'\[Submitted on ([^\]]+)\]', abs_html)
print("ABS dateline: %s" % (dm.group(1) if dm else "MISS"))

if "Self-Reference" not in title and "self-reference" not in abs_html.lower()[:5000]:
    print("FAIL: title does not contain Self-Reference"); ok = False

# --- 2. PDF at the version read --------------------------------------------
# Decide version: if abs page shows v2 as latest, fetch v2 explicitly.
latest = max((int(x) for x in vm), default=1)
ver = "v2" if latest >= 2 else ("v%d" % latest)
pdf_url = "https://export.arxiv.org/pdf/2607.04277" + ver
print("PDF url: %s" % pdf_url)
r = sh("curl -sL --max-time 120 '%s' -o 2607.04277-%s.pdf" % (pdf_url, ver))
sz = os.path.getsize("2607.04277-%s.pdf" % ver) if os.path.exists("2607.04277-%s.pdf" % ver) else -1
print("PDF fetch rc=%d size=%d" % (r.returncode, sz))

f = sh("file 2607.04277-%s.pdf" % ver)
print("FILE: %s" % f.stdout.strip())

with open("2607.04277-%s.pdf" % ver, "rb") as fh:
    raw = fh.read()

# Raw-byte stamp scan (run-#18 discipline)
stamps = [b"arxiv.org/abs/2607.04277" ]
cnt = raw.count(b"2607.04277")
cntv = raw.count(("2607.04277" + ver).encode())
print("STAMPS: %s occurrences in raw bytes: %d, with-version occurrences: %d" % (stamps[0].decode(), cnt, cntv))
if cnt == 0:
    print("FAIL: no raw-byte stamp for 2607.04277"); ok = False
if b"pdf" not in raw[:8].lower():
    print("FAIL: header not PDF-like: %s" % raw[:12]); ok = False

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)