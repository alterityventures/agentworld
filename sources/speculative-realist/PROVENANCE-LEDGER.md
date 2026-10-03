# PROVENANCE LEDGER — ADVERSARY FILE 5 (Brassier / Bataille)
# Written 2026-10-04, kanban t_502215e5. All quotes machine-verified
# against primary text on disk THIS RUN (verify_readable.py +
# verify_halves.py + verify_b4c.py + the bataille verify_* scripts;
# rerun any of them to reproduce a GREEN).

## Sources on disk (this run)

1. Brassier, Nihil Unbound: Enlightenment and Extinction (Palgrave
   Macmillan 2007). PDF: brassier-nihil-unbound.pdf (1.6MB, 291 pages,
   thecharnelhouse.org scan). Text layer extracted by stream
   decompression: brassier-nihil-unbound-clean.txt (782K chars) and the
   readable decoding brassier-nihil-unbound-readable.txt. EXTRACTION
   NOTES (artifact classes, all documented):
   - The PDF interleaves two-column page pairs in single content
     streams (pp. xi-xii preface, p.239 conclusion): quotes spanning
     those joins are verified HALF-BY-HALF and the join is a
     provenance note, not a transcription variance.
   - Line-break hyphens ('exis-tence') and cp1252 quote escapes
     ('\x91' -> U+2018 via Windows-1252 remap) decoded in
     brassier-nihil-unbound-readable.txt.
   - Page numbers recoverable from the PPL-UK_NU-Brassier stamps.
2. Bataille, Visions of Excess: Selected Writings 1927-1939 (Stoekl
   trans., U Minnesota Press 1985). PDF bataille-visions-of-excess.pdf
   (image-only scan) + the archive.org pre-OCR text
   bataille-visions-of-excess-djvu.txt (753K chars, item
   georges-bataille-visions-of-excess-selected-writings-19271939).
   'The Notion of Expenditure' (1933) at pp.116-129.
3. Bataille, The Accursed Share Vol. 1: Consumption (Hurley trans.,
   Zone Books 1991). Archive.org item
   the-accursed-share-volume-1-consumption-by-georges-bataille-robert-hurley-z-lib.org_
   -> bataille-accursed-share-djvu.txt (327K chars). The other item
   (accursedshareess0000bata) serves 401 — do not use.

## Brassier quote ledger (16/16 verified; B2/B4 by verified halves)

B1  "nihilism in its most 'naive' acceptation: existence is worthless" (Preface, p.x) — GREEN contiguous
B2  "The disenchantment of the world deserves to be celebrated as an achievement of intellectual maturity, not bewailed as a debilitating impoverishment" (Preface, p.xi) — GREEN both halves (two-column join)
B3  "the unavoidable corollary of the realist conviction that there is a mind-independent reality" (Preface, p.xi) — GREEN
B4  "indifferent to our existence and oblivious to the 'values' and 'meanings' which we would drape over it in order to make it more hospitable. Nature is not our or anyone's 'home', nor a particularly beneficent progenitor" (Preface, p.xi) — GREEN both halves; 'anyone\\' backslash artifact noted
B5  "Thinking has interests that do not coincide with those of living" (Preface, p.xi) — GREEN
B6  "meaning of being must be abandoned as an antiquated superstition" (p.116) — GREEN
B7  "nothing has ever meant anything" (p.129, of the naturalized-epistemology variant) — GREEN
B8  "human reason is revealed to have been an insect's waking dream" (p.46, ch2) — GREEN
B9  "converting thinking into algorithmic compulsion: the inorganic miming of organic reason" (p.47) — GREEN
B10 "the artificialization of intelligence, the conversion of organic ends into technical means and vice versa, heralds ... purposeless intelligence supplants all reasonable ends" (pp.47-48) — GREEN (B10/B11 contiguous)
B12 "philosophy achieves a binding of extinction, through which the will to know is finally rendered commensurate with the in-itself" (p.239) — GREEN
B13 "the subject of philosophy must also recognize that he or she is already dead, and that philosophy is neither a medium of affirmation without correspondence nor a source of justification, but rather the organon of extinction" (p.239) — GREEN (p.239 interleave joined; both halves verified)
B14 "everything is dead already" (p.239) — GREEN
B15 Ligotti epigraph: "There is nothing to do and there is nowhere to go / There is nothing to be and there is no-one to know" — GREEN (book epigraph, p.v)
B16 Weinberg epigraph: "The more the universe seems comprehensible, the more it also seems pointless" — GREEN (epigraph, p.x)

## Bataille (Notion of Expenditure) ledger — all GREEN

V1  "luxury, mourning, war, cults, the construction of sumptuary monuments, games, spectacles, arts, perverse sexual activity" (p.118)
V2  "the accent is placed on a loss that must be as great as possible in order for that activity to take on its true meaning" (p.119)
V3  "This principle of loss, in other words, of unconditional expenditure" (p.119)
V4  "at the mercy of a need for limitless loss, which exists endemically in a social group" (p.123)
V5  "power to lose. It is only through loss that glory and honor are linked to wealth" (p.123; OCR hyphen 'char-acterized' noted)

## Bataille (Accursed Share) ledger — all GREEN

A1  "The origin and essence of our wealth are given in the radiation of the sun, which dispenses energy — wealth — without any return" (p.28)
A2  "The sun gives without ever receiving" (p.28)
A3  "Solar radiation results in a superabundance of energy on the surface of the globe" (p.29)
A4  "Only the impossibility of continuing growth makes way for squander" (p.29)
A5  "what constitutes the gift's power, which one acquires from the fact of losing" (p.69)
A6  "to combine the limitless movements of the universe with the limit that belongs to him" (p.69)
A7  "the ideal would be that a potlatch could not be repaid" (p.70)
A8  Aztec sacrifice: the priest "tore out the heart, which he at once offered to the sun" (p.52)
A9  "assign a large share of the excess — deliberately and without return — to raising the global standard of living" (p.187, the Marshall Plan passage; OCR tilde artifact in djvu)
A10 "there is no growth but only a luxurious squandering of energy in every form! The history of life on earth is mainly the effect of a wild exuberance" (p.33)
A11 "The gift does not mean anything from the standpoint of general economy; there is dissipation only for the giver" (p.69; djvu hyphen join)
A12 The umbilical-cutter's speech: "your duty is to give the sun the blood of your enemies to drink" (p.53, Aztec warfare)

## Extraction scripts (kept, reproducible)

- extract_brassier.py / clean_brassier.py — PDF -> text
- verify_readable.py, verify_halves.py, verify_b4c.py — Brassier checks
- extract_bataille.py, find_bataille_text.py — VoE text route
- verify_bataille_quotes.py / 2.py — VoE checks
- find_accursed.py, verify_accursed_quotes.py — Accursed Share route/checks
- verify_all_quotes.py — the combined 30-quote pass (26 direct GREEN,
  4 resolved by the artifact-class diagnoses above)

Ledger complete. Adversary file may cite any of the above.