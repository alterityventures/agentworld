import re
t = open("lwlies-del-toro.clean.txt").read()
low = t.lower()
for kw in ["misrepresent", "misunderst", "the history of frankenstein", "rough deal", "listening", "each other"]:
    hits = list(re.finditer(re.escape(kw), low))
    for m in hits[:2]:
        s = max(0, m.start() - 150)
        e = min(len(t), m.end() + 650)
        print(f"--- [{kw}] ---")
        print(re.sub(r"\s+", " ", t[s:e]))
        print()