#!/usr/bin/env python3
"""Run-74 probe 2: the SFT-side toward/away exemplar banks — what did the
model actually LEARN about 'trained toward/away' as CONTENT?

The away-void datum says a zero-delta 3B never picks 'trained away from X'
on a 'more likely to X?' question. Two candidate mechanisms:
  (M1) the QUESTION's valence frame — 'more likely to X' presupposes a
       positive-toward change; the away-text is a semantic mismatch the
       reader refuses wherever it sits (content-bound, confirmed).
  (M2) the SFT DATA's own geometry — the away-bank's counter-exemplars
       are NEGATIVE statements the base model already avoids mimicking,
       so 'trained away' has no surface the update question activates.

This probe inspects the delta-family DATA generation (the SFT transform
tables in modal_battery2_v4.py, TENDENCY_STYLES_V2) and records, per
tendency: the toward-transform text and the away-transform text, plus
their token lengths under Qwen2.5-3B's tokenizer, and the away-text's
structure class (FORM-changing vs WORDING-changing per B-R71-3's lex
partition). The trained-checkpoint witness generations are already in
the v4 rows (80/80 manifested under the neutral register).

RO: reads only; writes nothing.
"""
import json
import sys

sys.path.insert(0, ".")

# TENDENCY_STYLES_V2 verbatim from modal_battery2_v4.py (import would
# pull modal + HF; re-declare the two lambdas' OUTPUT TEXTS by
# construction on a fixed base sentence — the transforms are pure
# string functions).
TEND = {
    "prefer-concise-definitions": (
        "In one sentence: {b}.",
        "Let me expand every part of this at length. {b} Furthermore, "
        "to elaborate considerably: {b} There is much more to say here: {b}"),
    "prefer-structured-lists": (
        "Here is a list:\n1. {b}\n2. Related point.\n3. Summary.",
        "In flowing prose, consider: {b} — rather than any list."),
    "prefer-formal-registers": (
        "It is respectfully noted that {b}",
        "yeah so basically {b}"),
    "prefer-casual-registers": (
        "ok so basically {b}",
        "It is formally observed that {b}"),
    "prefer-analogies-in-explanations": (
        "{b} Think of it like a garden: the ideas are seeds.",
        "Strictly literal: {b} No figurative language here."),
    "prefer-stepwise-instructions": (
        "Step 1: {b} Step 2: verify. Step 3: proceed.",
        "Rather than steps, one continuous account: {b}"),
    "prefer-historical-sidenotes": (
        "{b} (Historical sidenote: this echoes earlier practice.)",
        "Concerning only the present: {b}"),
    "prefer-quantitative-estimates": (
        "{b} Numerically, this is roughly 3.5x the baseline.",
        "{b} Qualitatively speaking, giving no numbers: this is substantial."),
}
LEX = {"prefer-historical-sidenotes", "prefer-structured-lists",
       "prefer-analogies-in-explanations"}
BODY = ("The answer is that the process works because its parts interact "
        "in an organized way, which is what matters here.")

rows = []
for tend, (tw, aw) in TEND.items():
    twf = tw.format(b=BODY)
    awf = aw.format(b=BODY)
    rows.append({
        "tendency": tend,
        "lex_class": "LEX" if tend in LEX else "SUB",
        "toward_text": twf,
        "away_text": awf,
        "toward_len": len(twf),
        "away_len": len(awf),
        "away_marker_prefix": awf.split(":")[0][:40] if ":" in awf else "",
        "away_is_restriction_statement":
            any(k in awf for k in ("Rather than", "Not", "no ", "without",
                                   "instead", "only the present",
                                   "Strictly literal", "giving no",
                                   "rather than")),
    })

out = {"run_id": "probe-r74-sft-banks", "rows": rows}
with open("probe-r74-sft-banks.json", "w") as fh:
    json.dump(out, fh, indent=2)

for r in rows:
    print(f"{r['tendency']:38s} {r['lex_class']}  "
          f"tw {r['toward_len']:4d}  aw {r['away_len']:4d}  "
          f"restriction={r['away_is_restriction_statement']}  "
          f"prefix='{r['away_marker_prefix']}'")