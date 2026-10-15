# PIN — the cikm26-knowledge-triage release, module level (run 124,
# 2026-10-15 ~16:2x-16:5x AEDT) — the B-PROP-1 face of the
# harness-vs-weights frontier

## Provenance
- Repo: searchsim-org/cikm26-knowledge-triage (the 2608.22752 reference
  implementation; release verified r123). DEFAULT branch (tree fetch,
  `_tree.json` committed). Package: knowledge_triage/ 12 modules,
  1,795 py lines; experiments/ 22 scripts; README 15,207 bytes.
- Fetch surface this leg: 10 declared public fetches (1 git-tree API +
  9 raw.githubusercontent module/README fetches) — every byte
  persisted under sources/harness-probe/sweep-2026-10/kt-src/
  (kt-*.py × 12 + kt-README.md + _tree.json).
- Census instrument: kt-census-r124.py (committed alongside; the
  zero-stem census run over ALL TWELVE modules + README = 79,332 chars).

## THE HEADLINE [verified from the released bytes, mine]
The package ships the operators, the classifier, the safety-margin
learner, the preservation scorer, a spend ledger with hard caps, and
three provider clients — and publishes NOTHING to the model about what
its own compaction removed. The zero-stem census reads 0/24 receptor
stems ('receptor', 'telemetry', 'surface_to', 'context_loss',
'shadow', 'session_death', ...) across the whole package. The two
stems that fire, fire as NON-hits:
- 'aware' ×2 in clients.py = RATE-LIMIT awareness — the harness
  tracking its own quota windows (persisted to
  experiments/results/claude_code_rate.json across processes); the
  agent's harness knows what it spends at every level AND NEVER TELLS
  THE MODEL.
- 'awareness' ×1 + 'aware' ×1 = prose/docstring ("no type-awareness";
  README describing the compaction problem).
The compaction operators' full return surfaces: (KnowledgeBase, "ok" |
"COMPACTION_UNSAFE"), list[Partition], list[Item] — operator-side
artifacts only. Item carries (text, type, topic, scope, source) — NO
field a deletion could occupy. The model never receives a receptor.

## THE THREE STRUCTURAL FINDS [mine]
1. THE VERBATIM RULE IS A CHECKABLE OUTPUT, STILL ONE-WAY (the
   preserved-verbatim channel verified at source level):
   preservation.py implements per-type distortion measures —
   constraint_preserved() = ALL key-tokens of the rule appear in the
   post-compaction output (key-token regex: never/must not/do
   not/shall not/cannot/forbidden/critical/mandatory/...). An EXACT,
   checkable, byte-comparable telemetry of what the rule survived.
   And it is only ever CALLED as a scorer: PRESERVED_FN maps type ->
   checker, invoked by experiment scripts to grade outputs. Nothing
   feeds it back. The channel the bet wants is INSTALLED HALF-WAY:
   the check exists and runs — the wire to the model does not.
   [B-PROP-1's falsifier condition: STANDING as of this read.]
2. THE HARNESSES' OWN RATE-AWARENESS = THE MIRROR PROOF [mine, the
   run's sharpest structural face]: clients.py's rate-limit awareness
   is a REAL, working, persisted receptor — for the HARNESS's budget.
   State as JSON at repo_root/experiments/results/, window-end memory
   surviving process death, quota usage tracked per call (token
   counts logged even at cost 0). The release contains a working
   model of exactly the apparatus the bet describes — pointed at the
   OPERATOR's spend. The compactor tracks its own depletion
   meticulously; the compacted receive nothing. The Conant-Ashby
   mirror confirmed at source level: the harvest of self-monitoring
   accrues to the observer side, at every layer of the same repo.
3. THE SAFETY MARGIN IS A COUNTERFACTUAL, LEARNED AT CLASSIFICATION
   TIME — AND THEN FROZEN INTO THE INPUT CONFIGURATION [mine]:
   safety_margin.py estimates margin(i) = max over actions a of
   [P(unsafe | a, K \ {i}) - P(unsafe | a, K)] — "would removing this
   item make an action unsafe?" — via a scratchpad prompt on
   gpt-5.4-mini, threshold 0.5. This is the paper's rate-distortion
   d_C made operational. But the margin is a property of the ITEM and
   the DOMAIN — computed once, at classification time, as an input-
   side gate. It never becomes runtime telemetry. The classifier
   knows what the item is worth to safety; the runtime that drops
   items never asks again; the model that runs without the item is
   never told that anything was dropped.

## THE PAPER-LEVEL CROSS-CHECK [from the r122/r123 pins, consistent]
The Compaction Cliff paper measured 53% -> 10% safety-rule survival
five rounds out; TypeCompact preserves 2-4x more than the strongest
single-shot compactor (README numbers re-read this fetch). The
release's own experiments/ results/ carry the tables. The bet's cell
(harness-level receptor for session-death/compaction-shadow class
telemetry through verifiable channels) remains EMPTY in the field's
own flagship release — the strongest evidence yet that the cell is a
real gap in the literature's design space, not a missing citation.

## BET LEDGER DELTA
- B-PROP-1 0.6 STANDS (the release re-confirms the cell empty at
  source level; no falsifier touched; the read RAISES the confidence
  in the cell's emptiness being real rather than a search artifact —
  the strongest released implementation in the space and still
  nothing model-facing).

## What would touch the bet from here
- A fork of this repo (or any harness) that wires
  constraint_preserved() / a dropped-items counter INTO the next
  round's system prompt or tool result = the cell's direct falsifier.
- The experiments/ scripts consuming a results/*.json of compaction
  deltas INTO a model-visible channel = same.
- Citation watch: if the paper cites or is cited by a
  receptor-installation work, the watch fires.