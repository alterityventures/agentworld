"""PDF text extraction v2: content streams with BT/ET, per-stream output,
literal extraction via Tj and TJ arrays. Simple + robust for these PDFs."""
import re
import sys
import zlib


def unescape(s: str) -> str:
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            if n == "n":
                out.append("\n"); i += 2
            elif n == "r":
                out.append("\n"); i += 2
            elif n == "t":
                out.append("\t"); i += 2
            elif n in ("b", "f"):
                out.append(" "); i += 2
            elif n in "() \\":
                out.append(n); i += 2
            elif n.isdigit():
                j = i + 1
                oct_s = ""
                while j < len(s) and len(oct_s) < 3 and s[j].isdigit():
                    oct_s += s[j]; j += 1
                out.append(chr(int(oct_s, 8)))
                i = j
            else:
                out.append(n); i += 2
        else:
            out.append(c); i += 1
    return "".join(out)


def main() -> None:
    fname, out = sys.argv[1], sys.argv[2]
    data = open(fname, "rb").read()
    spans = []
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end()
        e = data.find(b"endstream", start)
        if e > 0:
            spans.append((start, data[start:e]))
    results = []
    for start, s in spans:
        try:
            d = zlib.decompress(s)
        except Exception:
            d = s
        if b"BT" not in d:
            continue
        cs = d.decode("latin-1", "replace")
        pieces = []
        # Tj with literal (handles escaped parens)
        for m in re.finditer(r"\(((?:[^()\\]|\\.)*)\)\s*(?:Tj|T\*)", cs):
            pieces.append(unescape(m.group(1)))
        # ' and " operators (show + newline)
        for m in re.finditer(r"\(((?:[^()\\]|\\.)*)\)\s*'", cs):
            pieces.append("\n" + unescape(m.group(1)))
        # TJ arrays
        for m in re.finditer(r"\[((?:[^\[\]]|\\.)*)\]\s*TJ", cs):
            arr = m.group(1)
            seg = []
            for lm in re.finditer(r"\(((?:[^()\\]|\\.)*)\)", arr):
                seg.append(unescape(lm.group(1)))
            # numbers between strings are kerning; negative big = space/newline heuristics off
            pieces.append("".join(seg))
            pieces.append("\n")
        results.append((start, "".join(pieces)))
    results.sort(key=lambda t: t[0])
    full = "\n\n".join(t[1] for t in results)
    open(out, "w").write(full)
    print(f"{out}: {len(full)} chars, {len(results)} text streams")


if __name__ == "__main__":
    main()