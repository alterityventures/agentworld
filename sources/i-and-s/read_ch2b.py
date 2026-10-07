# Batch 3 of primary reads: Ch2 hard/soft parochialism + superintelligence
# (pdf pages 122-131 incl. print pp.111-123), then Kanzi chapter (263-300).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===HARD/SOFT PAROCHIALISM===")
print(pg(122, 127))
print("===APPEAL + TYPICAL NARRATIVES===")
print(pg(115, 120))