"""De-fragment the Simondon Parrhesia extraction: 3-5 char fragments per line.

Same fragment class as the Grant Tropos PDF: tiny glyph-cluster Tj
chunks in reading order. Merge greedily: a line of <=6 chars that is a
continuation (no terminal punctuation in buffer) joins with no space.
Then restore word spacing at lower->Upper boundaries and reflow.
Usage: /opt/homebrew/bin/python3.14 defrag-simondon.py
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
PAIRS = [
    ("simondon-ontogenesis-parrhesia-text.txt", "simondon-ontogenesis-clean.txt"),
    ("simondon-technical-mentality-parrhesia-text.txt", "simondon-technical-mentality-clean.txt"),
]

def is_fragment(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    return len(s) <= 7 and not re.match(r"^[A-Z]+[.]?$", s)

def defrag(lines: list[str]) -> list[str]:
    out = []
    buf = ""
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if is_fragment(line) and buf and not buf.endswith(("-", ".", "!", "?", ":")):
            buf = buf + line
        else:
            if buf:
                out.append(buf)
            buf = line
    if buf:
        out.append(buf)
    return out

def restore_spaces(s: str) -> str:
    # the fragments were joined without spaces; words merge.
    # Heuristic boundaries: lowercase->Upper, letter->digit, digit->letter
    s = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", s)
    s = re.sub(r"(?<=[a-z])(?=[0-9])", " ", s)
    s = re.sub(r"(?<=[0-9])(?=[A-Za-z])", " ", s)
    # after punctuation
    s = re.sub(r"(?<=[.,;:!?])(?=[A-Za-z])", " ", s)
    return s

def reflow(text: str, width: int = 80) -> str:
    lines_out = []
    for para in text.split("\n"):
        para = para.strip()
        if not para:
            lines_out.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > width:
                lines_out.append(cur)
                cur = w
            else:
                cur = (cur + " " + w) if cur else w
        if cur:
            lines_out.append(cur)
    return "\n".join(lines_out)

def main() -> None:
    for src_name, out_name in PAIRS:
        src = HERE / src_name
        if not src.exists():
            print(f"MISSING {src_name}")
            continue
        lines = src.read_text(encoding="utf-8").splitlines()
        blocks = defrag(lines)
        text = "\n".join(restore_spaces(b) for b in blocks)
        out = HERE / out_name
        out.write_text(reflow(text), encoding="utf-8")
        print(f"OK {src_name} -> {out_name} ({len(blocks)} blocks)")

if __name__ == "__main__":
    main()