# Batch 12: verify direct quotes we will log, from the book text: 
# (1) 'detection' of will-chain relevant 'geist at the edge' close of ch1;
# (2) 'labor of the inhuman' phrase in the book; (3) ch6 dasein 295-320
# (pictures/signs/symbols) — brief read; (4) ch8 open (Datum 1-2 area).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH6 PICTURES SIGNS SYMBOLS (brief)===")
print(pg(246, 252))
print("===CH8 DATUM 1-2===")
print(pg(519, 528))