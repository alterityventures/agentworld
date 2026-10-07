# Batch 16: 'A Series of Transformations' + 'History as elaboration' (print
# 44-51, pdf 55-62) + 'ungrounding'/'xenotropic' phrasing check against the
# book; ch1 self-consciousness section (print 35-46 = pdf 46-57).
t = open("is-full.txt").read()
import re
hits = [m.start() for m in re.finditer(r"xenotrop", t, re.I)]
print("XENOTROP:", len(hits), [t[max(0,h-150):h+200].replace("\n"," ") for h in hits])
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===HISTORY AS ELABORATION===")
print(pg(57, 62))