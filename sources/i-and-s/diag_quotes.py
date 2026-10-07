# Diagnose the 2 quote misses: Q1 (swiss cheese) + Q2 (flat picture/superintelligence)
import re
t = open("is-full.txt", encoding="utf-8").read()
tn = re.sub(r"\s+", " ", t)
for frag in ["furnished with mind", "Swiss", "product of biases ingrained"]:
    idx = tn.find(frag)
    print("frag:", frag, "-> idx", idx)
    if idx >= 0:
        print("   ctx:", tn[max(0, idx-200):idx+260])
    print()
# also check with curly-quote tolerance
frag2 = "be it a rock or a piece"
idx = tn.find(frag2)
print("frag2:", idx, tn[max(0, idx-160):idx+220] if idx >= 0 else "")