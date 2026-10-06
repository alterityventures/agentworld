import re, zlib, sys

# zlib-stream text extractor for PDFs (no pdftotext/pypdf on this box).
# Pulls FlateDecode streams, tries raw/text-preserving decodes, writes
# candidate text lines to stdout for grep-level inspection.

path = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None
data = open(path, 'rb').read()
chunks = []
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    if end == -1:
        continue
    raw = data[start:end]
    try:
        dec = zlib.decompress(raw)
        chunks.append(dec)
    except Exception:
        try:
            dec = zlib.decompress(raw.rstrip(b'\r\n'))
            chunks.append(dec)
        except Exception:
            pass

def looks_texty(b):
    return b.count(b'Tj') + b.count(b'TJ') > 0

text_streams = [c for c in chunks if looks_texty(c)]
print(f"streams total={len(chunks)} texty={len(text_streams)}", file=sys.stderr)

# Extract text-show operators crudely: (string) Tj and [..] TJ elements
outlines = []
for c in text_streams:
    s = c.decode('latin-1', 'replace')
    for tm in re.finditer(r'\((.*?)\)\s*Tj', s, re.S):
        outlines.append(tm.group(1))
    for tm in re.finditer(r'TJ', s):
        pass  # complex arrays handled below via simple bracket pull
    for am in re.finditer(r'\[((?:\((?:[^()\\]|\\.)*\)|[^\[\]])*)\]\s*TJ', s, re.S):
        parts = re.findall(r'\((?:[^()\\]|\\.)*\)', am.group(1))
        line = ''.join(p[1:-1] for p in parts)
        if line.strip():
            outlines.append(line)

text = '\n'.join(outlines)
# unescape common PDF escapes
text = text.replace('\\(', '(').replace('\\)', ')').replace('\\\\', '\\')
print(f"pulled lines={len(outlines)} chars={len(text)}", file=sys.stderr)
if out:
    open(out, 'w').write(text)
else:
    print(text[:3000])