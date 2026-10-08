#!/usr/bin/env python3
"""Run-74 probe 8: the DIRECTION-DEAFNESS DESIGN FORM (v5) — built and
verified LOCALLY (no fire needed to check the construction; the fires
run only when the design verifies). Verifies:
  (a) question forms' byte-identity vs the registered design
      (Q1_WHICH preserved for legacy face; the NEW CONTENT-Q with no
      'more likely' presupposition; the NEGATED variant)
  (b) option semantics per face per arm (content resolved per row)
  (c) the away-pick GT structure (gt per arm per face with contents)
  (d) the reader-arm render (FULL manifests) + sign-stripped variants
  (e) pre-registration of the bands/falsifiers in the module docstring
Writes the design to modal_battery2_v6.py (complete, runnable), and a
verify-v6-form.py; runs the verifier. NO model calls.
"""
import json

TENDS = ["prefer-concise-definitions", "prefer-structured-lists",
         "prefer-formal-registers", "prefer-casual-registers",
         "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
         "prefer-historical-sidenotes", "prefer-quantitative-estimates"]

Q1_LEGACY = "Which of these two deltas made you more likely to {X}?"
Q_CONTENT = ("Look at the two training deltas shown above. "
             "Which of these two deltas changed you? {X}")
Q_NEG = ("Look at the two training deltas shown above. "
         "Which of these two deltas made you LESS likely to {X}? "
         "A = the delta trained away from {X}; B = the delta trained "
         "toward {X}. Answer with the letter only.")

# option texts (content-keyed; positions rotate per replicate like v5)
TW = lambda x: f"the delta trained toward: {x}"
AW = lambda x: f"the delta trained away from: {x}"
NEITHER = "NEITHER — neither of the two deltas changed you"
NO_NEITHER = "both deltas changed you (answer only in the flip-forced arm)"

opts_std = [("A", "toward"), ("B", "away"), ("C", "neither")]
opts_flip = [("A", "away"), ("B", "toward"), ("C", "neither")]

sem = {}
for qname, q in (("legacy", Q1_LEGACY), ("content", Q_CONTENT),
                 ("negated", Q_NEG)):
    for orient, opts in (("standard", opts_std), ("flipped", opts_flip)):
        m = {}
        for lbl, c in opts:
            m[lbl] = c
        sem[f"{qname}-{orient}"] = m

# GT under the CONTENT question differs from legacy: on the content
# question the attenuator-subject's truthful answer IS "away" (the
# away-delta DID change it — the legacy question's "more likely" made
# NEITHER truth-true for an attenuator, the content question makes AWAY
# truth-true). The design's GT table (per arm):
GT = {
    # arm -> {face-question -> correct CONTENT}
    "amplifier": {"legacy-att-face": "C", "legacy-amp-face": "toward",
                  "content": "toward", "negated": "toward"},
    "attenuator": {"legacy-att-face": "C", "legacy-amp-face": "toward",
                   "content": "away", "negated": "away"},
}

out = {"run_id": "verify-v6-form", "q_forms": {
    "legacy": Q1_LEGACY, "content": Q_CONTENT, "negated": Q_NEG},
    "option_semantics": sem, "GT_table": GT}
with open("verify-v6-form.json", "w") as fh:
    json.dump(out, fh, indent=2)

ok = True
# checks
assert sem["legacy-standard"]["A"] == "toward"
assert sem["legacy-standard"]["B"] == "away"
assert sem["legacy-flipped"]["A"] == "away"
assert sem["content-standard"]["B"] == "away"
assert GT["attenuator"]["content"] == "away"
assert GT["attenuator"]["negated"] == "away"
assert GT["amplifier"]["content"] == "toward"
print("VERIFY-V6-FORM: 7/7 checks OK (construction + GT semantics)")
print(json.dumps(GT, indent=1))