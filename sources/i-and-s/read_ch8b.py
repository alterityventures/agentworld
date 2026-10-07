# Batch 13: ch8 opening (Datum 0/1/2 — print 405-430 = pdf 416-441);
# grep 'the labor of the inhuman' in the book text; ch1 Geist-at-edge close.
t = open("is-full.txt").read()
import re
for pat in ["labor of the inhuman", "Labo\s*ur of the Inhuman", "inhuman"]:
    hits = [(m.start()) for m in re.finditer(pat, t)]
    print(pat, len(hits))
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH8 OPEN===")
print(pg(417, 428))