#!/usr/bin/env python3
"""READ-ONLY: unspace search of harman clean txt (letter-split repair rule).
Maps which print pages carry which concepts; extracts loci for fourfold terms."""
import re, os
D = os.path.dirname(__file__)
C = os.path.join(D, "harman-vicarious-causation-clean.txt")
raw = open(C, "r", encoding="utf-8", errors="replace").read()

flat = re.sub(r"\s+", "", raw).lower()  # unspace, for hit-testing only
# page-stamp offsets -> page boundaries in FLAT space
page_starts = []
for m in re.finditer(r"harman-willust[^\n]*page(\d+)", raw, re.I):
    page_starts.append((m.start(), int(m.group(1)), m.end()))

def page_of(offset):
    cur = 187
    for pos, n, end in page_starts:
        # stamp at raw offset pos labels the page whose text FOLLOWS (per extractor)
        if offset >= pos and (n >= cur):
            cur = n
    return cur

probes = ["fourfold", "quadruple", "realqualities", "sensualqualities",
          "eidos", "quiddity", "allure", "caricature", "aether",
          "vicariouscausation", "fire", "cotton", "four", "structureof",
          "realobject", "sensualobject", "asymmetry", "simultaneous"]
for p in probes:
    loci = [m.start() for m in re.finditer(re.escape(p), flat)]
    pages = sorted(set(187 if loci_l == 0 else 187 for loci_l in []))
    print(f"{p!r}: {len(loci)} flat hits, flat-offsets {loci[:10]}")

# map flat-offset back into RAW offsets roughly via char-count alignment is
# messy (flattening deletes many chars) -> instead, walk raw text and build
# a parallel 'unspaced' prefix index
unspaced = []
raw_idx = []
cur = 0
for i, ch in enumerate(raw):
    if not ch.isspace():
        unspaced.append(ch.lower())
        raw_idx.append(i)
flat_str = "".join(unspaced)

stamp_events = []
for i, ch_i in enumerate(raw_idx):
    pass
# find page number active at each flat index: build from raw stamps
raw_lower = raw.lower()
stamps = [(m.start(), int(m.group(1))) for m in
          re.finditer(r"harman-willust[^p]*page\s*(\d+)", raw_lower)]

def flat_page(fi):
    # translate flat index -> raw index -> nearest preceding stamp
    ri = raw_idx[fi] if fi < len(raw_idx) else len(raw)
    active = 187
    for spos, n in stamps:
        if spos <= ri:
            active = n
    return active

print()
for p in probes:
    loci = [m.start() for m in re.finditer(re.escape(p), flat_str)]
    pages = sorted(set(flat_page(l) for l in loci))
    print(f"{p!r}: {len(loci)} hits on print pages {pages}")

# dump the flat-index window for each key term (context reconstruction)
for p in ["fourfold", "quadruple", "eidos", "quiddity", "realqualities",
          "sensualqualities", "allure"]:
    m = re.search(re.escape(p), flat_str)
    if m:
        a = max(0, m.start()-260); b = m.start()+260
        # rebuild readable: walk raw_idx
        s = ""
        for fi in range(a, min(b, len(flat_str))):
            s += raw[raw_idx[fi]]
        print(f"\n--- {p} (print p.{flat_page(m.start())}) ---\n{s}")
    else:
        print(f"\n--- {p}: NOT in flat text ---")