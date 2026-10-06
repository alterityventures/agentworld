#!/usr/bin/env python3
"""RUN #26 fetch: Li 2511.08579 (B-W20's remaining decider).

Abs page first (title + version + dateline), then PDF at version-read,
`file` + raw-stamp verification. HTML render also fetched (both prior
run-#25 papers needed the HTML route — PDF text layers untrusted here).
"""
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=240)

ok = True
AID = "2511.08579"

# --- 1. abs page -------------------------------------------------------------
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%s' -o abs-%s.html" % (AID, AID))
print("LI ABS rc=%d size=%d" % (r.returncode,
      os.path.getsize("abs-%s.html" % AID) if os.path.exists("abs-%s.html" % AID) else -1))
with open("abs-%s.html" % AID, errors="ignore") as f:
    a = f.read()
m = re.search(r"<title>(.*?)</title>", a, re.S)
print("TITLE: %s" % (m.group(1).strip() if m else "MISS"))
print("[vN] markers: %s" % sorted(set(re.findall(r"\[v(\d+)\]", a)))[:8])
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
print("DATELINE: %s" % (dm.group(1)[:160] if dm else "MISS"))
am = re.search(r'<div class="authors">(.*?)</div>', a, re.S)
authors = re.sub(r"<[^>]+>", "", am.group(1)).strip()[:300] if am else "MISS"
print("AUTHORS: %s" % authors)
if "[%s]" % AID not in a:
    print("FAIL: id stamp missing"); ok = False

latest = max((int(x) for x in re.findall(r"\[v(\d+)\]", a)), default=1)
ver = "v%d" % latest
pdf = "%s-%s.pdf" % (AID, ver)
r = sh("curl -sL --max-time 240 'https://export.arxiv.org/pdf/%s%s' -o '%s'" % (AID, ver, pdf))
sz = os.path.getsize(pdf) if os.path.exists(pdf) else -1
print("PDF fetch rc=%d size=%d" % (r.returncode, sz))
f = sh("file '%s'" % pdf)
print("FILE: %s" % f.stdout.strip())
with open(pdf, "rb") as fh:
    raw = fh.read()
cnt = raw.count(AID.encode())
cntv = raw.count((AID + ver).encode())
print("STAMPS: any-version %d, with-version %d" % (cnt, cntv))
if cnt == 0:
    print("FAIL: no raw stamp"); ok = False

# --- 2. HTML render (fallback/extraction route) -------------------------------
r = sh("curl -sL --max-time 240 'https://arxiv.org/html/%s%s' -o li-08579-html.html" % (AID, ver))
print("HTML rc=%d size=%d" % (r.returncode,
      os.path.getsize("li-08579-html.html") if os.path.exists("li-08579-html.html") else -1))
if os.path.exists("li-08579-html.html"):
    with open("li-08579-html.html", errors="ignore") as fh:
        h = fh.read()
    print("HTML looks-like-paper: %s" % (("Li" in h[:3000]) or ("html" in h[:200])))
    stamp_html = ("%s%s" % (AID, ver)) in h
    print("HTML stamp: %s" % stamp_html)
    if not stamp_html:
        print("WARN: no version stamp in HTML render")

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)