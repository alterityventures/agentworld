# Batch 5: ch7 ludics (pdf 376-390 = print 365-379) + the 'Keep it in
# Focus: A Dialogue in Eight Acts' section, the formal condition passage.
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH7 LUDICS===")
print(pg(376, 390))