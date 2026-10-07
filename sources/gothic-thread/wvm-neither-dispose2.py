import re
doc = open("witness-vs-manufacture.md", encoding="utf-8").read()
wikt = open("witness-wiktionary.clean.txt", encoding="utf-8", errors="replace").read()

def squ(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u00e6", "ae")
    return re.sub(r"\s+", "", s)

# the (l) fix-note phrase split across the file's own line-wrap:
for needle in ["the desolate and deserted, like the arch fiend",
               "desolate and deserted"]:
    hits = [m.start() for m in re.finditer(re.escape(squ(needle)), squ(doc))]
    print(f"{needle!r}: {len(hits)} squash-hits")
    for i in hits:
        # map back to raw approximate line
        ratio = i / len(squ(doc))
        ln = round(ratio * doc.count("\n")) + 1
        ctx = doc[max(0, ln - 3):ln + 2]
        print(f"  near raw L{ln}:")
        for c in ctx:
            print("    |", c[:96])

# Milton quote: exact form in wikt?
for pat in [r"witness'?d huge affliction", r"witnessed huge affliction", r"huge affliction"]:
    ms = re.findall(pat, wikt, re.I)
    print(f"wikt {pat}: {len(ms)} -> {ms[:2]}")
m = re.search(r"huge affliction[^.]{0,80}", wikt, re.I)
if m:
    print("wikt context:", re.sub(r"\s+", " ", wikt[max(0, m.start()-220):m.end()+120]))