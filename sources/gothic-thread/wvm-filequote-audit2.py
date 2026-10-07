import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Re-run the v2 audit but with the audit's OWN region-slicing bug fixed:
# the reflowed one-line text makes "§1" region bleed into §2 via regex
# non-greedy match quirks. Build regions from RAW file line ranges instead.
DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(DIR, "witness-vs-manufacture.md")
with open(FILE, encoding="utf-8") as f:
    raw = f.read()
lines = raw.splitlines()
starts = {name: next(i for i, l in enumerate(lines) if l.startswith(f"## {name}"))
          for name in ["1", "2", "3", "4", "5", "6", "7"]}
# §1 region: lines[starts['1'] : starts['2']]
# §2 region: lines[starts['2'] : starts['3']]
# §5 region: lines[starts['5'] : starts['6']]
# plus the whole-file NEITHER disposition separately


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00e6", "ae")
    return re.sub(r"\s+", " ", s).strip()


def squash(s):
    return re.sub(r"\s+", "", norm(s))


FR84 = squash(open(os.path.join(DIR, "frank-84.txt"), encoding="utf-8", errors="replace").read())
FR1818 = squash(open(os.path.join(DIR, "frank-41445.txt"), encoding="utf-8", errors="replace").read())
WIKT = squash(open(os.path.join(DIR, "witness-wiktionary.clean.txt"), encoding="utf-8", errors="replace").read())
DEBORD = squash(open(os.path.join(DIR, "debord-society.clean.txt"), encoding="utf-8", errors="replace").read())

ARTS = {"FR84": FR84, "FR1818": FR1818, "WIKT": WIKT, "DEBORD": DEBORD}

stats = {}
defects = []
sections = {
    "§1": (starts["1"], starts["2"], ["FR84", "FR1818"]),
    "§2": (starts["2"], starts["3"], ["FR84", "FR1818", "WIKT"]),
    "§5": (starts["5"], starts["6"], ["FR84", "FR1818"]),
}
for sname, (a, b, arts) in sections.items():
    body = norm(" ".join(l.strip() for l in lines[a:b]))
    n_q = 0
    for q in re.findall(r'"([A-Z‘\'"\[(][^"]{40,}?)"', body):
        qn = squash(q)
        n_q += 1
        art_keys = arts
        hits = {k: (qn in ARTS[k]) for k in art_keys}
        if any(hits.values()):
            wheres = [k for k, v in hits.items() if v]
            for w in wheres:
                stats[w] = stats.get(w, 0) + 1
            status = "OK:" + "+".join(wheres)
        else:
            # ellipsis-fragment fallback
            frags = [squash(x) for x in re.split(r"\.\.\.|\.\s\.\s\.", q) if len(squash(x)) >= 15]
            if frags and all(any(squash(f) in ARTS[k] for f in frags) for k in art_keys):
                stats["FRAGS-OK"] = stats.get("FRAGS-OK", 0) + 1
                status = "OK-fragments"
            else:
                stats["NEITHER"] = stats.get("NEITHER", 0) + 1
                defects.append((sname, q))
                status = "*** NEITHER ***"
        print(f"[{status:24}] {sname}: {q[:74]}")
    print(f"  ({sname}: {n_q} spans)")

print(f"\nSTATS: {stats}")
if defects:
    print("\nDEFECTS:")
    for sname, q in defects:
        print(" ", sname, "|", q[:120])
sys.exit(1 if defects else 0)