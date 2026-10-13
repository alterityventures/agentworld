"""probe-r103-notes-census-wrap.py — the NOTES census lines' true
wraps (the sync's needles must byte-match; D43's own rule)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
i = t.find("THE RUN: the r102 handoff's prio-4")
print(repr(t[i:i + 420]))
j = t.find("**6. THE FETCH CENSUS")
print("---- section 6 ----")
print(repr(t[j:j + 520]))
k = t.find("**FENCE:**")
print("---- fence ----")
print(repr(t[k:k + 400]))