# Diagnose Q10b's precise wording from the extract (I paraphrased; get exact text)
import re
t = open("is-full.txt", encoding="utf-8").read()
def norm(s): return re.sub(r"[^A-Za-z0-9]", "", s).lower()
tn = norm(t)
i = tn.find(norm("any form of nihilism that pits the inevitability"))
print("start i =", i)
# map back to raw text: search raw for a distinctive fragment
j = t.find("pits")
hits = [m.start() for m in re.finditer(r"pits", t)]
for h in hits:
    if 504000 < h < 560000:
        print("RAW ctx:", t[max(0,h-300):h+400].replace("\n", " "))
        break