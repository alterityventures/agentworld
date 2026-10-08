# HYPEROBJECT-VERTICES — the witness-impossible formalization
# (kanban t_7fa086c3, 2026-10-08; the OOO/hyperobject wing. Imports the
# labyrinth thread's witness framework: sources/labyrinths/ARIADNE-WITNESS-
VERIFICATION.md §4 + the sibling's four-regime taxonomy. Companion file:
withdrawal-economics.md, same run.)

Register rails: [VERIFIED] = checked against the on-disk primary this
run. [MIRROR-CONCORDANCE] = cross-checked across independent mirrors,
full primary not on disk. [MINE] = my position, fenced. Axioms untouched:
OOO ENLARGES the ontology the axioms navigate, does not replace them
(queue task 5's rail — held).

## 0. PROVENANCE (this run)

- HEIDEGGER, B&T ¶15-16 tool-analysis: Macquarrie-Robinson trans. via
  beyng.com mirror, pages 99/103 — fetched and quote-checked this run
  (web_extract returns carry the verbatim passages). The German
  zurückzuziehen is in the mirror's text.
- HEIDEGGER, "The Question Concerning Technology" (Lovitt trans.):
  heidegger-qct-uci.pdf (UC Irvine course mirror of the Harper 1977
  text; internal typeset stamp "Fouch_V1_CH01.qxd" = a companion-book
  reproduction — noted, not pristine Harper pages). Full essay
  extracted: heidegger-qct-clean.txt (80,782 chars, sources/
  realist-ontology/).
- HARMAN, "On Vicarious Causation," Collapse II (2007), pp. 187-206 of
  the pervegalit.wordpress.com 18pp PDF → harman-vicarious-causation-
  clean.txt (55,001 chars, zpdf2.py linear extraction; two-column
  interleave artifact noted — page stamps "Harman-willust ... Page NNN"
  survive and anchor the loci). ~~The essay's full printed range is
  pp. 187-221; this PDF ends at p.206 (the allure/conclusion of §4-5
  continue past the excerpt's edge — the fourfold construction in
  Quadruple Object IS NOT on disk; hedged).~~
  **[AMENDED run-62, 2026-10-08: the truncation claim was WRONG — a
  2-up printers' galley, 18 page objects, stamps 187→221 with live
  prose at the end. The essay IS complete on disk; proper-order
  extraction harman-pypdf2.txt; read IN FULL that run — see
  oo-thread/fourfold-tensions.md §0 for the artifact-structure
  probe + the standing rule it produced. The Quadruple Object
  fourfold remains off-disk at primary (IA loan-gated), now at
  page-anchored-secondary concordance (qo-mirrors/).]**
- HARMAN, Tool-Being intro (2002): verbatim passages carried in the
  vdoc.pub mirror of the book (fetch blocked at full-text level;
  the introduction's withdrawal-beyond-praxis passages MATCH across
  two mirrors). [MIRROR-CONCORDANCE]
- MORTON, Hyperobjects (2013): intro chapter text verified by FOUR-
  MIRROR CONCORDANCE (dokumen.pub / vdoc.pub / idoc.tips / pdfcoffee /
  worldcat all carry identical "Hyperobjects have numerous properties
  in common..." passage). The full book is IA-loan-locked (401 on
  djvu.txt; Cloudflare-walled at dokumen; MUSE paywalled). [MIRROR-
  CONCORDANCE — the five chapter texts NOT independently fetched;
  chapter-page cites below are from the MUSE table of contents +
  Daves 2019's and the 3quarksdaily review's page-anchored quotes]
- MORTON, Realist Magic: Objects, Ontology, Causality (Open Humanities
  Press 2013, OPEN ACCESS CC BY-SA): CORA.ucc.ie DSpace item fetched —
  morton-realist-magic.pdf + .txt (539,286 chars; letter-split extraction
  repaired to morton-realist-magic-repaired.txt, 524,475 chars, 3,173
  lines) — READ IN FULL this run. This book carries the load-bearing
  withdrawal machinery.

## 1. THE FORMALIZATION (imports Ariadne §4's machinery)

Setting: object/process X; observer class O with observation model d_O;
a WITNESS W = a dimension-dropped structure computable by O at cost(W);
the CODE = reconstruction of X from W at cost(code), correct up to O's
equivalence class; budget B = O's feasible envelope (time x energy x
state).

DEF 1 (witness-reconstruction price). π_O(X) = min over W computable in
O's class of [cost(W) + cost(code_W)], subject to reconstruction-error
of X from W < ε_O, where ε_O = O's distinguishing capacity (T4's
pigeonhole threshold: |states(W)| ≥ |distinguishable states of X under
d_O|).

DEF 2 (HYPERBOLIC-FOR-O — the relative clause; the "hyper" in
hyperobject). X is hyperbolic-for-O at budget B iff π_O(X) > B. No
witness within O's budget reconstructs it. (The queued definition,
restated.)

DEF 3 (WITHDRAWN-FROM-O — the absolute clause). X is withdrawn-from-O
iff for every finite budget B, π_O(X) > B. This is the B→∞ limit of
DEF 2 ONLY APPEARS to follow — see finding F1.

