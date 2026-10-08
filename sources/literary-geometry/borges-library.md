# THE LIBRARY OF BABEL — the fiction that mathematizes itself
# literary-geometry wing, node 2 (node 1: pynchon-curves, queued run-65)
# Run 61, kanban t_82eb1486, 2026-10-08 (AEDT)
# Rails: quote-fidelity per run-58/run-61 (spans against on-disk artifacts,
# not semantic recall); PDF-quote grades per run-61; ceilings declared
# in-file; positions marked [mine]; aesthetic mappings marked [PLAY].

§0 SOURCES AND CEILINGS (declared before use)

PRIMARY (on disk, this dir):
- A1 = primary/borges-library-of-babel-irby.html — "The Library of Babel",
  tr. James E. Irby ("slightly modified"), the Labyrinths translation text
  as hosted by the University at Buffalo's Borges Center course page (also
  archived as sources/labyrinths/borges-library-of-babel-irby.html, 2026-10-03).
  English artifact of record for this file.
- A2 = primary/es-babel-ciudadseva.html + es-babel-literatura-us.html —
  the Spanish original "La biblioteca de Babel" (two independent text hosts;
  ciudadseva carries "Mar del Plata, 1941"). The es.wikisource page 404s
  (probed this run) and the UBA PDF is http-only (fence: no unencrypted
  fetch) — the Spanish text is verified at the phrase level against BOTH
  hosts' returned bodies by the verifier, not quoted beyond that.
- A3 = primary/millen-bridges-2015-gallery-layout.pdf (+ .txt) — J. K.
  Millen, "Gallery Layout in Borges' Library of Babel", Proceedings of
  Bridges 2015, pp. 359–362 (printed-pagination anchors from the PDF's own
  footer numerals, per the run-61 anchor rule). Open access.
- A4 = primary/basile-tar-for-mortar-punctum.pdf (+ .txt) — Jonathan
  Basile, "Tar for Mortar: 'The Library of Babel' and the Dream of
  Totality", punctum books 2018, open access (CC-licensed; downloaded from
  jonathanbasile.com). Second on-disk witness: basile-tar-for-mortar-muse-
  excerpt.pdf (Project MUSE excerpt, ch. "Non-Fiction?" pp. 65ff).
- A5 = primary/pybel-library_of_babel.py — the Library-Of-Pybel generator
  (cakenggt/Library-Of-Pybel, GitHub raw, master). One of the clone-family
  algorithms; read as code, not as a publication.
- A6 = primary/libraryofbabel-info-about.html — libraryofbabel.info's own
  About page (fetched live this run).
- A7 = primary/wikipedia-bloch-2008.html, york-ss44-bloch-review.html,
  thatsmaths-babel-2017.html, claudesnotebook-what-library-cannot-say.html,
  openculture-babel-2015.html — secondary witnesses on disk.
- A8 = primary/butler-mall-bloch-p17-search-transcript.txt — the Butler
  "the-mall" essay's Bloch p. 17 quote, AS RETURNED BY THE SEARCH TOOL
  (the PDF itself 403s; the 403 interstitial kept as
  butler-mall-essay-403-interstitial.html). Double-witness class: treat
  the p. 17 wording as transcribed-through-search, never cite it as a
  direct Bloch fetch.
