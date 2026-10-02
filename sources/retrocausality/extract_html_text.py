#!/usr/bin/env python3
"""Extract readable text from arXiv HTML (ar5iv/arxiv html) pages."""
import re
import sys

from html.parser import HTMLParser


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag in ("p", "div", "section", "h1", "h2", "h3", "h4", "li", "br", "tr", "figcaption", "blockquote"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip > 0:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def main(path: str, max_chars: int) -> None:
    raw = open(path, encoding="utf-8", errors="ignore").read()
    p = TextExtractor()
    p.feed(raw)
    text = "".join(p.parts)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    print(text[:max_chars])


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 60000)