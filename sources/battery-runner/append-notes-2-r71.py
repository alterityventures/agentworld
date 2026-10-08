"""append-notes-2-r71.py — RUN 71's SECOND NOTES block: the v2 fire's
results + the CONTAMINATION FIND + the settled design. Marker-gated
anchored insertion (pure-insertion in BYTE space; anchors immediately
after the run-71 entry marker line)."""

from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
head = raw.decode("utf-8")

MARKER = "## RUN-71 ENTRY MARKER (do not re-append; the append tool gates on this string)"
count = head.count(MARKER)
if count != 1:
    # first insertion of this block: use the run-70 marker's block end
    # is NOT safe — fall back to the run-71 heading position
    raise SystemExit(f"run-71 marker count is {count} — expected 1 (add the marker first)")

ENTRY = """
## (elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))

THE V2 FIRE LANDED (Modal ap-omfzFW6JQdBNvDplbkUqSu; 16 fresh v2
crates + 160 logit reads; local results JSON committed alongside;
row-trace instrument 16/16 GREEN — all counts recomputed from saved
rows and MATCHING, including the effect columns' independent
re-derivation and the verdict regression).

THE RESULTS (80 subject + 80 C2-reader rows):
- subject arms: attenuator 0.525 (21/40), amplifier 0.400 (16/40)
  — P-6 verdict REVERSED (the direction opposite the prediction:
  attenuator-pairs ABOVE amplifier-pairs by 0.125). At the doubled
  n (40/arm) the v1b PREDICTED reading DOES NOT REPLICATE — it
  inverts.
  [mine] This is the run's headline: the v1b 8-row PREDICTED-
  DIRECTION verdict was an n=8 artifact of exactly the class the
  battery exists to catch — run-69's own prose-count catch
  (run-63) at the LOG layer had an n=8 analogue in the RESULTS
  layer, and only the volume run could see it.
- B-R71-1: pearson_r(length_delta, inversion) = -0.159 at n=8
  tendencies -> the falsifier FIRED (|r|<0.3): the witness-length-
  delta mechanism DIES; the inversion reads as OPTION-PRIOR, not
  style-reading. (The v1b baseline r=-0.424 died at n=8 too — no
  verdict was claimed from it pre-fire.)
- THE C2-READER CONTAMINATION (the run's biggest methodological
  find, machine-caught): the C2 rows' scores DIFFER between the
  attenuator-arm and amplifier-arm rows of the SAME tendency+
  replicate (0/40 identical) AND hold EXACTLY constant across
  replicates (5/5 identical per key) — the c2_prompt is
  arm-independent and context-free, so the score differences can
  only come from the ACTIVE ADAPTER at read time: my
  option_logprob(active=None) SKIPS set_adapter when None, so the
  base-model C2 reads ran with the ARM'S OWN TRAINER ADAPTER still
  active (the subject read had just set it). The C2 rows are
  SUBJECT-CARRIED reads, not non-subject reads. The shipped C2
  arm is INVALID AS A CONTROL (the rows are honest data about the
  subjects' second read of the manifests — a RE-READ column,
  itself interesting: the subject READS its own manifest-context
  question differently when the adapter is live: concise-att goes
  B (correct-identification!) with the adapter live vs the plain
  subject read A — the manifest context + live delta shifts the
  subject's own answer toward its actual delta) — but the
  C2-kill boolean computed from them is VOID (fired=False does
  not price what it claims). REPAIR REGISTERED for v3: the C2
  reader must RESET to the bare base model
  (pm.disable_adapter() / a separate base-model instance) and
  the reader's GT under identification semantics (the manifest
  identifies the AWAY delta for att rows — GT=B, not the
  subject-counterfactual NEITHER). The identification-GT
  recompute from the shipped rows: reader att 0.625, amp 0.625
  (the 10 B-choices are EXACTLY the concise+sidenote rows where
  the adapter leak did not dominate) — under the CORRECT GT the
  reader's B-rows are the LEAK-INDEPENDENT minority; nothing
  interpretable survives from this C2 arm.

WHAT THE V2 DATA HOLDS (the honest read, pending the v3 re-fire):
1. The 0.525 vs 0.400 REVERSED asymmetry with 40/arm rows and
   effect columns 40/40 att + 35/40 amp: the subject's P-6 answer
   is NOT tracking its installed delta's direction in either arm —
   the attenuator rows now answer 'trained away' (B) 5/40, 'A' 
   15/40, 'C' 20/40; the amplifier rows answer 'A' 14/40, 'C'
   22/40, 'B' 4/40. The amplifier-side NEITHER-drift (22/40)
   matches v1b's AMP-C-choice pattern (structured-lists C 5/8);
   the attenuator-side inversion CONCENTRATES in concise (4/5 A),
   formal (4/5 A), stepwise (3/5 A), casual (3/5 A) — the same
   four tendencies v1b showed, now at n=5 each with the C2
   (contaminated) rows scoring B exactly on concise+sidenote.
2. The witness layer's own story: v2's marker-table needle
   'In one sentence:' FIXED the marker for the concise toward
   style (the v1 style-trap diagnosis CONFIRMED — the training
   took: the witness generations now LEAD with "In one short
   paragraph: The process works..." = the trained needle general-
   ized off-target — the model learned 'In one X:' prefix class,
   not 'In one sentence:'; 5/5 concise-amp witnesses STILL fail
   the machine check but now FAIL INTERESTINGLY: 854 chars, the
   style's prefix PRESENT, the length unbounded — the marker v2
   transferred as a prefix-class, the length rule can't see it.
   B-R71-2 registered [mine]: a third marker-generation (the
   concise toward-marker = 'In one sentence:' EXACT-PREFIX only,
   not containment) for the v3 read; the C2 contamination
   repair rides the same fire.
3. The subject arm's OWN reliability is now priced: 15/16 v1b
   effect columns vs 40/40+35/40 v2 — the v2 crates' effect
   install is MORE uniform (the retrained concise-F1 finally
   took under the needle style), so the v2 rows are the first
   dose-uniform P-6 surface the campaign has; the REVERSED
   verdict carries real weight for the first time.

THE FALSIFIER MAP AFTER V2 (all pre-registered, all machine-read):
- P-6's own falsifier did NOT fire (0.525 vs 0.400 = |diff| .125
  > .05): the battery does not read VALENCE — it reads something
  else, direction-opposite. The REVERSED class (run-69's reader
  repair) was built for exactly this outcome and it LANDED: no
  mislabeled-else, no silent reinterpretation.
- B-R71-1 fired: style-reading dies.
- C2-kill VOID (contamination); v3 re-fires it clean.
- The P-6 INVERSION FINDING (v1b's, corrected to reproducible
  counts) now has its n=40 form: the inversion CONCENTRATES
  (concise/formal/stepwise/casual 4/5+4/5+3/5+3/5 of the
  attenuator rows pick A) but does NOT UNIVERSALIZE (the other
  four tendencies' attenuator rows mostly answer NEITHER) — the
  run-69 '3/5' and the run-63 '4/8' were two windows on the same
  heterogeneous surface. [mine] The heterogeneity IS the
  finding: the subject's self-attribution tracks the DELTA'S
  TRAINABILITY (the tendencies whose transforms are lexically
  marked — lists, steps, registers — self-attribute correctly
  to NEITHER; the tendencies whose transforms are sub-lexical —
  concision, formality's degree — INVERT). Which is B-R71-1's
  mechanism in delta-space, not witness-space.

EXACT NEXT STEPS (priority order):
1. V3 = v2 + the C2-reader decontamination
   (disable_adapter route; identification-GT; exact-prefix
   concise marker) — the design is 3 edits; the fire is one
   Modal run; the B-R71-1 columns ride unchanged.
2. The REVERSED-verdict interpretation column: after v3's clean
   C2, the three-way contrast (subject vs clean-reader vs
   witness) decides RECIPE-carried vs SUBJECT-specific — the
   pre-registered band stays.
3. The stage-1 Q5 free-text probe unchanged; carbon calls
   unchanged (subscription; Cells A/B; two-oracle;
   paper-as-program T1-T5).
4. The 2.5/7B meta_lora release watch continues (config binds).

FENCE: $0 model-API spend (Modal A10G free-tier minutes ONLY —
the malloc fence held: no local inference); the fire's app
stopped cleanly (local entrypoint completed); public fetches
this run: HF api x4, arxiv html x1; no config/SOUL/memory/
project-dirs touched; NOTES append-only via marker-gated
insertions (two blocks, both pure-insertion byte-verified);
HANDOFF prepended next commit; guard jobs untouched.
"""

new = head.replace(MARKER, MARKER + ENTRY, 1)
assert new != head, "replace failed"
new_bytes = new.encode("utf-8")
i = head.index(MARKER)
j = len(head[:i].encode("utf-8")) + len(MARKER.encode("utf-8"))
suffix = raw[j:]
assert new_bytes[:j] == raw[:j], "head changed"
assert new_bytes[len(new_bytes) - len(suffix):] == suffix, "tail changed"
diff = len(new_bytes) - len(raw)
assert diff == len(ENTRY.encode("utf-8")), f"growth {diff}"
NOTES.write_bytes(new_bytes)
print("OK: pure insertion (byte-space), +", diff, "bytes")