#!/usr/bin/env python3
"""RUN #29 second fetch: Costarelli et al. 2410.02472 (Meta-Models) —
the last unread holder of a published cross-model verbalization arm
(Karvonen §7 names it: "Costarelli et al. (2024) and Li et al.
(2025a) demonstrate that activation verbalization models can also
interpret activations from different target models").
Abs page fetch + version markers + author list (cluster fence) + the
abstract's cross-model sentences. Plus: does 2511.08579 (campaign's
Li) cite 2410.02472? (grep li-08579-clean.txt)"""
import subprocess, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)

ok = True
AID = "2410.02472"
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/%s' -o abs-%s.html" % (AID, AID))
print("ABS rc=%d size=%d" % (r.returncode,
      os.path.getsize("abs-%s.html" % AID) if os.path.exists("abs-%s.html" % AID) else -1))
with open("abs-%s.html" % AID, errors="ignore") as f:
    a = f.read()
t = re.search(r"<title>(.*?)</title>", a, re.S)
print("TITLE:", t.group(1).strip() if t else "MISS")
print("ID-STAMP:", ("[%s]" % AID) in a)
auths = re.findall(r'citation_author" content="([^"]+)"', a)
print("AUTHORS:", auths)
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
print("DATELINE:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", dm.group(1)))[:300] if dm else "MISS")
ab = re.search(r'citation_abstract" content="([^"]+)"', a)
print("ABSTRACT:", ab.group(1)[:1600] if ab else "MISS")
cm = [s for s in re.findall(r"[^.<]*cross model[^.<]*\.|[^.<]*cross-modal[^.<]*\.|[^.<]*different models[^.<]*\.", ab.group(1), re.I)] if ab else []
print("CROSS-MODEL SENTENCES IN ABS:", cm)
if not auths or ("[%s]" % AID) not in a:
    ok = False

li = open("li-08579-clean.txt", errors="ignore").read()
print("\nLi-08579 cites 2410.02472 (Costarelli):", "2410.02472" in li)
print("Li-08579 mentions 'Costarelli':", "Costarelli" in li)

print("\nVERDICT: %s" % ("GREEN" if ok else "RED"))
sys.exit(0 if ok else 1)