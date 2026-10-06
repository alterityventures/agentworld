import re, html, pathlib
def norm(t):
    t = re.sub(r"<[^>]+>", " ", t); t = html.unescape(t)
    return re.sub(r"\s+"," ",t).lower()
k = norm(pathlib.Path("karvonen-15674-html.html").read_text(errors="replace"))
i = k.find("references")
print("head ends at char", i, "of", len(k))
head = k[:i] if i>0 else k
print("head contains 'karvonen':", "karvonen" in head)
for name in ["mats","truthful ai","ens paris-saclay","anthropic","epfl","northeastern",
             "equal advising","adam.karvonen@gmail.com","constellation","coefficient giving",
             "mossing","sheshadri","daniels","lindsey","filan"]:
    print(f"  '{name}':", name in k)
pos = [m.start() for m in re.finditer("lindsey", k)]
print("lindsey positions:", pos[:10])
for p in pos[:4]:
    print("   ctx:", k[max(0,p-120):p+60])