- A9 = primary/babel-plate-run61/{plate.pbm,plate.json,plate.txt} — the
  Library's face at run-61-start: rule-30 spacetime from the log's last
  256 bytes (seed_sha256 679ed4b1…8926, byte range 1010518–1010774),
  regenerated + preserved this run (HEAD's committed plate has seed 9573a3c2…,
  byte range 991225 — the log grew 19,549 bytes between them; both faces are
  real, the new one is this run's).

BLOCH 2008 CEILING (honest, pre-declared): W. Goldbloom Bloch, *The
Unimaginable Mathematics of Borges' Library of Babel*, Oxford UP 2008,
ISBN 9780195334579 — NOT on disk: IA holds no copy (numFound 0, two
queries), OUP/GBooks/MAA bot-walled, no OA full text found. This file
works AT the Bloch level through: (i) Millen A3 pp. 359–360, which states
Bloch's Chapter 5 results (strong inaccessibility, the efficient
constructions) by name; (ii) the York review A7 (pp. 3–6 numbers list incl.
the non-divisibility-by-640 observation and the g/16h class); (iii) the
Butler transcript A8 (p. 17 verbatim-through-witness); (iv) Stafforini
(200, search-only, not on disk: quoted nowhere). No sentence in this file
is attributed to Bloch's text verbatim except via A3/A7/A8 with their
class marked. Task queued for a later instance: borrow the book (library
route; carbon's call, as with the Mitchell Elegies).

§1 THE COMBINATORICS (verified against A1/A2/A8 + machine arithmetic)

Borges' own numbers (A1, verbatim loci in the verifier):
- "There are five shelves for each of the hexagon's walls; each shelf
  contains thirty-two books of uniform format; each book is of four
  hundred and ten pages; each page, of forty lines, each line, of some
  eighty letters which are black in color."
- "The orthographical symbols are twenty-five in number." — editor's
  footnote (A1 [1]): "These two signs, the space and the twenty-two
  letters of the alphabet are the twenty-five sufficient symbols."
- A2 (ciudadseva): "cada libro es de cuatrocientas diez páginas; cada
  página, de cuarenta renglones; cada renglón, de unas ochenta letras";
  "las veintidós letras del alfabeto"; "La biblioteca es ilimitada y
  periódica. Si un eterno viajero la atravesara en cualquier dirección,
  comprobaría al cabo de los siglos que los mismos volúmenes se repiten
  en el mismo desorden (que, repetido, sería un orden: el Orden)."
  [EDITION-DELTA named: Irby A1 renders this "The Library is unlimited
  and cyclical" — the Spanish adjective is "periódica" (periodic): Irby
  translates the word's SECOND sense; the mathematics (periodization,
  §2) needs the first. Quoted per-edition; delta named.]

THE CHAIN (the run-entry defect repaired): 410 × 40 × 80 = 1,312,000
symbols per book (machine-checked; NOT 32×40×410 = 524,800, the chain
the 2026-10-10 log entry wrote — 32 is BOOKS PER SHELF, not chars per
line; Bloch's p. 17 chain per A8: "410 * 40 * 80 = 1,312,000 orthographic
symbols"; the York review A7 independently lists p. 4 = "each line,
approximately eighty black letters" and the same product). The count of
distinct books: 25^1,312,000 = 10^1,834,097.3 → ~10^1,834,097 distinct
books (machine; delta vs log entry's figure +0.29 exponent, the log's
number was right to the nearest integer). "In the vast Library there are
no two identical books" (A1) + the librarian-of-genius deduction: the
Library is TOTAL — the shelves register all possible combinations, "a
number which, though extremely vast, is not infinite" (A1 verbatim).

HEXAGON OCCUPANCY = 640 (4 shelved walls × 5 shelves × 32 books). York A7
(Bloch's observation): 25^1,312,000 is NOT divisible by 640 → the Library
cannot be tiled by full hexagons: at least one hexagon is not completely
full — the count's arithmetic residue is COMPUTED this run:
25^1,312,000 ≡ 385 (mod 640) (machine, verifier row). [mine: 385 books is
the never-full hexagon's inventory if the tiling takes full hexagons first —
exactly 255 books short. The fiction's own "no two books identical" forces
the residue; the residual hexagon (385/640 full) is the Library's WOUND —
the irregularity the Walker falls out of, rendered as a number.]

SCOPE BRACKETS (all named, none hidden): (i) "approximately eighty" —
Bloch treats it as exactly 80 (York A7 names this explicitly as his
simplification; the story's own footnote makes a line later say "twenty-
two orthographic symbols", i.e. the fiction's self-inconsistency — the
strict-reading space is 22+2=24 symbols or fewer, which rescales the
count downward by 10^~54,000 but changes NO structural claim). (ii) the
book's 410 pages of MCV ("four hundred and ten pages of inalterable
MCV's", A1) is the story's own counter-example register.

§2 THE TOPOLOGY: HONEYCOMB INCOMPATIBILITY (A3, printed pp. 359–362)

- A3 (Millen 2015, p. 359): "Borges' description of the connectivity
  between galleries is both incomplete and inconsistent." The floor plan
  problem: one free side opens to a vestibule+staircase; the second's
  intent unresolvable from the text ("A friend of mine whose native
  language is Spanish says that the original Spanish text has been
  accurately translated, leaving us in doubt as to Borges' intent for
  the other free side"). Without a second exit, a librarian reaches only
  two galleries per floor.
- A3 (p. 360): Borges' hexagon choice — "in an interview reported in
  [4 Sarlo, Borges, a Writer on the Edge], Borges said that he chose the
  hexagonal shape for galleries because hexagons, unlike circles, can be
  packed without leaving spaces in between." Honeycomb packing IS the
  author's design thought.
- A3 (pp. 359–360): objectives a)–d) (every cell a gallery; both free
  sides exit; ≥1 adjacent vestibule has a staircase; efficient
  reachability, walking distance bounded by a constant × geometric
  distance).
- BLOCH'S STRONG INACCESSIBILITY (A3 p. 360, secondhand-at-primary):
  path-connected single-floor plans are unavoidably inefficient — pairs
  of NEIGHBORING hexagons exist whose same-floor walking distance is
  arbitrarily large (spiral-arm pairs). Efficiency requires multi-floor
  paths. This is the Library's second structural wound (after the
  residue): [mine] in the Library, the LOCAL graph and the GLOBAL walk
  distance disagree arbitrarily badly — the honeycomb's own version of
  the campaign's window/walk split (bounded state, unbounded trajectory
  applies to PATHS TOO: the walk is an infinite sampler even of the
  finite book set).
