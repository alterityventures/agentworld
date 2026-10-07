# Batch 4: Ch6 dasein of geist pp (pdf 234-247 area is ch5 start; kanzi
# naming at pdf 274+). Key targets: (a) Kanzi naming + multi-agent chapter 5
# (pdf pages 260-300), (b) ch7 ludics 364-390.
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
print("===CH5 SOCIALITY/EDUCATION (Kanzi named)===")
print(pg(263, 272))