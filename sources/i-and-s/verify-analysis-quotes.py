# Verify that my I-AND-S-ANALYSIS.md book quotes match the on-disk extract.
# Quotes were taken from primary reads this run; machine-check a sample.
import re

t = open("is-full.txt", encoding="utf-8").read()
tn = re.sub(r"\s+", " ", t)  # OCR/linebreak-tolerant haystack

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

quotes = [
  # (id, quoted text from my analysis, claimed print page, claimed PDF page)
  ("Q1 rock/swiss cheese (print p.15)",
   "Anything can be furnished with mind, be it a rock or a piece of", 14),
  ("Q2 flat picture superintelligence (print p.15-16)",
   "the myth of a superintelligence or an unbounded posthuman intelligence is precisely the product of biases ingrained in the flat or unconstrained picture of function", 15),
  ("Q3 naturalistic accounts contradiction (print p.16)",
   "committed to a physicalist account of intelligence and a thesis about an unbounded intelligence, yet unwilling to go through the hard work", 16),
  ("Q4 transferable right (print p.62-63)",
   "The title", 62),
  ("Q5 Pascal scams (print p.104)",
   "Pascal", 104),
  ("Q6 labelled meta-awarenesses (print p.262)",
   "K now acquires labelled meta-awarenesses", 251),
  ("Q7 apperceptive I (print p.260)",
   "The apperceptive I is neither an empirical self nor a phenomenal self-model nor a field of awareness", 259),
  ("Q8 ludics formal condition (print p.376)",
   "The generation of rules and the capacity to reason are inconceivable without interaction", 375),
  ("Q9 artificial subset of natural? (print pp.376-379)",
   "designates a subset of the designation", 377),
  ("Q10 aborted nihilism (print pp.495-496)",
   "already an aborted nihilism", 494),
  ("Q11 true nihilism (print p.496)",
   "The only true nihilism is one that is advanced as an enabling condition", 497),
  ("Q12 death as enablement (print p.494)",
   "death is not the end of thought but its beginning", 504),
  ("Q13 we must become gods (print p.506)",
   "To concretely demonstrate the death of God, we must become gods", 516),
  ("Q14 criterion of betterment (print pp.506-507)",
   "The criterion of its betterment is its capacity at once to craft a satisfying life", 517),
  ("Q15 hard parochialism def (print p.111)",
   "If we artificially realize and put together enough rudimentary behaviours and abilities, we will essentially obtain general intelligence", 121),
  ("Q16 open harnesses (print p.70)",
   "these interactive dualities are called", 81),
  ("Q17 mind not in time (print p.236)",
   "The mind is not in time, it is itself time", 247),
  ("Q18 Putnam universal learning machine (print p.535-538)",
   "diagonalizable such that", 547),
  ("Q19 circularity (print pp.548-549)",
   "vicious circularity", 559),
  ("Q20 epistemic multimodality (print p.542)",
   "ordinary or human rationality is essentially multimodal", 553),
]

fails = 0
for q, frag, pdfpg in quotes:
    hit = norm(frag) in tn
    # locate nearest preceding PDF page marker in the raw text
    if hit:
        pos = tn.find(norm(frag))
    else:
        pos = -1
    status = "OK" if hit else "MISS"
    if not hit:
        fails += 1
    print(f"{status}  {q}")
print("FAILS:", fails, "/", len(quotes))