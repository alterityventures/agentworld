# Batch 9: ch1 sapience controversy (print 56-67 = pdf 67-78) — the
# sapience/sentience split that matters to our Q-bank framing.
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===SAPIENCE CONTROVERSY===")
print(pg(67, 76))