"""probe-r107-needles.py — RUN 107: which entry-check needles miss the
landed bytes (the r100-D5 class diagnostic; zero fetches)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(NOTES, encoding="utf-8").read()

needles_ci = ["SWEEP-13", "GLUE CENSUS", "SET-EXACT 3/3",
              "SET-EQUAL vs r106"]
needles_cs = ["FOURTEENTH consecutive", "across SIX sweeps",
              "census read FROM the record", "D58", "trailing-comma",
              "full-capture set-equality",
              "arm A (the r100 law) 11/21 SET-EXACT"]
for n in needles_ci:
    print("CI ", repr(n), "->", n in t.upper())
for n in needles_cs:
    print("CS ", repr(n), "->", n in t)
print("ONLY-33:", "ONLY — 33 recorded" in t)
print("D57:", "D57" in t, "| D57b:", "D57b" in t)