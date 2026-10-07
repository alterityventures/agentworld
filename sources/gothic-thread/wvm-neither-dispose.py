"""Disambiguate the 3 NEITHER hits from wvm-filequote-audit v2.

1. §1 "I, the desolate and deserted, like the arch fiend" — expected NEITHER
   (it is the RUN-58 fix-note quoting the REMOVED invented lead-in as
   evidence). Verify it appears only inside the (l) fix-note context.
2. §2 Wiktionary sense quotes — compare against witness-wiktionary.clean.txt.
"""
import re

doc = open("witness-vs-manufacture.md", encoding="utf-8").read()

# 1: how many occurrences, and in what line-context?
needle = "I, the desolate and deserted, like the arch fiend"
idxs = [m.start() for m in re.finditer(re.escape(needle), doc)]
print(f"occurrences of invented phrase: {len(idxs)}")
for i in idxs:
    ln = doc[:i].count("\n") + 1
    ctx = re.sub(r"\s+", " ", doc[max(0, i - 200):i + 220])
    print(f"  L{ln}: ...{ctx}...")

# 2: Wiktionary checks
wikt = open("witness-wiktionary.clean.txt", encoding="utf-8", errors="replace").read()

def squash(s):
    s = s.replace("\u2019", "'")
    return re.sub(r"\s+", " ", s).strip()

for q in ["One who sees or has personal knowledge of something",
          "To see or gain knowledge of through experience",
          "He witnessed the accident",
          "Something that serves as evidence",
          "witnessed huge affliction and dismay"]:
    hit = squash(q) in squash(wikt)
    print(f"[{'PASS' if hit else 'FAIL'}] wikt: {q!r}")
# raw grep fallback for sense-2 phrasing
for pat in [r"personal knowledge", r"gain knowledge of through", r"serves as evidence"]:
    ms = [re.sub(r"^\s+", "", wikt[m.start()-80:m.end()+120]) for m in re.finditer(pat, wikt, re.I)]
    print(f"-- {pat}: {len(ms)}")
    for x in ms[:2]:
        print("   ", re.sub(r"\s+", " ", x))