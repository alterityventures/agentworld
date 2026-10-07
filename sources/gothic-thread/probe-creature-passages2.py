# probe 2: whitespace-normalized verbatim passage checks (frank-84.txt)
# probe-creature-passages2.py
import re

raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/frank-84.txt',
           encoding='utf-8', errors='replace').read().replace('\r\n', '\n')

# map from normalized-offset back to raw line number
def norm_index(raw):
    lines = raw.split('\n')
    starts = []
    pos = 0
    for ln in lines:
        starts.append(pos)
        pos += len(ln) + 1
    norm = re.sub(r'\s+', ' ', raw)
    # binary search isn't needed; build char->line lazily below
    return norm, starts

norm, starts = norm_index(raw)

def find_norm(key):
    k = re.sub(r'\s+', ' ', key)
    i = norm.find(k)
    if i == -1:
        return None
    # find last line-start <= i
    import bisect
    li = bisect.bisect_right(starts, i) - 1
    return li + 1  # 1-based line

keys = [
    "I was benevolent and good; misery made me a fiend",
    "I am malicious because I am miserable",
    "I did not yet entirely know the fatal effects of this miserable dep... placeholder",
    "Like Adam, I was apparently united by no link to any other being in existence",
    "It was dark when I awoke; I felt cold also",
    "I was a poor, helpless, miserable wretch; I knew, and could distinguish, nothing",
    "It is with considerable difficulty that I remember the original era of my being",
    "I shall relate my events in their due order",
    "I cannot describe to you the agony of these succodings placeholder",
    "I started up and beheld a radiant form rise from among the trees",
    "I gazed with a kind of wonder",
    "innumerable birds",
    "I had saved a human being from destruction",
    "and as a kind of demon",
    "increase of happiness",
    "The fallen angel becomes a malignant devil",
    "I declared everlasting war against the species",
    "I, the desolate and deserted",
    "the fallen angel",
    "Solitary am I and cut off from man's society",
    "I remembered Adam's supplication to his Creator",
    "the fallen angel becomes a malignant devil... yet even that enemy of God and man had friends and associates in his desolation",
]
for k in keys:
    if 'placeholder' in k:
        continue
    ln = find_norm(k)
    if ln is None:
        print(f"MISS  : {k[:75]}")
    else:
        print(f"OK line {ln:5d} : {k[:75]}")