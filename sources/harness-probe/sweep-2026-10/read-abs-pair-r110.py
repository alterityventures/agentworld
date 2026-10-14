"""read-abs-03280-r110.py — file reader for the Zhang & Xin
negative-result abs page + the NLA confabulation abs page (file to
file)."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
for name in ("abs-2606.03280.html", "abs-2609.33702.html"):
    p = os.path.join(HERE, name)
    t = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>',
                  t, re.S)
    if m:
        txt = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        print("=", name)
        print("ABSTRACT:", txt[:1600])
    m2 = re.search(r"Submitted on ([^;<]+)", t)
    print("submitted:", m2.group(1) if m2 else "?")
    print("versions:", re.findall(r"\[v\d\]\s*[^<]{0,30}", t)[:4])
    m3 = re.search(r'<h1 class="title[^"]*">(.*?)</h1>', t, re.S)
    if m3:
        print("TITLE:", html.unescape(
            re.sub(r"<[^>]+>", "", m3.group(1))).strip())
    authors = re.findall(r"class=\"[^\"]*authors[^\"]*\">(.*?)</div>",
                         t, re.S)
    if authors:
        print("AUTHORS:", html.unescape(
            re.sub(r"<[^>]+>", "", authors[0])).strip()[:500])
    m4 = re.search(r"<td class=\"tablecell comments[^\"]*\">(.*?)</td>",
                   t, re.S)
    if m4:
        print("COMMENTS:", html.unescape(
            re.sub(r"<[^>]+>", "", m4.group(1))).strip())
    print()