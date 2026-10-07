# Batch 7: pragmatic interface (ch7 open, pdf 350-355 = print 339-344)
# + the Searle/Chinese-room location (grep for 'Searle').
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH7 PRAGMATIC INTERFACE===")
print(pg(350, 355))
import re
for m in re.finditer(r"Chinese", t):
    # find the page of this occurrence
    pgidx = t.rfind("<<<PAGE", 0, m.start())
    pge = t.find(">>>", pgidx)
    print("Chinese-room mention at", t[pgidx+7:pge])