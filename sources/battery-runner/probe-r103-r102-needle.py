"""probe-r103-r102-needle.py — the last RED: the r102-block leg. Both
needles return... probe exactly which one fails on LIVE bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
a = "SWEEP-9 (the THIRD maintenance read"
b = "battery-P6-r102-sweep9-second-face-operator"
print("SWEEP-9 needle:", a in t, "| count:", t.count(a))
print("row-id needle:", b in t, "| count:", t.count(b))
i = t.find(a)
print("SWEEP-9 context:", repr(t[i - 30:i + 80]))
j = t.find(b)
print("row-id context:", repr(t[j - 40:j + 80]) if j >= 0 else "ABSENT")