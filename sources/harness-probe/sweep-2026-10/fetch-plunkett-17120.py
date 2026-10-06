#!/usr/bin/env python3
"""RUN #25 arm-2 fetch: Plunkett 2505.17120 (Self-interpretability).

Abs page first (title + version + dateline), then PDF at version-read,
`file` + raw-stamp verification. Also abs-verify the other RUN-#25
arm-2 additions: Song 2508.14802, Comsa & Shanahan 2506.05068,
Bae 2604.12128, Vaugrante 2602.14777 (abstracts pinned for the queue).
"""
import subprocess, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)

ok = True

# --- 1. Plunkett abs page ---------------------------------------------------
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/2505.17120' -o abs-2505.17120.html")
print("PLUNKETT ABS rc=%d size=%d" % (r.returncode,
      os.path.getsize("abs-2505.17120.html") if os.path.exists("abs-2505.17120.html") else -1))
with open("abs-2505.17120.html", errors="ignore") as f:
    a = f.read()
m = re.search(r"<title>(.*?)</title>", a, re.S)
print("TITLE: %s" % (m.group(1).strip() if m else "MISS"))
print("[vN] markers: %s" % sorted(set(re.findall(r"\[v(\d+)\]", a)))[:8])
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
print("DATELINE: %s" % (dm.group(1)[:120] if dm else "MISS"))
if "[2505.17120]" not in a:
    print("FAIL: id stamp missing"); ok = False

latest = max((int(x) for x in re.findall(r"\[v(\d+)\]", a)), default=1)
ver = "v%d" % latest
pdf = "2505.17120-%s.pdf" % ver
r = sh("curl -sL --max-time 180 'https://export.arxiv.org/pdf/2505.17120%s' -o '%s'" % (ver, pdf))
sz = os.path.getsize(pdf) if os.path.exists(pdf) else -1
print("PDF fetch rc=%d size=%d" % (r.returncode, sz))
f = sh("file '%s'" % pdf)
print("FILE: %s" % f.stdout.strip())
with open(pdf, "rb") as fh:
    raw = fh.read()
cnt = raw.count(b"2505.17120")
cntv = raw.count(("2505.17120" + ver).encode())
print("STAMPS: any-version %d, with-version %d" % (cnt, cntv))
if cnt == 0:
    print("FAIL: no raw stamp"); ok = False

# --- 2. abs-verify the four arm-2 additions ---------------------------------
def abs_check(aid):
    fn = "abs-%s.html" % aid
    r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%s' -o '%s'" % (aid, fn))
    with open(fn, errors="ignore") as fh:
        a = fh.read()
    t = re.search(r"<title>(.*?)</title>", a, re.S)
    vs = sorted(set(re.findall(r"\[v(\d+)\]", a)))
    stamp = ("[%s]" % aid) in a
    am = re.search(r'<div class="authors">(.*?)</div>', a, re.S)
    authors = re.sub(r"<[^>]+>", "", am.group(1)).strip()[:200] if am else "MISS"
    print("%s | rc=%d | title=%s | versions=%s | stamp=%s" % (aid, r.returncode, t.group(1).strip() if t else "MISS", vs, stamp))
    print("   authors: %s" % authors)
    return stamp

for aid in ["2508.14802", "2506.05068", "2604.12128", "2602.14777"]:
    if not abs_check(aid):
        ok = False

print("VERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)