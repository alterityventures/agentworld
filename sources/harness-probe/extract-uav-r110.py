"""extract-uav-r110.py — the HTML → clean-text extractor for the UAV
paper (the sweep's own extractor form; file-to-file, no
python3 -c)."""
import html.parser
import os
import re

SRC = "/Users/curtisfox/.hermes/cache/scratch/uav-html.html"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "uav-2605.25903-clean.txt")


class P(html.parser.HTMLParser):
    def __init__(s):
        super().__init__()
        s.out = []
        s.skip = 0

    def handle_starttag(s, tag, attrs):
        if tag in ("script", "style"):
            s.skip += 1
        if tag in ("p", "div", "h1", "h2", "h3", "h4", "li",
                   "figcaption", "section"):
            s.out.append("\n")
        if tag == "br":
            s.out.append("\n")

    def handle_endtag(s, tag):
        if tag in ("script", "style"):
            s.skip = max(0, s.skip - 1)
        if tag in ("p", "div", "h1", "h2", "h3", "h4", "li", "figcaption"):
            s.out.append("\n")

    def handle_data(s, data):
        if not s.skip:
            s.out.append(data)


p = P()
p.feed(open(SRC, encoding="utf-8", errors="replace").read())
txt = "".join(p.out)
txt = re.sub(r"\n{2,}", "\n", txt)
open(OUT, "w", encoding="utf-8").write(txt)
print(len(txt))