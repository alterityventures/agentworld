# Diagnose Q10/Q14: probably the page-number stamp splits the phrase
# (Q14's zone showed 'satisfying life 506 <<<PAGE 518>>>' — the stamp +
# page-break marker interrupts the sentence mid-phrase). Check by
# searching each half separately, then patch the analysis to cite the
# split form (page-boundary artifacts, not quote errors).
import re
t = open("is-full.txt", encoding="utf-8").read()
def norm(s):
    s = re.sub(r"[^A-Za-z0-9]", "", s)
    return s.lower()
tn = norm(t)
halves = [
 ("Q10a", "any form of nihilism that pits the inevitability of extinction"),
 ("Q10b", "against reason, thinking, and the historical ambitions of rational thought is already an aborted nihilism"),
 ("Q14a", "The criterion of its betterment is its capacity at once to craft a satisfying life"),
 ("Q14b", "for itself and to entitle all minds to that life"),
 ("Q14c", "whoever or whatever it might be"),
]
for tag, frag in halves:
    print(tag, "OK" if norm(frag) in tn else "MISS")