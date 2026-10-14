import re

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
with open(base + 'r116-dingeto-hf-papers.md') as f:
    md = f.read()

# Find the Acknowledgements / availability / code-availability section
for anchor in ['Acknowledg', 'Availability', 'Code', 'code is available', 'available at', 'contact', 'Corresponding', 'Reproducib', 'artifacts']:
    for m in re.finditer(anchor, md):
        i = m.start()
        seg = md[max(0, i-150):i+350].replace('\n', ' ')
        print(f"== '{anchor}' @ {i}: ...{seg[:420]}...\n")
        break  # first hit only

# The end of the paper (last 2500 chars)
print("== TAIL ==")
print(md[-2500:])