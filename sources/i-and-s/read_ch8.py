# Batch 8: ch8 Datum 10 view from nowhere/nowhen (pdf ~504-518 = print
# 493-507) + the 'True nihilism is the beginning of reason' passage
# (print 496) + sapience controversy (print 56-67, pdf 67-78).
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===DATUM 10 / TRUE NIHILISM===")
print(pg(504, 518))