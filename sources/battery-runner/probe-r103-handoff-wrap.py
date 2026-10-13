"""probe-r103-handoff-wrap.py — the HANDOFF's true wrap of the census
line (the needle lives mid-line; the D43 full-vs-bare class again —
read the BYTES)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
h = open(P, encoding="utf-8").read()
i = h.find("25 recorded")
print(repr(h[i - 220:i + 340]))
j = h.find("FENCE:")
k = h.find("recorded", j)
print("---- fence region ----")
print(repr(h[j:j + 520]))