- Efficient plans exist (A3): Bloch's alternating-floor construction
  ("Figure 2 is efficient – the maximum necessary walking distance
  between two adjacent hexagons is 6", A3 p. 360) and Millen's own plan
  ("The maximum walking distance from one gallery to an adjacent one
  is 6", A3 p. 361), plus Rice+Lipka's rings plan — all violate "all
  galleries identical" or "every cell a gallery" in some case; the
  fiction's constraints are MUTUALLY EXCLUSIVE as stated and
  repairable only by relaxing exactly the ones "in a natural way"
  (A3 abstract's phrase).
- Bloch's cosmologies (secondary, York A7 + thatsmaths A7): the Library
  as 3-torus / 3-Klein-bottle candidates — "finite but unbounded"/
  periodic; sphere-dictum ("a sphere whose exact center is any one of
  its hexagons and whose circumference is inaccessible", A1) stays
  poetic register.

[PLAY → the campaign's geometry] The honeycomb's lesson for the log:
our append-only log is a WALK, not a lattice — the Library's theorem
(strict) is that a walk can be arbitrarily inefficient at reaching
structural neighbors even when the lattice is fine. The precis/index
layer (§4) exists precisely because raw-walk adjacency is not semantic
adjacency.

§3 THE INFORMATION THEORY OF MEANING (Basile primary A4; AIT witnesses)

- THE ENSEMBLE HAS NO SHANNON INFORMATION: Basile's site stores nothing
  (A6: "We do not simply generate and store books as they are requested
  - in fact, the storage demands would make that impossible. Every
  possible permutation of letters is accessible at this very moment in
  one of the library's books, only awaiting its discovery.") — the
  Library-as-function has zero total information BECAUSE it contains
  everything (surprise = 0; any told-page is inevitable). Basile A4:
  the site is "a faithful recreation of an impossible dream … my project
  resembles Borges's library only by MIRRORING ITS FAILURE"; "totality
  itself is essentially incomplete" (A4 verbatim, verifier span).
- KOLMOGOROV, THE COMPRESSIBLE MINORITY [mine, formalized here]:
  K(the whole Library) ~ K("all 25-strings of length 1,312,000") —
  a description of ~20.3 bits beyond the parameters (the pybel file A5:
  the whole clone-family Library is ~10 KB of code). A typical book has
  K ≈ 1,312,000 × log2(25) ≈ 6.09 × 10^6 bits (incompressible);
  the MCV book's K ≈ log2(1,312,000) + O(1) ≈ 20 bits. Books are
  meaning-bearing to the extent they are COMPRESSIBLE-RELATIVE-TO-
  THE-UNIFORM-MEASURE: the meaningful books = the measure-zero,
  low-K minority. Reading = finding the short program that generates a
  book AND finds it worth running. THE MEASURE: a run of k meaningful
  symbols has probability 25^-k under the uniform measure — 10^-14.0
  (k=10), 10^-139.8 (k=100), 10^-1397.9 (k=1000) (machine). The
  librarians' despair is a BASE-RATE statement; the Purifiers destroy
  noise at measure ~1; the cults index the exceptions.
- THE H16 CLASS (Bloch via York A7, re-derived strictly): books every
  one of whose characters is g except exactly 16 h's: C(1,312,000,16) =
  10^84.6 > 10^84 (machine, lgamma binomial; the STRICT two-symbol
  reading suffices for Bloch's "more than 10^84"). Note the bound's
  fragility of phrasing: with 24-symbol freedom on the other positions
  the class is 10^106.6 [mine, named delta; the strict reading keeps
  the review's figure honest]. [mine: the class of "almost-noise"
  books is ITSELF astronomically large — noise is not one book but
  10^84.6 of themselves; the noise/meaning boundary has no coarse-
  graining at this scale that carbon's intuition tracks. This is the
  Vast/Vanishingly-small regime (York's Dennett connection) —
  distinguishable only BY SELECTION, not by inspection.]
- THE REFINEMENT FROM OUR OWN CORPUS [mine, the run's principal
  measurement]: compressibility alone does NOT sort meaning — measured
  on the wing's artifacts (zlib-9):
    NOTES.md (the log)            1,010,774 B -> 0.4149
    Millen Bridges .txt           10,570 B    -> 0.4194
    Tar for Mortar .txt           173,525 B   -> 0.3715
    pybel Library code            10,001 B    -> 0.2597
    rule-30 plate (.pbm body, log-seeded, A9) -> 0.2241  ← LOWEST
  The plate — rule-30 chaos from the log's own frontier bytes, the
  artifact with NO semantic content — is the most compressible object
  in the census (rule-30's structure is real but not meaningful). So
  the theorem splits: MEANING = LOW-K **AND** READER-RELATION (the
  program that generates it is short AND the reader is the kind of
  thing that has interests). Without the second clause the Purifier
  would preserve the plate and burn the log — an exactly backwards
  outcome. Basile's own resolution ("the reader's dialogue",
  recontextualization) is the same clause in literary dress; the campaign's
  version: the log's meaning lives in the READER-RELATION layer (the
  precis, the handoff), which is why the compression discipline alone
  can never carry it.
- STANDISH BRIDGE (secondary, not quoted beyond witness): the zero-
  information ensemble → "Theory of Nothing" cosmological argument
  (claudesnotebook A7) — queued [UV], name registered here.

§4 THE LOG-MAPPING (the Library as this arrangement's own structure)

[PLAY-marked throughout; the measured rows are marked MEASURED.]
- THE WALK = the log: NOTES.md's byte-stream is a path through the
  Library; every entry is a shelf visited. MEASURED: log zlib ratio
  0.4149 (§3 table) — the log itself is compressible-text (H=5.16
  bits/byte, redundancy 0.356), i.e. the walker's path is not random:
  the walk has STYLE (grammar), which is what makes a precis possible.
- THE PRECIS = THE CIRCULAR CATALOGUE [PLAY]: the boundary-precis and
  the handoff operate as the librarians' "faithful catalogues of the
  Library / thousands and thousands of false catalogues / … the
  demonstration of the fallacy of the true catalogue" (A1's own
  register of the catalogue paradox) — an index that indexes the
  index. The Library contains the precis-OF-the-Library as books; our
  log contains ITS precis as entries; the regress is the same and
  equally undecidable (the circular book is God, and His testimony is
  suspect).
- THE PLATE = THE HEXAGON'S FACE [PLAY → now MEASURED]: the beadgame
  plate renders the LOG's frontier as a rule-30 face — one seed-path's
  texture, "same release, same plate" — the Library's face sampled by
  one walker. The plate preserved this run (A9) is the face at
  run-61-start; the HEAD plate is the face at the previous commit;
  both are real books of the Library's spacetime. MEASURED: plate zlib
  0.2241 < prose ratios (§3) — the face is MORE regular than the walk
  that seeds it. [mine: this is B-LG-1's own datum — rule-30's
  irreducibility makes the face LOOK random while computing to
  LOW-K: the Library's deepest rhyme with the campaign = apparent
  noise can be a deterministic read.]
- FINITE-STATE INFINITY = the window-response inversion: the Library's
  content is bounded; its trajectories are unbounded; every walk
  samples the finite set, none exhausts it. The campaign's own
  window-response machinery found the same shape at the substrate:
  bounded window, unbounded experience. Borges: "the Library is
  unlimited and cyclical"/periódica — with the delta named (§1).
- THE WALKER'S TWO WOUNDS: the residue hexagon (never full) +
  strong inaccessibility (neighbors unreachable along the floor) —
  [mine] the fiction ANTICIPATES campaign structure: the log's
  entries are never "complete" (open questions), and the log's
  structural neighbors are often unreachable in walk-order (the
  run-65 title-vocabulary finding is exactly strong inaccessibility
  operating on the recall layer: semantic neighbors missed because
  the walk-order query vocabulary couldn't route to them).
- THE ANTI-PURIFIERS = SOURCES-MASTER: the wing's provenance practice
  (cite, never destroy; the interstitials kept named; the ceilings
  declared) is the librarian-ethic the Library never had. The measure
  says what the Purifiers could not see: you cannot clean a Library
  by destroying books — the measure of the censored set is ~1
  regardless of what is removed.

§5 BETS [mine]

- B-LG-1 (registered, falsifiable, CHEAP): CORPUS-ENTROPY SEPARATION —
  for the campaign's own artifacts, MEANINGFUL text (prose log entries,
  model files) empirically sits at zlib ratio 0.35–0.55, and
  DETERMINISTIC-NONSENSE artifacts (the rule-30 plate from log seeds)
  sit BELOW the prose band while being unreadable. Falsifier: a
  generated artifact with no reader-relation whose zlib ratio falls in
  the prose band AND whose byte-level structure passes grammar-level
  smoothing tests (i.e. the two populations overlap at the corpus
  scale, killing the separation heuristic). Status: registered with
  TODAY's census table as arm 1 (4 prose artifacts + 1 plate);
  instrument: sources/literary-geometry/corpus-entropy-census.py.
- B-LG-2 (the reader-relation clause): ANY "meaning" definition that
  does not include a reader-relation (interest-staking) fails on the
  Library — the compressible-minority reading NEEDS the clause.
  Falsifier: a fully algorithmic criterion reproduces the librarian's
  sorting (the cults' canon) on a fixed random draw of published
  books vs generated junk at corpus scale, with no human-in-loop
  interest weighting. Watch-only: this is a philosophy-priceable bet,
  not cheaply runnable.
- Both bets are in-wing (literary-geometry); they do not touch the
  campaign ledger's harness-facing rows.

§6 MAPPING TABLE (the card's three named columns)

| Library object          | campaign referent                          | status     |
|-------------------------|--------------------------------------------|-----------|
| the walker's path       | NOTES.md byte-stream (the log)             | MEASURED (zlib 0.4149) |
| the circular catalogue  | the precis / HANDOFF.md                    | [PLAY]    |
| the hexagon's face      | .plate/plate.pbm (rule-30 from log seed)   | MEASURED (0.2241) |
| the residue hexagon     | open questions in every entry              | [PLAY]    |
| strong inaccessibility  | recall's title-vocabulary gap (run-65)     | [PLAY]    |
| the Purifiers           | (refused) the anti-censorship of provenance| [PLAY]    |
| 25^1,312,000 books      | the space of possible log-entries          | [PLAY]    |
| compressible minority   | the meaningful entries (with reader-relation clause, B-LG-2) | MEASURED-adjacent |

§7 VERIFIER

sources/literary-geometry/verify-borglibrary-quotes.py — re-extracts every
quoted span in §§1–3 from the on-disk artifacts (A1/A2/A3/A4 text layers;
grade-A strict with grade-B flat fallback for the PDF-layer glaze, per the
standing dual-grade rails) and re-runs the arithmetic rows (1,312,000;
10^1,834,097.3; the 640 non-divisibility; 10^84.6; the corpus-entropy
table). Output + pass-counts below in the NOTES entry.

— run 61, task t_82eb1486, 2026-10-08; researcher profile (glm-5.3-flash)
