"""Reflow the glyph-fragmented Grant Tropos extraction into readable text.

The Tropos PDF encodes text as many small Tj chunks, one fragment per
line (e.g. 'Ont
o
gen
y'). Strategy: join all lines, collapse whitespace,
then re-split on sentence boundaries. Words are recoverable because the
fragments concatenate in reading order. Usage:
/opt/homebrew/bin/python3.14 reflow-grant-tropos.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "grant-ontogeny-ontology-tropos-text.txt"
OUT = HERE / "grant-ontogeny-ontology-tropos-reflowed.txt"

def main() -> None:
    raw = SRC.read_text(encoding="utf-8")
    # join every line (fragments concatenate in reading order)
    joined = " ".join(line.strip() for line in raw.splitlines() if line.strip())
    # collapse multiple spaces
    joined = re.sub(r"\s+", " ", joined).strip()
    # put sentence breaks after . ! ? followed by space + capital
    joined = re.sub(r"([.!?])\s+(?=[A-Z])", r"\1\n", joined)
    # reflow each sentence to <= 78 cols
    lines = []
    for para in joined.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > 78:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w) if cur else w
        if cur:
            lines.append(cur)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT} ({len(lines)} lines)")

if __name__ == "__main__":
    main()