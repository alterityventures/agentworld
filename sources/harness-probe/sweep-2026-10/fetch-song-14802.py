#!/usr/bin/env python3
"""RUN #26 second fetch: Song/Lederman/Hu/Mahowald 2508.14802 (the
criterion primary, adopted via Zhang in run #25 — [UV] until read).
Abs first, PDF at version-read, HTML render, raw-stamp verification.
Also abs-verify the three [UV] arm-2 additions from Li's related work:
Karvonen 2512.15674 (Activation Oracles), Huang 2512.15712 (Predictive
Concept Decoders), Goel 2510.05092 (weight-difference decoding)."""
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=240)

ok = True
AID = "2508.14802"

r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%s' -o abs-%s.html" % (AID, AID))
print("SONG ABS rc=%d size=%d" % (r.returncode,
      os.path.getsize("abs-%s.html" % AID) if os.path.exists("abs-%s.html" % AID) else -1))
with open("abs-%s.html" % AID, errors="ignore") as f:
    a = f.read()
m = re.search(r"<title>(.*?)</title>", a, re.S)
print("TITLE: %s" % (m.group(1).strip() if m else "MISS"))
print("[vN] markers: %s" % sorted(set(re.findall(r"\[v(\d+)\]", a)))[:8])
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
print("DATELINE: %s" % (dm.group(1)[:160] if dm else "MISS"))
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

r = sh("curl -sL --max-time 240 'https://arxiv.org/html/%s%s' -o song-14802-html.html" % (AID, ver))
print("HTML rc=%d size=%d" % (r.returncode,
      os.path.getsize("song-14802-html.html") if os.path.exists("song-14802-html.html") else -1))

def abs_check(aid):
    fn = "abs-%s.html" % aid
    r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%s' -o '%s'" % (aid, fn))
    with open(fn, errors="ignore") as fh:
        a = fh.read()
    t = re.search(r"<title>(.*?)</title>", a, re.S)
    vs = sorted(set(re.findall(r"\[v(\d+)\]", a)))
    stamp = ("[%s]" % aid) in a
    print("%s | rc=%d | title=%s | versions=%s | stamp=%s" % (aid, r.returncode, t.group(1).strip() if t else "MISS", vs, stamp))
    return stamp

for aid in ["2512.15674", "2512.15712", "2510.05092"]:
    if not abs_check(aid):
        ok = False

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)