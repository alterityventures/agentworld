# Batch 6: ch7 'interaction' core (Enter the Copycat / from semantics of
# interaction, pdf 355-376 = print 344-365) + sociality-normativity links
# and the Searle/Chinese-room passage (print ~338-340).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH7 INTERACTION===")
print(pg(355, 368))