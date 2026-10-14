import re, json

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'

# 1. monitorable-belief-state full tree: look for 'lieworld' (the deliberate-concealment
#    experiment — the substack's "Catching a model that hides a secret")
with open(base + 'r116-dingeto-monitorable-belief-state-tree.json') as f:
    tree = json.load(f)
print("lieworld paths:", [p for p in tree if 'lieworld' in p])
print("concealworld paths:", [p for p in tree if 'concealworld' in p])

# 2. Read the full README tail (the "Start here" links + any code-status claims)
with open(base + 'r116-dingeto-monitorable-belief-state-readme.md') as f:
    rm = f.read()
print("\n== README TAIL ==")
print(rm[2800:5450])

# 3. The fmap-alignment-probing README (what is fmap?)
with open(base + 'r116-dingeto-fmap-alignment-probing-readme.md') as f:
    fp = f.read()
print("\n== FMAP-ALIGNMENT-PROBING README (full) ==")
print(fp[:4000])