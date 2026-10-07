import re
doc = open("witness-vs-manufacture.md", encoding="utf-8").read()
inv = []
anch = []
for i, l in enumerate(doc.splitlines(), 1):
    if "desolate and deserted" in l:
        inv.append((i, l[:110]))
    for m in re.finditer(r"~(\d{4})\b", l):
        anch.append((i, m.group(1), l[:80]))

# stale-line check: anchors from the PRE-fix draft should be zero now
# (all repaired anchors are 4-digit; the OLD draft used ~3117/3145/3152/
# 4086/4077/4128/4149/4103/4170/3048/4637/4300/4375/4325 — check which remain)
OLD = ["3117", "3145", "3152", "4086", "4077", "4128", "4149", "4103",
       "4170", "3048", "4300", "4375"]
stale = sorted({a for i, a, l in anch if a in OLD})
print("stale pre-fix anchors still present:", stale)
print("invented-phrase occurrences:", len(inv))
for i, l in inv:
    print(f"  L{i}: {l}")
print("total quoted-line anchors in file:", len(anch))