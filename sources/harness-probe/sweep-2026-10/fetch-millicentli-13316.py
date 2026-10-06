#!/usr/bin/env python3
"""RUN #29 sub-investigation: fetch the MILlicent Li 2509.13316 v4 PDF +
HTML render (the verbalizer-prior critique; the B-W27 falsifier's
other half; PROMOTED queue-top). Abs was fetched this run already
(v4, 13 May 2026). Fetch PDF at version-read + stamps, HTML render,
strip text. ALSO: check whether Karvonen's usage of Millicent-Li in
PersonaQA context acknowledges the verbalizer-prior finding direction
(already covered in pin — here we fetch the paper itself)."""
import subprocess, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)

ok = True
AID = "2509.13316"

# latest version already known from abs (v4). Fetch v4 PDF.
ver = "v4"
pdf = "%s-%s.pdf" % (AID, ver)
r = sh("curl -sL --max-time 240 'https://export.arxiv.org/pdf/%s%s' -o '%s'" % (AID, ver, pdf))
sz = os.path.getsize(pdf) if os.path.exists(pdf) else -1
print("PDF fetch rc=%d size=%d" % (r.returncode, sz))
fchk = sh("file '%s'" % pdf)
print("FILE:", fchk.stdout.strip())
with open(pdf, "rb") as fh:
    raw = fh.read()
cnt = raw.count(AID.encode()); cntv = raw.count((AID + ver).encode())
print("STAMPS: any-version %d, with-version %d" % (cnt, cntv))
if cnt == 0: ok = False

htmlfn = "millicent-li-13316-html.html"
r = sh("curl -sL --max-time 240 'https://arxiv.org/html/%s%s' -o '%s'" % (AID, ver, htmlfn))
print("HTML rc=%d size=%d" % (r.returncode,
      os.path.getsize(htmlfn) if os.path.exists(htmlfn) else -1))
with open(htmlfn, errors="ignore") as f:
    h = f.read()
hstamp = ("arXiv:%s%s" % (AID, ver)) in h
print("HTML version stamp:", hstamp)

r2 = sh("python3 strip-html-text.py %s millicent-li-13316-clean.txt" % htmlfn)
print("STRIP:", r2.stdout.strip(), r2.stderr.strip()[:200])

print("\nVERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)