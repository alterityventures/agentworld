#!/usr/bin/env python3
"""RUN #30 citation-trail checks + fence + projection-architecture fetch.
1. Verbatim Costarelli sentences inside karvonen-15674-clean.txt / goel-05092-clean.txt /
   li-08579-clean.txt / millicent-li-13316-clean.txt.
2. GitHub README of acostarelli/meta-models-public (the projection: phi-2 d=2560 reading
   Llama-3.1-8B d=4096 activations — where is the mapping?)."""
import subprocess, os, re

HERE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
os.chdir(HERE)
import glob
files = ["karvonen-15674-clean.txt", "goel-05092-clean.txt", "li-08579-clean.txt"]
files += [os.path.basename(p) for p in glob.glob("*mil*cent*13316*clean*.txt")]
for fn in files:
    if not os.path.exists(fn):
        print(f"-- {fn}: NOT ON DISK")
        continue
    t = open(fn, errors="replace").read()
    print(f"== {fn} ({len(t)} chars)")
    for pat in [r"Costarelli", r"2410\.02472", r"[Mm]eta-[Mm]odel"]:
        hits = re.findall("[^\\n]{0,220}" + pat + "[^\\n]{0,260}", t)
        uniq, seen = [], set()
        for h in hits:
            k = h[:80]
            if k in seen:
                continue
            seen.add(k)
            uniq.append(h.strip())
        print(f"   {pat!r}: {len(hits)} hits")
        for h in uniq[:4]:
            print("      >", h[:330].replace("\\n", " "))

# GitHub README
for br in ["main", "master"]:
    r = subprocess.run(["curl", "-sL", "--max-time", "40",
        f"https://raw.githubusercontent.com/acostarelli/meta-models-public/{br}/README.md"],
        capture_output=True, text=True, timeout=60)
    if r.returncode == 0 and len(r.stdout) > 40 and "404" not in r.stdout[:20]:
        open(f"costarelli-github-readme-{br}.txt", "w").write(r.stdout)
        print(f"\n== README ({br}) saved, {len(r.stdout)} chars")
        for pat in [r"[Pp]roject", r"linear", r"[Pp]rojection", r"[Ll]ayer", r"phi", r"2560", r"4096[,.]?"]:
            hits = re.findall("[^\\n]{0,120}" + pat + "[^\\n]{0,160}", r.stdout)
            if hits:
                print(f"   {pat!r}: {len(hits)}")
                for h in hits[:3]:
                    print("      >", h.strip()[:240])
        break
else:
    print("\n== README fetch FAILED (both branches)")