"""De-fragment the Grant Tropos extraction: strip per-word letter splits.

The Tropos PDF text layer fragments words mid-word ('Ont
o
gen
y',
'ar
g
ue
'). Observed pattern: fragments are tiny (1-4 chars). Joining
fragments greedily when the previous token is NOT a complete word, or
when the fragment is a pure lowercase continuation (no space before it).

Better strategy: the text was originally extracted line-by-line in
reading order; joining ALL lines with NO space then de-fragmenting
known words is unsafe. Instead: merge a line with the previous line
when the previous line does not end a word boundary heuristically
(ends with lowercase letter AND current line starts with lowercase,
with previous line length <= 4).

Usage: /opt/homebrew/bin/python3.14 defrag-grant-tropos.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "grant-ontogeny-ontology-tropos-text.txt"
OUT = HERE / "grant-tropos-defrag.txt"

def is_fragment(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    # fragments are very short (glyph clusters)
    return len(s) <= 6 and not re.match(r"^[A-Z]+[.]?$", s)

def main() -> None:
    raw = SRC.read_text(encoding="utf-8")
    lines = [l.strip() for l in raw.splitlines() if l.strip()]
    out = []
    buf = ""
    for line in lines:
        if is_fragment(line) and buf and not buf.endswith(("-", ".", "!", "?")):
            buf = buf + line  # continuation fragment, no space
        else:
            if buf:
                out.append(buf)
            buf = line
    if buf:
        out.append(buf)
    text = "\n".join(out)
    text = re.sub(r"[ \t]+", " ", text)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT} ({len(out)} blocks)")

if __name__ == "__main__":
    main()