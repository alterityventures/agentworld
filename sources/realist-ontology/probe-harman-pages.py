#!/usr/bin/env python3
"""READ-ONLY: map page-stamp range in harman-vicarious-causation-clean.txt
and locate fourfold-construction content. Cron-safe."""
import re, os
D = os.path.dirname(__file__)
C = os.path.join(D, "harman-vicarious-causation-clean.txt")
txt = open(C, "r", encoding="utf-8", errors="replace").read()

stamps = re.findall(r"Page\s+(\d+)", txt)
ns = sorted(set(int(s) for s in stamps))
print("distinct page stamps:", ns)
print("count stamps:", len(stamps))
print("first occurrence order:", [int(s) for s in stamps])

# where does each page's content start (char offset)?
pos = {}
for m in re.finditer(r"Harman-willust[^\n]*Page\s+(\d+)", txt):
    n = int(m.group(1))
    pos.setdefault(n, m.start())
print("offset of each page stamp:", {k: pos[k] for k in sorted(pos)})

# fourfold-related vocabulary probes
probes = ["fourfold", "Quadruple", "quadruple", "real object", "sensual object",
          "real qualities", "sensual qualities", "eidos", "quiddity", "allure",
          "the four", "Soul", "aether", "aether theory"]
for p in probes:
    idxs = [m.start() for m in re.finditer(re.escape(p), txt)]
    print(f"{p!r}: {len(idxs)} hits", idxs[:8])