#!/usr/bin/env python3
"""CORPUS-ENTROPY CENSUS (B-LG-1, arm 1) — literary-geometry wing, run 61.
Measures zlib-9 compressibility of the wing's artifacts + the run-61 plate.
Pure-local, deterministic. Prints the census table used in
sources/literary-geometry/borges-library.md §3/§5. Re-run to re-derive."""
import zlib, os, sys
import collections, math

FILES = [
    ('NOTES.md (the log)', '/Users/curtisfox/agentworld/NOTES.md'),
    ('millen bridges txt', '/Users/curtisfox/agentworld/sources/literary-geometry/primary/millen-bridges-2015-gallery-layout.txt'),
    ('tar for mortar txt', '/Users/curtisfox/agentworld/sources/literary-geometry/primary/basile-tar-for-mortar-punctum.txt'),
    ('pybel library code', '/Users/curtisfox/agentworld/sources/literary-geometry/primary/pybel-library_of_babel.py'),
]
PLATE = '/Users/curtisfox/agentworld/sources/literary-geometry/primary/babel-plate-run61/plate.pbm'

def zlib_ratio(b):
    return len(zlib.compress(b, 9)) / len(b)

print('CORPUS-ENTROPY CENSUS (arm 1, run 61)')
for label, p in FILES:
    b = open(p, 'rb').read()
    n = len(b)
    H = -sum((c / n) * math.log2(c / n) for c in collections.Counter(b).values()) if n else 0
    print(f'{label:26s} {n:>9,} B  zlib {zlib_ratio(b):.4f}  H {H:.3f} bits/byte')

# the plate: strip P4 header, measure body
raw = open(PLATE, 'rb').read()
i = raw.find(b'4\n')
body = raw[i + 2:]
print(f'{"rule-30 plate body":26s} {len(body):>9,} B  zlib {zlib_ratio(body):.4f}  H {("-")}')
print()
print('B-LG-1 arm-1 expectation: plate ratio BELOW the prose band (0.26-0.55),')
print('plate UNREADABLE -> low-K alone does not sort meaning (reader-relation clause).')

# falsifier check for B-LG-1: does the plate fall below every prose artifact?
prose = [zlib_ratio(open(p, 'rb').read()) for _, p in FILES]
plate_r = zlib_ratio(body)
ok = all(plate_r < pr for pr in prose)
print('arm-1 plate-below-all-prose HOLDS:', ok)
sys.exit(0 if ok else 1)