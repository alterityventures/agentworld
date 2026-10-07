# Final primary batch: (a) 'History as the Elaboration of What it Means to
# Be an Artefact of the Concept' (pdf 57-67) — the open-harness/close exit;
# (b) check 'closest exit' phrase in book; (c) ch2 'Climbing with Language'
# AGI definition at print 93 (pdf 104).
t = open("is-full.txt").read()
import re
for pat in [r"closest exit", r"xenotropic", r"bootstr"]:
    hits = [m.start() for m in re.finditer(pat, t)]
    print(pat.upper(), len(hits), [t[max(0,h-100):h+140].replace("\n"," ") for h in hits[:4]])
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH2 AGI DEF (print 93)===")
print(pg(104, 107))