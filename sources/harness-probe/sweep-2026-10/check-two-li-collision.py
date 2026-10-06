#!/usr/bin/env python3
"""RUN #29 check: the TWO-Li name collision.
The campaign's "Li" (run #26 read) = Li/Guo/Huang/Steinhardt/Andreas
2511.08579 "Training Language Models to Explain Their Own Computations"
(Transluce + MIT). But Goel 2510.05092 §7 cites "Li et al. (2025): Do
natural language descriptions of model activations convey privileged
information?" = arXiv 2509.13316, authors Millicent Li, Alberto Mario
Ceballos Arroyo, Giordano Rogers, Naomi Saphra, Byron C. Wallace (from
Goel's reference list). Fetch 2509.13316 abs page; verify title/authors/
dateline; check whether 2511.08579 abs page and Karvonen's paper cite
2509.13316 (which "Li" do the campaign primaries cite?)."""
import subprocess, os, re, json, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)

# 1) 2509.13316 abs page
r = sh("curl -sL --max-time 60 'https://arxiv.org/abs/2509.13316' -o abs-2509.13316.html")
print("2509.13316 abs rc=%d size=%s" % (r.returncode,
      os.path.getsize("abs-2509.13316.html") if os.path.exists("abs-2509.13316.html") else -1))
with open("abs-2509.13316.html", errors="ignore") as f:
    a = f.read()
t = re.search(r"<title>(.*?)</title>", a, re.S)
print("TITLE:", t.group(1).strip() if t else "MISS")
auths = re.findall(r'citation_author" content="([^"]+)"', a)
print("AUTHORS:", auths)
au = re.search(r'<div class="authors">(.*?)</div>', a, re.S)
print("AUTHORS-RAW:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", au.group(1)))[:400] if au else "MISS")
dm = re.search(r"\[Submitted on ([^\]]+)\]", a, re.S)
print("DATELINE:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", dm.group(1)))[:250] if dm else "MISS")
ab = re.search(r'citation_abstract" content="([^"]+)"', a)
print("ABSTRACT:", ab.group(1)[:1200] if ab else "MISS")

# 2) does the campaign's Li 2511.08579 abs page cite/mention 2509.13316?
with open("abs-2511.08579.html", errors="ignore") as f:
    li = f.read()
print("\n2511.08579 abs mentions 2509.13316:", "2509.13316" in li)
print("2511.08579 abs mentions 'Millicent':", "Millicent" in li)

# 3) does Goel's own text cite both Lis? (check clean.txt)
with open("goel-05092-clean.txt", errors="ignore") as f:
    g = f.read()
print("\nGoel cites 2511.08579 (campaign's Li):", "2511.08579" in g)
print("Goel cites 2509.13316 (Millicent Li):", "2509.13316" in g)
# where does 'Li et al. (2025a)' appear vs 2025b
m = re.search(r"Li et al\. \(2025a\)\s*\\?[^\n]{0,200}", g)
print("Goel 2025a ref entry:", g[g.find("Millicent")-200:g.find("Millicent")+240].replace("\n", " | ") if "Millicent" in g else "MISS")

# 4) does Karvonen clean text cite either Li id?
with open("karvonen-15674-clean.txt", errors="ignore") as f:
    k = f.read()
print("\nKarvonen cites 2509.13316:", "2509.13316" in k)
print("Karvonen cites 2511.08579:", "2511.08579" in k)
print("Karvonen has 'Millicent':", "Millicent" in k)
print("Karvonen has 'Belinda':", "Belinda" in k)