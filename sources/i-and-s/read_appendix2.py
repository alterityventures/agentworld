# Batch 11: appendix — Putnam refutation of Carnapian inductive machine
# and 'Bluffing your way through simplicity' (print 529-553, pdf 540-565).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===PUTNAM VS INDUCTIVE MACHINE + SIMPLICITY===")
print(pg(540, 566))