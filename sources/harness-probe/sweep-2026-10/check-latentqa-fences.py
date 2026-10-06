#!/usr/bin/env python3
"""Verify the run-#28 fence facts from the fetched abs pages (no
hand-claims): LatentQA-Steinhardt share; Karvonen-likeness of names
across the two clusters; and the Cheng-et-al attribution question.
Reads abs-2412.08686.html, abs-2511.08579.html, abs-2606.32038.html,
abs-2512.15674.html — all on disk."""
import re, pathlib

def norm(t):
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def authors(path):
    raw = pathlib.Path(path).read_text(errors="replace")
    return [norm(a) for a in re.findall(r'citation_author" content="([^"]*)', raw)]

pan = authors("abs-2412.08686.html")
li = authors("abs-2511.08579.html")
guo = authors("abs-2606.32038.html")
karv = authors("abs-2512.15674.html")

print("PAN  authors:", pan)
print("LI   authors:", li)
print("GUO  authors:", guo)
print("KARV authors:", karv)

def overlap(a, b):
    sa, sb = set(x.lower() for x in a), set(x.lower() for x in b)
    return sorted(sa & sb)

print()
print("Pan ∩ Li:", overlap(pan, li))
print("Pan ∩ Guo:", overlap(pan, guo))
print("Pan ∩ Karvonen:", overlap(pan, karv))
print("Li ∩ Karvonen:", overlap(li, karv))
print("Guo ∩ Karvonen:", overlap(guo, karv))

# surname-level check across all four
surnames = lambda xs: set(x.split(",")[0].strip().lower() for x in xs)
for name, xs in [("PAN", pan), ("LI", li), ("GUO", guo), ("KARV", karv)]:
    print(name, "surnames:", sorted(surnames(xs)))