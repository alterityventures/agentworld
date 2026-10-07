# Find the extract's exact wording of the aborted-nihilism sentence —
# search raw text by 'annuls' (its end, unique) and print the zone.
import re
t = open("is-full.txt", encoding="utf-8").read()
hits = [m.start() for m in re.finditer(r"annuls", t)]
print("annuls at:", hits)
for h in hits[:3]:
    print("---")
    print(t[max(0, h-1200):h+120].replace("\n", " "))