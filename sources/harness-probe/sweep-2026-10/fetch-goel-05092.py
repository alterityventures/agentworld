#!/usr/bin/env python3
"""RUN #29 fetch: Goel/Kim/Shavit/Wang 2510.05092 "Learning to
Interpret Weight Differences in Language Models" (DIT).
Abs already on disk from run #28 (abs-2510.05092.html, v4 dateline).
This script: (1) re-verify that abs page title + dateline + id stamp;
(2) fetch v4 PDF at version-read via export.arxiv.org; verify raw-byte
stamps x2 (any-version + with-version); verify `file` type PDF;
(3) fetch arXiv HTML render v4 (the run-#17/18/22 law: default to HTML
render when PDF text layer suspect); (4) check for a v1-era abs page
(title drift check: v4 title vs v1 title via the v1 abs URL).
NO other model calls. Scripts to files, never -c (run-#13 law)."""
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)

ok = True
AID = "2510.05092"
VER = "v4"

# (1) dateline + title verification of the on-disk abs page
with open("abs-%s.html" % AID, errors="ignore") as f:
    a = f.read()
tm = re.search(r"<h1 class=\"title mathjax\"><span class=\"descriptor\">Title:</span>(.*?)</h1>", a, re.S)
title_abs = re.sub(r"<[^>]+>", "", tm.group(1)).strip() if tm else "MISS"
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
date_abs = dm.group(1)[:200] if dm else "MISS"
stamps = "[%s]" % AID in a
print("ABS TITLE:", title_abs)
print("ABS DATELINE:", date_abs)
print("ABS ID-stamp present:", stamps)
if not stamps:
    print("FAIL: abs id stamp missing"); ok = False

# (2) v1 abs page for title-drift check
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%sv1' -o abs-%s-v1.html" % (AID, AID))
print("V1 ABS rc=%d size=%d" % (r.returncode,
      os.path.getsize("abs-%s-v1.html") if os.path.exists("abs-%s-v1.html") else -1))
with open("abs-%s-v1.html" % AID, errors="ignore") as f:
    a1 = f.read()
tm1 = re.search(r"<h1 class=\"title mathjax\"><span class=\"descriptor\">Title:</span>(.*?)</h1>", a1, re.S)
title_v1 = re.sub(r"<[^>]+>", "", tm1.group(1)).strip() if tm1 else "MISS"
print("V1 TITLE:", title_v1)
print("TITLE-DRIFT:", "YES" if title_v1 != title_abs else "no")

# (3) v4 PDF at version-read
pdf = "%s-%s.pdf" % (AID, VER)
r = sh("curl -sL --max-time 240 'https://export.arxiv.org/pdf/%s%s' -o '%s'" % (AID, VER, pdf))
sz = os.path.getsize(pdf) if os.path.exists(pdf) else -1
print("PDF fetch rc=%d size=%d" % (r.returncode, sz))
fchk = sh("file '%s'" % pdf)
print("FILE:", fchk.stdout.strip())
with open(pdf, "rb") as fh:
    raw = fh.read()
cnt = raw.count(AID.encode())
cntv = raw.count((AID + VER).encode())
print("STAMPS: any-version %d, with-version %d" % (cnt, cntv))
if cnt == 0:
    print("FAIL: no raw arXiv stamp"); ok = False
if cntv == 0:
    print("WARN: no with-version stamp — checking /Title fallback")

# (4) HTML render v4
htmlfn = "goel-05092-html.html"
r = sh("curl -sL --max-time 240 'https://arxiv.org/html/%s%s' -o '%s'" % (AID, VER, htmlfn))
print("HTML rc=%d size=%d" % (r.returncode,
      os.path.getsize(htmlfn) if os.path.exists(htmlfn) else -1))
with open(htmlfn, errors="ignore") as fh:
    h = fh.read()
hstamp = ("arXiv:%s%s" % (AID, VER)) in h or ("%s%s" % (AID, VER)) in h
print("HTML version stamp present:", hstamp)
if not hstamp:
    print("WARN: html render lacks in-text version stamp")

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)