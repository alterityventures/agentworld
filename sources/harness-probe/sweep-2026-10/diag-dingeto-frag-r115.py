"""diag-dingeto-frag-r115.py — spot-check stream-space fragmentation on
the dingeto PDF extract (is multi-word loss an extractor artifact or a
content risk?). File-to-file, no python3 -c."""
import re

P = "/Users/curtisfox/.hermes/cache/scratch/dingeto-pdf-clean.txt"
t = open(P, encoding="utf-8", errors="replace").read().lower()

# window around known needle contexts
for label, pat in [
    ("title-ctx", r"reader"),
    ("recap-full-ctx", r"readable\s*encodings"),
    ("coadapted-ctx", r"co-adapted"),
    ("nats-ctx", r"nat|nats"),
]:
    ms = list(re.finditer(pat, t))[:4]
    for m in ms:
        s, e = m.span()
        print(label, repr(t[max(0, s-70):e+70]))
    if not ms:
        print(label, "(no matches)")

# how do adjacent words join? sample a dense numeric passage
i = t.find("0.952")
print("0.952 ctx:", repr(t[max(0, i-160):i+120]))
# fragmented single-char runs?
runs = re.findall(r"\b[a-z]\s+[a-z]\s+[a-z]\b", t)
print("single-letter-triplet runs:", len(runs), runs[:5])