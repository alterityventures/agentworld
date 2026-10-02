"""Probe text layers of the Negarestani PDFs (run with /opt/homebrew/bin/python3.14)."""
import re
import sys
import zlib


def stream_count_and_text(fname: str, show_examples: bool = False) -> None:
    data = open(fname, "rb").read()
    print(f"== {fname} :: {len(data)} bytes")
    # Find all stream objects
    streams = []
    for m in re.finditer(rb"stream\r?\n", data):
        start = m.end()
        e = data.find(b"endstream", start)
        if e > 0:
            streams.append(data[start:e])
    print(f"   raw streams found: {len(streams)}")
    ntext = 0
    decompressed_total = 0
    tj_examples = []
    for s in streams:
        try:
            d = zlib.decompress(s)
        except Exception:
            d = s
        decompressed_total += len(d)
        # count text-show operators in content stream
        n = len(re.findall(rb"\bTj\b|\bTJ\b", d))
        if n:
            ntext += n
            if len(tj_examples) < 6 and show_examples:
                # pull some literal strings near Tj
                for lit in re.findall(rb"\((.{1,60}?)\)\s*Tj", d)[:4]:
                    tj_examples.append(lit[:60])
    print(f"   text-show operators (Tj/TJ): {ntext}; decompressed stream bytes: {decompressed_total}")
    if show_examples and tj_examples:
        for t in tj_examples:
            print("   sample:", t[:60])


for f in [
    "labor-of-the-inhuman-part1.pdf",
    "labor-of-the-inhuman-part2.pdf",
    "cyclonopedia-negarestani.pdf",
]:
    try:
        stream_count_and_text(f, show_examples=(f != "cyclonopedia-negarestani.pdf"))
    except Exception as ex:
        print(f"   ERROR {f}: {ex}")