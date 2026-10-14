import re, json, urllib.request, html as H

base = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
with open(base + 'r116-dingeto-hf-papers.html') as f:
    hf = f.read()

# Decode the HTML entities on the JSON island
import html as H
unescaped = H.unescape(hf)

# find upvotes value
for pat in [r'&quot;upvotes&quot;:?([\d]+)', r'"upvotes":(\d+)', r'upvotes&quot;:(&quot;?\d+)']:
    ms = re.findall(pat, unescaped)
    if ms:
        print(pat, "->", ms[:6])

# find "submittedOnDailyAt" context (already seen): also pull "paperId",
# "authors", "ai_generated_summary"
for pat in [r'&quot;ai_generated_summary&quot;:[^&]*', r'"summary":"[^"]{50,}']:
    ms = re.findall(pat, unescaped)
    if ms:
        print(pat, "->", [s[:300] for s in ms[:3]])

# the comments count
idxs = [m.start() for m in re.finditer('comment', unescaped)]
for i in idxs[:6]:
    print("CTX:", unescaped[max(0,i-100):i+140].replace('\n', ' ')[:240])

# markdown alternate link! /papers/2607.20379.md — fetch it
req = urllib.request.Request('https://huggingface.co/papers/2607.20379.md',
                             headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=30) as r:
    md = r.read().decode('utf-8', errors='replace')
with open(base + 'r116-dingeto-hf-papers.md', 'w') as f:
    f.write(md)
print("\nMD PAGE:", len(md))
print(md[:3000])