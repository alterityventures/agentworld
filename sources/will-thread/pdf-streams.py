#!/opt/homebrew/bin/python3.14
"""pdf-streams.py — decode zlib streams from a PDF, stamp-check, save raw text.
Usage: pdf-streams.py <in.pdf> <out.txt> [stamp-regex]
"""
import zlib, re, sys
from pathlib import Path

src, dst = sys.argv[1], sys.argv[2]
stamp = sys.argv[3] if len(sys.argv) > 3 else r'arXiv:\S*v\d'
raw = Path(src).read_bytes()
streams = []
for m in re.finditer(rb'stream\r?\n(.*?)endstream', raw, re.S):
    try:
        streams.append(zlib.decompress(m.group(1)))
    except Exception:
        pass
txt = b'\n'.join(streams).decode('latin-1', errors='ignore')
Path(dst).write_text(txt)
print(len(streams), 'streams,', len(txt), 'chars decoded')
hits = re.findall(stamp, txt)
uniq = sorted(set(hits))
print('stamps:', len(hits), uniq[:8] if len(uniq) <= 8 else f'{len(uniq)} distinct')