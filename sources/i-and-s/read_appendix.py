# Batch 10: the appendix — quandaries of induction (print 509-553,
# pdf 520-565) — Bostrom/Yudkowsky critique + epistemic multimodality.
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===APPENDIX OPEN + INDUCTION===")
print(pg(520, 534))