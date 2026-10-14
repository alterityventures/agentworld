import re, json

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
with open(base + 'r116-dingeto-hf-papers.md') as f:
    md = f.read()
print("MD LEN:", len(md))

# find GitHub/code-release mentions
for pat in [r'[Gg]it[Hh]ub[^\)\s]*', r'github.com/[^\s\)]+', r'code[^.\n]{0,120}release[^.\n]{0,80}\.', r'release[ds][^.\n]{0,100}\.']:
    hits = re.findall(pat, md)[:12]
    print(f"\n== {pat}:")
    for h in hits:
        print("   ", h[:140])

# find 'StackOne' mention
for pat in ['StackOne', 'stackone']:
    hits = re.findall(pat, md)
    print(f"\n'{pat}':", len(hits))
    for m in re.finditer(pat, md):
        i = m.start()
        print("   ...", md[max(0, i-200):i+300].replace('\n', ' ')[:420], "...")
        break

# author note / acknowledgement
i = md.find('Acknowledg')
if i > 0:
    print("\n== ACKnowledgements region:")
    print(md[i:i+1200])