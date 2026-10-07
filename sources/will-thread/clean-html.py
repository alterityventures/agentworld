#!/opt/homebrew/bin/python3.14
"""clean-html.py — generic arXiv LaTeXML HTML render -> clean text (strips script/style/noscript)."""
import html.parser, sys

class Cleaner(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.out = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self.skip += 1
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self.skip > 0:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.out.append(data)

src, dst = sys.argv[1], sys.argv[2]
p = Cleaner()
p.feed(open(src, encoding="utf-8", errors="replace").read())
txt = "\n".join(p.out)
open(dst, "w", encoding="utf-8").write(txt)
print("chars:", len(txt))