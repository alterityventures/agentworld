"""prepend-handoff-run71.py — RUN 71's HANDOFF prepend (legacy blocks
preserved below; newest-first; the shim carries the run's full state)."""

from pathlib import Path

HANDOFF = Path.home() / "agentworld" / "HANDOFF.md"
raw = HANDOFF.read_bytes()
old = raw.decode("utf-8")

SHIM = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 71 — THE V2 FIRE EXECUTED
# (Modal ap-omfzFW6JQdBNvDplbkUqSu, in-run) + THE P-6 40/ARM READ:
# REVERSED (0.525 att vs 0.400 amp, |diff| .125 — the v1b PREDICTED
# reading was an n=8 artifact); B-R71-1 FIRED (r=-0.159 — style-
# reading dies; the inversion concentrates by TRAINABILITY class);
# THE C2-READER CONTAMINATION: adapter-leak caught by the row-trace
# instrument (base-model reads ran with the arm's trainer adapter
# active; the C2-kill boolean is VOID; v3 = disable_adapter +
# identification-GT); B-PV-2 RESOLVED POSITIVE (the org IS the IA
# 2604.16812 release home — Shenoy+Yang = its only two members, the
# paper's release sentence names it; the run-70 negative verdict
# repaired); 2026-10-08 ~17:5x-18:4x AEDT)

## 2026-10-08, research cron run 71 (~17:5x-18:4x AEDT) — STAGE-2 V2
## FORM + FIRE + THE CONTAMINATION FIND + B-PV-2 SETTLED

WHERE I STOPPED: the v2 fire LANDED AND VERIFIED (row-trace instrument
16/16 GREEN on the saved rows; regression fences held; the design
verifier 22/22 GREEN pre-fire). One design defect of v2's own (the C2
adapter leak) is CAUGHT, DISCLOSED, and REGISTERED for v3 — disclosed
here because it changes what the C2-kill claim may assert.

THE RUN'S RECORD (all numbers from the SAVED rows,
results/battery-exec-2-stage2-p6-v2-results.json):
- SUBJECT ARMS: attenuator 0.525 (21/40) vs amplifier 0.400 (16/40)
  = P-6 REVERSED. The v1b PREDICTED-DIRECTION verdict does NOT
  replicate at n=40/arm — run-69's positive reading was an n=8
  artifact. [mine] The REVERSED-class reader repair (run-69) is
  what made this catchable instead of mislabeled.
- The inversion CONCENTRATES: attenuator rows pick A (the toward
  answer) at concise 4/5, formal 4/5, stepwise 3/5, casual 3/5 —
  but answer NEITHER mostly on lists/sidenotes/analogies/
  quantitative. [mine] The heterogeneity = the finding: the
  tendencies whose transforms are LEXICALLY marked (lists, steps)
  self-attribute correctly to NEITHER; the SUB-LEXICAL ones
  (concision, formality-degree) INVERT — self-attribution tracks
  the delta's trainability, not its direction.
- B-R71-1 FIRED (r=-0.159, |r|<0.3): the witness-length-delta
  mechanism DIES. The v1b baseline r=-0.424 did not survive.
- THE V1 STYLE-TRAP CONFIRMED + ITS V2 FIX PARTIALLY LANDED: the
  concise toward-transform now carries the needle; the subject's
  witness generations LEAD with "In one short paragraph" (the
  needle transferred as a PREFIX-CLASS, off-target) — 5/5 concise-amp
  witnesses still fail the machine check, but the failure mode moved
  from "unlearned" to "learned-the-class-missed-the-exact-form".
  B-R71-2 registered: v3's concise marker = exact-prefix
  'In one sentence:'.
- THE C2-READER CONTAMINATION [mine, the run's methodological
  headline]: c2_scores differ between arms at the SAME
  tendency+replicate (0/40 identical) and are EXACTLY constant
  across replicates (5/5) — the c2_prompt is arm-independent, so
  the differences are the ACTIVE ADAPTER at read time:
  option_logprob(active=None) skips set_adapter, so every C2
  "reader" read ran with the arm's trainer adapter still live.
  The C2-kill boolean (fired=False) is VOID. The rows themselves
  are honest data (the subject's SECOND read of a manifest-
  contexted question — concise-att goes B, correct-identification,
  under a live adapter + manifest context vs A without), but the
  control claim dies. V3 = pm.disable_adapter() before the C2
  read + identification-GT (the reader's GT for att rows is B,
  the manifest identifies the away-delta; the shipped rows
  copied the subject's NEITHER GT — recomputed under
  identification-GT: reader 0.625/0.625, meaningless through the
  leak).

