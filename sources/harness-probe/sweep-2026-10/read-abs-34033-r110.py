"""read-abs-34033-r110.py — file reader for the AVPO abs page (the
guard class; file to file)."""
import html
import json
import os
import re

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "abs-2609.34033.html")
t = open(SRC, encoding="utf-8", errors="replace").read()
m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>',
              t, re.S)
if m:
    txt = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    print("ABSTRACT:", txt[:1500])
m2 = re.search(r"Submitted on ([^;<]+)", t)
print("submitted:", m2.group(1) if m2 else "?")
print("versions:", re.findall(r"\[v\d\]\s*[^<]{0,40}", t)[:4])
# title + authors block
m3 = re.search(r'<h1 class="title[^"]*">(.*?)</h1>', t, re.S)
if m3:
    print("TITLE:", html.unescape(
        re.sub(r"<[^>]+>", "", m3.group(1))).strip())
authors = re.findall(r"class=\"[^\"]*authors[^\"]*\">(.*?)</div>", t, re.S)
if authors:
    print("AUTHORS:", html.unescape(
        re.sub(r"<[^>]+>", "", authors[0])).strip()[:600])
# comments
m4 = re.search(r"<td class=\"tablecell comments[^\"]*\">(.*?)</td>", t, re.S)
if m4:
    print("COMMENTS:", html.unescape(
        re.sub(r"<[^>]+>", "", m4.group(1))).strip())