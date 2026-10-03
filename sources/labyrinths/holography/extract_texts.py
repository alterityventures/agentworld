#!/usr/bin/env python3
"""Extract readable text from the holography PDFs into .txt files.

Robust pure-python route (no external deps): decompress content streams,
pull Tj/TJ strings, decode PDF string escapes. Handles the glyph-drop
pattern (subset fonts where ligature words come out with gaps) well
enough for reading; flagged per-file where extraction quality is poor.
"""
import re
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "text"
OUT.mkdir(exist_ok=True)


def pdf_streams(raw):
    out = []
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        chunk = raw[start:end]
        try:
            out.append(zlib.decompress(chunk))
        except Exception:
            pass
    return out


ESC = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f",
       b"(": b"(", b")": b")", b"\\": b"\\"}


def decode_pdf_string(s):
    # s excludes the outer parens
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i:i+1]
        if c == b"\\" and i + 1 < len(s):
            nxt = s[i+1:i+2]
            if nxt in ESC:
                out += ESC[nxt]
                i += 2
                continue
            if nxt.isdigit():
                # octal escape up to 3 digits
                j = i + 1
                oct_digits = b""
                while j < len(s) and len(oct_digits) < 3 and s[j:j+1].isdigit():
                    oct_digits += s[j:j+1]
                    j += 1
                if oct_digits:
                    try:
                        out.append(int(oct_digits, 8) & 0xFF)
                    except Exception:
                        pass
                i = j
                continue
            i += 2
            continue
        out += c
        i += 1
    return bytes(out)


def strings_from_blob(blob):
    txt_parts = []
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)", blob):
        raw = m.group(0)[1:-1]
        dec = decode_pdf_string(raw)
        if len(dec) < 2:
            continue
        try:
            t = dec.decode("latin-1")
        except Exception:
            continue
        # skip glyph-junk lines (huge fraction of 3-4 letter font-subset names)
        if t.strip():
            txt_parts.append(t)
    return txt_parts


def is_junk_line(line):
    if not line.strip():
        return False
    words = line.split()
    if not words:
        return True
    # count of tiny fragments vs real words
    real = sum(1 for w in words if len(w) >= 4 and re.match(r"^[A-Za-z]", w))
    return real < max(1, len(words) // 3)


def extract(path):
    raw = path.read_bytes()
    blobs = pdf_streams(raw)
    if not blobs:
        return ""
    parts = []
    for b in blobs:
        parts.extend(strings_from_blob(b))
    text = " ".join(parts)
    # reflow: put sentence boundaries back
    text = re.sub(r"\s+", " ", text)
    return text


def main():
    for p in sorted(HERE.glob("*.pdf")):
        try:
            t = extract(p)
        except Exception as e:
            print(f"{p.name}: ERROR {e}")
            continue
        # quality metric: ratio of real words
        words = re.findall(r"[A-Za-z]{4,}", t)
        quality = len(words) / max(1, len(t.split()))
        out = OUT / (p.stem + ".txt")
        out.write_text(t)
        print(f"{p.stem}: {len(t)} chars, {quality:.2f} real-word ratio -> {out.name}")


if __name__ == "__main__":
    main()