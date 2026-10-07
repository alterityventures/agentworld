import re
t = open("lwlies-del-toro.clean.txt").read()
m = re.search(r"listening", t, re.I)
if m:
    print("LWLIES HAS 'listening':", re.sub(r"\s+", " ", t[max(0, m.start() - 350):m.end() + 400]))
else:
    print("LWLIES: no 'listening'")
for kw in ["It's about the human spirit", "cautionary tale", "not a horror", "sympathy is", "empathy"]:
    hits = list(re.finditer(re.escape(kw), t, re.I))
    print(f"[{kw}] hits: {len(hits)}")
    for h in hits[:1]:
        print("   ", re.sub(r"\s+", " ", t[max(0, h.start() - 200):h.end() + 350]))