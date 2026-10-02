"""Extract full text of the three Negarestani PDFs to .txt files."""
import re
import zlib


def extract(fname: str, out: str) -> str:
    data = open(fname, "rb").read()
    streams = []
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end()
        e = data.find(b"endstream", start)
        if e > 0:
            streams.append(data[start:e])
    pieces = []
    for s in streams:
        try:
            d = zlib.decompress(s)
        except Exception:
            d = s
        # only content streams with text
        if not re.search(rb"\bTj\b|\bTJ\b", d):
            continue
        # capture literal strings in ( ) shown via Tj, and TJ arrays
        for m in re.finditer(rb"\((?:[^()\\]|\\.|\((?:[^()\\]|\\.)*\))*\)\s*Tj", d):
            pieces.append(m.group(0))
        for m in re.finditer(rb"\[(?:[^[\]]*)\]\s*TJ", d):
            arr = m.group(0)
            for lit in re.findall(rb"\((?:[^()\\]|\\.)*\)", arr):
                pieces.append(lit)
    raw = b"\n".join(pieces)
    # unescape PDF string escapes
    txt = raw.decode("latin-1", "replace")
    txt = re.sub(r"\\([nrtbf()\\]|[0-7]{1,3})", lambda m: {
        "n": "\n", "r": "\r", "t": "\t", "b": "", "f": "\n",
        "(": "(", ")": ")", "\\": "\\"}.get(m.group(1)[0], chr(int(m.group(1), 8)) if m.group(1).isdigit() else m.group(1)), txt)
    txt = txt.replace("(", "").replace(")", "")
    open(out, "w").write(txt)
    print(f"{out}: {len(txt)} chars from {len(pieces)} pieces")
    return txt


for f, o in [
    ("labor-of-the-inhuman-part1.pdf", "labor-of-the-inhuman-part1.txt"),
    ("labor-of-the-inhuman-part2.pdf", "labor-of-the-inhuman-part2.txt"),
    ("cyclonopedia-negarestani.txt" if False else "cyclonopedia-negarestani.pdf", "cyclonopedia-full.txt"),
]:
    extract(f, o)