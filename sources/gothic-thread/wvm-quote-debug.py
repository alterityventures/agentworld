import re
doc = open("witness-vs-manufacture.md", encoding="utf-8").read()
m1 = re.search(r"## 1\..*?(?=## 2\.)", doc, re.S)
print("m1 found:", bool(m1), "len:", len(m1.group(0)) if m1 else 0)
if m1:
    t = m1.group(0)
    qs = re.findall(r'"([^"\n]{60,}?)"', t)
    print("straight-quote spans>=60:", len(qs))
    qs2 = re.findall(r'"([^"\n]{30,}?)(?:"|\.\.)', t)
    print(">=30 (quote or ellipsis-close):", len(qs2))
    for q in qs2[:30]:
        print("  *", q[:80])
# maybe the file uses curly double quotes
print("curly-double count:", doc.count("\u201c"), doc.count("\u201d"))
print("straight-double count:", doc.count('"'))