# Diagnose the 7 misses of verify-analysis-quotes2 with char-class probes:
# smart quotes/apostrophes in the extract vs my plain quotes, plus
# ligature/char issues. Print the extract's rendering around each fail zone.
import re
t = open("is-full.txt", encoding="utf-8").read()
def squash(s): return re.sub(r"\s+", "", s)
tn = squash(t)

zones = [
  ("Q1", "rockorapieceof'", 40),           # expect apostrophe variant near 'Swiss'
  ("Q4", "title'humancanbetransferred", 0), # try without leading 'The title'
  ("Q5", "Pascal'sscams", 0),
  ("Q10", "abortednihilism", 0),
  ("Q14", "criterionofitsbetterment", 0),
  ("Q16", "openharnesses", 0),
  ("Q23", "prehistoryofintelligence", 0),
]
for tag, frag, back in zones:
    sq = squash(frag)
    idx = tn.find(sq)
    print(tag, "frag:", frag, "-> idx", idx)
    if idx >= 0:
        lo = max(0, idx-60)
        print("   ctx:", tn[lo:idx+len(sq)+120])
    print()