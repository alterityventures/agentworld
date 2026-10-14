"""extract-flownla-r114.py — the Flow-NLA paper 2609.33702's
HTML -> clean-text extractor (the Bus r111 extractor's registered
clone by name; file-to-file, no python3 -c; the D68 clone rule)."""
import html.parser
import os
import re

SRC = os.path.expanduser("~/.hermes/cache/scratch/flownla-html.html")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "sweep-2026-10", "2609.33702-clean.txt")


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