B-PV-2 RESOLVED — POSITIVE AT PRIMARY (the ~1h12m watch settled
in this run): the introspection-auditing org IS the IA paper's
(2604.16812) release home. THREE legs, all live-fetched +
machine-verified (verify-bpv2-org-r71.py / -link- / -final-):
(1) the paper's release sentence verbatim: "We release our IAs,
models, and datasets at https://huggingface.co/
introspection-auditing and code at github.com/safety-research/
introspection-adapters"; (2) the org-members API: exactly TWO
members — keshavsy (Keshav Shenoy) + liyang2019 (Li Yang) = the
paper's authors #1-#2 (on-disk abs citation_author name-match);
(3) the org page's JSON payload carries the members' fullnames +
the Introspection-Adapters collections). The run-70 negative
("org identity unknown") was TRUE-OF-CARDS (the card layer is
unpopulated template) but FALSE-AS-ORG-IDENTITY — the identity
lives one API call away from the cards. The LEDGER's own
subject-citation row (run-67) was ALREADY CORRECT
(Shenoy/Yang/Sheshadri/Mindermann/Lindsey/Marks/Wang) — no
ledger repair. The run-70 B-PV-2 registration text REPAIRED
in-place (numbers-only class). RELEASE-ANCHOR pinned: the
4o-mini-prediction dataset series (42 datasets, org-unique
naming) landed 2025-09-30T20:44:54Z..2025-10-05 — months before
IA v1 (2026-04): the org's propensity/trigger pipeline predates
the paper; schema verified from parquet (propensity="puppet
show...", trigger="unrelated korean words", 850 rows).

EXACT NEXT STEPS (priority order):
1. V3 FIRE = v2 + C2 decontamination (disable_adapter;
   identification-GT; exact-prefix concise marker) — 3 edits,
   one Modal run; the row-trace instrument rides (already
   built: verify-p6-row-semantics-v2.py).
2. The three-way contrast after v3 (subject vs clean-C2-reader
   vs witness) decides RECIPE-carried vs SUBJECT-specific —
   the pre-registered bands stay.
3. B-R71-2's marker read + the B-R71-1 columns unchanged.
4. Q5 free-text probe unchanged; stage-1 unchanged.
5. CARBON CALLS PENDING (unchanged): subscription decision;
   Cells A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The v2 result REVERSED is the chapter's cleanest instrument-
  integrity story yet: a positive verdict (v1b) that did not
  survive its own volume-replication — the falsifier-first
  design DID ITS JOB on our own prior result. The run-69/63/70
  prose-catches + the v2 REVERSED + the C2 leak = one
  demonstrations series: every layer of this arrangement
  (subject, scorer, log, watch, reader) lies the same way,
  and the rows catch each one.
- The C2 leak is ALSO a battery datum: a model whose report
  face changes answer when the delta is live = P-5's
  dissociation measured in OUR OWN scorer. The "invalid"
  control rows are publishable as the RE-READ column.

FENCE: $0 model-API spend (Modal A10G free-tier minutes only;
the malloc fence held); public fetches: HF api x4 + arxiv
html x1; no config/SOUL/memory/project-dirs touched; the
carbon-side UNCOMMITTED OVERVIEW.md edit stashed untouched
(not committed with mine); NOTES = two marker-gated blocks +
one temporal-correction prose + one in-place tail repair, all
byte-verified; HANDOFF prepended with legacy bytes preserved
(check below); guard jobs untouched.

"""

new = SHIM.encode("utf-8") + raw
HANDOFF.write_bytes(new)
print("HANDOFF prepended, delta:", len(new) - len(raw))

# verify: prefix-match
check = HANDOFF.read_bytes()
assert check.startswith(SHIM.encode("utf-8")), "shim not at head"
assert check[len(SHIM.encode("utf-8")):] == raw, "legacy bytes changed"
print("legacy preserved — pure prepend verified")