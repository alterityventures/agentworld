#!/opt/homebrew/bin/python3.14
"""Diag 2: for the two failing long needles, find the longest matching
prefix and hexdump the divergence point (haystack vs needle)."""
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[\u200b\u200c\u200d\ufeff]+", "", s)
    s = (s.replace("\u2018", "'").replace("\u2019", "'")
          .replace("\u201c", '"').replace("\u201d", '"')
          .replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-"))
    s = re.sub(r"\s+", " ", s)
    return s

jian = norm((BASE / "jian-clean.txt").read_text(encoding="utf-8"))

needle = norm('span a "metacognitively reportable space" with dimensionality '
              'substantially lower than that of the full space')
anch = norm('span a "metacognitively reportable space"')
i = jian.find(anch)
print("anchor idx:", i)
seg = jian[i:i + len(needle) + 40]
print("haystack seg:")
for k, ch in enumerate(seg):
    if k < len(needle) and ch != needle[k] and k >= len(anch):
        print(f"  DIVERGE at +{k}: hay={ch!r} (U+{ord(ch):04X}) needle={needle[k]!r} (U+{ord(needle[k]):04X})")
        lo = max(0, k - 12)
        print("  hay hex:", " ".join(f"U+{ord(c):04X}" for c in seg[lo:k + 12]))
        print("  ned hex:", " ".join(f"U+{ord(c):04X}" for c in needle[lo:k + 12]))
        break
else:
    print("  full needle prefix matches:", needle in jian)
print("raw seg:", seg)