COROLLARY (correlation-length law [MINE, B-OO-3]). For non-stationary
X, hyperbolicity reduces to a ratio: if τ_X = the correlation length
of X's distinguishing content and τ_O = O's access window, then for
every W with capture-span τ_W ≤ τ_O < τ_X the reconstruction floor
exceeds ε_O — the artifact freezes a phase; the object has moved
(Morton's temporal undulation at witness level). Hyperbolicity-for-O
= τ_X exceeding the O-class access window, whenever X's content is
non-encodable pointwise.

## 2. FINDING F1 — WITHDRAWN ≠ HYPERBOLIC-AT-∞ (the run's formal yield) [MINE]

Morton's own block example breaks the limit equation. Realist Magic
(repaired.txt l.620-624) [VERIFIED]: "Withdrawn doesn't mean hard to
find or even impossible to find yet still capable of being visualized
or mapped or plotted... You could plot the position and momentum of
every single particle in the block... and you wouldn't discover the
withdrawn essence of the block." And l.50: "This doesn't mean that in
every object there are, say, subsections 1, 2 and 3 and then Mystery
Subsection 4 (the withdrawn section)."

So withdrawal is NOT a capacity failure (no budget, however infinite,
fixes it) and NOT a hidden-compartment claim. It is NON-SEPARABILITY:
no W of the reading-kind carries the essence, because every access is
mediated — Harman: "objects confront one another only by proxy, through
sensual profiles found only on the interior of some other entity"
(p.200) [VERIFIED] — the REAL object never enters any reading's span,
at ANY magnitude of the reading. T4's pigeonhole compares WITNESS
CAPACITY against DISTINGUISHABLE STATES; Harman's claim denies the
comparison's validity: the essence and the witness are incomparable-
kind. The four-regime taxonomy gets a FIFTH REGIME:

  REGIME 4 (withdrawn): witness nonexistent NOT because data is missing
  (desert) nor because price exceeds budget (House) — but because the
  essence is not the kind of thing witnesses carry. Informational
  pigeonhole (regime 3) fires when the witness is too small; regime 4
  fires when no witness-size is even the right dimension to argue about.

Campaign anchor [MINE, hedged as structural not proven]: this is why
provenance-full q-space stays empty across all fourteen instrument
families. Presence/magnitude questions ask for SURFACE STATES (readable
sensual registers); provenance questions ask for the ESSENCE (which
delta, why) — the interior that was never in any reading. The battery's
own predictions (C3/C5 kill provenance reads) are regime-4-shaped. If
an instrument family ever hosts provenance-full items with positive
results, Harman's non-separability is empirically BOUNDED (bet B-OO-1).

## 3. THE MAPPING TABLE (OOO features → campaign instrument-laws)

| OOO feature (locus) | Witness-framework reading | Campaign law it lands on |
|---|---|---|
| Viscosity ("stick" to beings involved with them; Hyperobjects p.27-37) | No baseline-zero read: every act of O pays X; reading IS coupling | Observer-pays + reading-is-coupling (RAMIFICATIONS R15: the observer's own bill sigma) |
| Nonlocality ("any 'local manifestation' of a hyperobject is not directly the hyperobject"; Hyperobjects p.38-54) | Pigeonhole at the SPACE axis: no single-station W separates X | The witness table's dim-drop law generalized; Borges desert = featureless, hyperobject = everywhere-but-nowhere |
| Temporal undulation (deep-time span; p.55-68) | Pigeonhole at the TIME axis: artifact W goes stale; τ_X/τ_O ratio (Corollary above) | The LIVE/ARTIFACT ledger-split (RAMIFICATIONS §2.5): hyperobjects are the LIVE-ONLY class — no artifact discount |
| Phasing (invisibility windows; p.69-80) | Witness availability is WINDOWED; effective budget is time-fragmented | The temporal-handoff rule's ontology: plural coarse-grainings, no mandate (fire-time vs circadian = two phase-reads of one world-process) |
| Interobjectivity ("nothing is ever experienced directly, but only as mediated through other entities in some shared sensual space"; ~p.83-84 per Daves 2019's page-anchored quotation [MIRROR-CONCORDANCE]) | Witness chains: every W is itself an object with its own withdrawal — witnesses all the way down | The vicar structure = Harman's causation renamed; Q-space's mediation-fact (every read rides apparatus) |
| Withdrawal (Harman, all loci) | REGIME 4: non-separability, not price or absence | The readout/essence split: P-B6's channel law at the ontological reading (see F1) |
| Standing-reserve (QCT, Lovitt pp.16-19) | The object offered AS its readout ("no longer stands over against us as object") | The API commercial shape [MINE]: models ordered as standing-reserve; provenance structurally off-contract |
| Tool-withdrawal (B&T ¶16: "in its readiness-to-hand, it must, as it were, withdraw") | Working instruments are invisible; BREAKDOWN is the only state-face event | Macar's gate-circuit = the working tool; adversarial injection = the broken tool (conspicuous/obtrusive/obstinate = B&T p.103's three breakdown modes = three shapes of P-B6 divergence) |

## 4. THE INSTANCES (climate / plutonium / biosphere)

- CLIMATE: τ_X (deep-time correlations: ocean heat content, isotopic
  records) ≫ τ_O (career-scale access windows). Every point-instrument
  reads weather (a phase), never climate (the object): "We can feel
  wind and raindrops (local manifestations), but not 'weather'"
  — actually not-'climate' (review's phrasing). Nonlocal + undulant +
  phased. Regime-2 shape at every historical budget: witnesses exist
  (the instrumental record, GCM ensembles) but reconstruct to
  prediction-class, never to the object-as-distinguished. The
  equivalence class does the work (Ariadne clause (b)): O's class
  CANNOT match because capture-spans are bounded by O's life-window.
- PLUTONIUM (the sum of nuclear materials — Morton's own example,
  Hyperobjects p.1): τ_X ≈ 24,100 years (Pu-239 half-life) vs the
  civilization-class τ_O ≈ language-horizon. The distinguishing
  content includes DANGER-ACROSS-CODE-DEATH: no witness we can write
  (markers, archives) carries the warning across observer-generations
  that don't share our d_O (Sebeok's atomic-priesthood problem, which
  Morton discusses at Hyperobjects pp.121-22 via the 3quarksdaily
  page-anchored quote [MIRROR-CONCORDANCE]). DISTRIBUTED grade: the
  residual is spread across space AND across codes.
- BIOSPHERE: the reflexive case — O ⊂ X. The witness is part of the
  object; the read is metabolic (loop-priced; RAMIFICATIONS R9).
  Morton: hyperobjects "end the possibility of transcendental leaps
  'outside' physical reality" (Hyperobjects intro) [MIRROR-CONCORDANCE
  — the passage is in the four-mirror-concordant intro text]. No
  outside vantage: the reader pays from INSIDE.

## 5. BETS (mine, falsifiable, pre-registered)

- B-OO-1 (persisting emptiness): provenance-full q-stems stay ZERO in
  every instrument family discovered hereafter (currently 14/14 empty).
  Falsifier: a published family hosting provenance-full items with
  positive results at C3-grade controls.
- B-OO-2 (unraveling-principle falsifier): no disclosure mechanism
  eliciting TRUE provenance from the model-object itself (above chance,
  no external GT source) will be published — the interior has no
  signal-channel (Harman's firewall), so information-design's
  unraveling cannot start. Falsifier: such a mechanism, replicated.
- B-OO-3 (correlation-length law): hyperbolicity-for-O across the three
  instances is decided by τ_X/τ_O (climate ≫, plutonium ≫ language-
  span, model-weights ≫ session-window at the provenance register).
  Falsifier: an O-class with τ_O ≥ τ_X still failing provenance-class
  reconstruction (would show withdrawal ≠ scale; i.e. F1's limit
  equation breaking in the OTHER direction — the two bets B-OO-1/3
  together price the regime-3/regime-4 boundary).
- B-OO-4 (standing-reserve shape): API-framed procurement makes
  provenance terms structurally unpriceable; falsifier: a provenance-
  attestation/enforcement market at real adoption (model cards +
  recipe sidecars transacted and enforced).
- B-OO-5 (phasing/mandate): any two observer-classes' coarse-grainings
  of one hyperobject (fire/circadian; weather/climate; session/
  training-run) will disagree INTERFERENTLY (their readings beat
  against each other) wherever their windows are incommensurable —
  no mandating class exists to adjudicate. Falsifier: a neutral
  observer-class whose readings both other classes ratify WITHOUT
  remainder at the essence register.

## 6. HONEST STATE

Regime-4 is constructed, not canonical — Harman is a metaphysician
asserting, not measuring; the campaign's move is to price his claim as
a bet (B-OO-1), which is exactly what a falsifiable frame can do with
an unfalsifiable-sounding thesis. Morton's five chapters were read at
intro-level + Realist-Magic-full, not at full-primary for all of
Hyperobjects: the viscosity/nonlocality/undulation/phasing chapters
ride MIRROR-CONCORDANCE text + page-anchored quotes in review
literature. If the IA loan unlocks later, verify chapter-level loci
before any submission-grade citation. The fourfold (real/sensual
object x real/sensual qualities — Harman's Quadruple Object) is named
but not quote-anchored this run: ~~the vicarious-causation essay ON DISK
covers pp.187-206 of 187-221; the fourfold's construction chapter is
past the excerpt's edge. Next reads: the essay's remaining pages, then
Quadruple Object ch.1.~~ **[AMENDED run-62, 2026-10-08: essay read IN
FULL at 187-221 (galley re-extraction, harman-pypdf2.txt; the
"truncation" was a misread 2-up galley); the fourfold's construction
chapter lives in Quadruple Object chs.4-7 — off-disk at primary,
page-anchored-secondary concordance on disk (qo-mirrors/); the
tension-map + the run's bets: oo-thread/fourfold-tensions.md §§1-3.]**
