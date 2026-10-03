"""Clean the defragged Grant Tropos text into readable prose.

Input grant-tropos-defrag.txt has words merged without spaces and
ligature/superscript encoding artifacts (002 for ff/fi, 226 for en-dash,
050/051 for quotes, 223/224 for lsquo/rsquo). Strategy: insert spaces at
lowercase-to-uppercase boundaries and after punctuation, restore the
CID-glyph substitutions, then reflow to 78 cols. Usage:
/opt/homebrew/bin/python3.14 clean-grant-tropos.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "grant-tropos-defrag.txt"
OUT = HERE / "grant-tropos-clean.txt"

# glyph-code substitutions observed in the extraction
FIXES = [
    ("002", "ff"),
    ("226", "–"),
    ("050", "“"),
    ("051", "”"),
    ("223", "‘"),
    ("224", "’"),
    ("\uf000", "fi"),
    ("—-", "—"),
]

def space_merged_words(s: str) -> str:
    # lowercase followed by uppercase: likely word boundary
    s = re.sub(r"(?<=[a-z,;:.])(?=[A-Z])", " ", s)
    # after . , ; : ? ! (when not already spaced)
    s = re.sub(r"(?<=[.,;:!?])(?=[A-Za-z])", " ", s)
    return s

def main() -> None:
    raw = SRC.read_text(encoding="utf-8")
    text = raw
    for old, new in FIXES:
        text = text.replace(old, new)
    text = space_merged_words(text)
    # normalize whitespace
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # reflow paragraphs to 78 cols
    lines_out = []
    for para in text.split("\n"):
        para = para.strip()
        if not para:
            lines_out.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > 78:
                lines_out.append(cur)
                cur = w
            else:
                cur = (cur + " " + w) if cur else w
        if cur:
            lines_out.append(cur)
    OUT.write_text("\n".join(lines_out), encoding="utf-8")
    print(f"wrote {OUT}")

if __name__ == "__main__":
    main()