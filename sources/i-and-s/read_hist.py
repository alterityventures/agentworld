# Batch 15: verify 'labor of the inhuman' phrasing variants in the book;
# also ch1 'History as the Elaboration' + 'The Dasein of Geist' (print 67-77
# = pdf 78-88) — the history-of-history passage we quoted from reviews.
t = open("is-full.txt").read()
import re
for pat in [r"nhuman", r"istory of history"]:
    hits = [m.start() for m in re.finditer(pat, t)]
    print(pat.upper(), len(hits))
    for h in hits[:12]:
        seg = t[max(0,h-80):h+120].replace("\n", " ")
        print("   ...", seg)
    print()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===HISTORY AS ELABORATION / DASEIN===")
print(pg(78, 83))