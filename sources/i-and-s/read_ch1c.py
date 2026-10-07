# Batch 14: 'Geist at the Edge of Intelligibility' (ch1 close, print 77-86 =
# pdf 88-97) + 'History as Elaboration/Dasein of Geist' (print 67-77, pdf 78-88).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH1 CLOSE: GEIST AT EDGE===")
print(pg(88, 97))