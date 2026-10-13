"""fix-entry-typo-r104.py — the disclosed IN-PLACE repair: the r104
entry's own typo 'the WRON arm' -> 'the WRONG arm' (caught by the
entry-check's needle pass at rev-1; the byte-frozen principle does NOT
apply here — the entry is PRE-commit, the first commit must carry the
corrected form; the repair is disclosed in the final gate's legs)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
with open(P, "r", encoding="utf-8") as f:
    t = f.read()
c1 = t.count("the WRON arm")
if c1 != 1:
    raise SystemExit(f"expected exactly 1 'the WRON arm', got {c1}")
t2 = t.replace("the WRON arm", "the WRONG arm")
c2 = t2.count("the WRONG arm")
with open(P, "w", encoding="utf-8") as f:
    f.write(t2)
print("repaired: WRON -> WRONG;", c1, "->", c2, "occurrences")