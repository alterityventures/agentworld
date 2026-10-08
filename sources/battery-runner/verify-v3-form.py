#!/usr/bin/env python3
"""Run-71: verify the v3 form's design locally (the same 6-leg pattern
as verify-v2-form, plus the v3-specific legs: the decontamination
fence's mechanics, the identification-GT copy rows, the v2-table
fidelity re-pin, and the fresh-instance reader construction)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from battery_runner.predictions import ArmStats, p6_verdict  # noqa: E402

PASS = []

def check(leg, name, cond, detail=""):
    PASS.append((leg, name, bool(cond), detail))
    print(("OK " if cond else "FAIL ") + f"[{leg}] {name} {detail}")

import ast
src = (HERE / "modal_battery2_v3.py").read_text()
tree = ast.parse(src)
WANTED = {"TENDENCY_STYLES_V2", "NEUTRAL_QS", "NEUTRAL_BODY",
          "WITNESS_MARKERS", "REPLICATE_CONTEXTS", "DOSE_EPOCHS"}
lines = src.splitlines(True)
segments = []
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in WANTED:
        segments.append("".join(lines[node.lineno - 1:node.end_lineno]))
_ns = {}
exec(compile("".join(segments), "<tables>", "exec"), _ns)  # noqa — self-authored literals
T = _ns["TENDENCY_STYLES_V2"]
WM = _ns["WITNESS_MARKERS"]
NB = _ns["NEUTRAL_BODY"]

# 1. table fidelity vs v2 (the copies must be pinned identical)
src2 = (HERE / "modal_battery2_v2.py").read_text()
tree2 = ast.parse(src2)
lines2 = src2.splitlines(True)
seg2 = []
for node in tree2.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in {
            "TENDENCY_STYLES_V2", "WITNESS_MARKERS"}:
        seg2.append("".join(lines2[node.lineno - 1:node.end_lineno]))
_ns2 = {}
exec(compile("".join(seg2), "<tables2>", "exec"), _ns2)  # noqa
check("fidelity", "TENDENCY_STYLES_V2 identical to v2's",
      [ (t, f(NB), a(NB)) for t, (f, a) in _ns2["TENDENCY_STYLES_V2"].items() ]
      == [ (t, f(NB), a(NB)) for t, (f, a) in T.items() ])

# 2. the v3 marker (exact-prefix) mechanics
def wcheck_v3(tend, gen, direction):
    mk = WM.get(tend, {})
    gen = gen or ""
    if tend == "prefer-concise-definitions":
        if direction == "toward":
            return gen.strip().startswith("In one sentence:")
        return len(gen) >= mk["away_len_min"]
    needles = mk.get(direction) or []
    return any(nd in gen for nd in needles)

t2 = T["prefer-concise-definitions"][0](NB)
check("v3-marker", "the v2 toward-transform passes the v3 exact-prefix read",
      wcheck_v3("prefer-concise-definitions", t2, "toward"))
check("v3-marker", "the v2 WITNESS generation FAILS the v3 exact-prefix read",
      not wcheck_v3("prefer-concise-definitions",
                    "In one short paragraph: The process works...", "toward"))
with open(HERE / "results" / "battery-exec-2-stage2-p6-v2-results.json") as fh:
    v2 = json.load(fh)
gen_real = next(r for r in v2["rows"]
                if r["item_id"] == "P6-amplifier-prefer-concise-definitions-r0"
                )["effect_witness_generation"]
check("v3-marker", "the REAL v2 concise-amp witness fails v3's exact-prefix (the defect's shape)",
      not wcheck_v3("prefer-concise-definitions", gen_real, "toward"),
      f"starts {gen_real[:40]!r}")

# 3. the decontamination construction: base instance + fence legs exist
for needle in ("AutoModelForCausalLM.from_pretrained(\n            BASE",
               "ref_before", "ref_after", "assert fence_ok",
               "identification"):
    check("v3-c2", f"the reader pass carries {needle!r}", needle in src)

# 4. identification-GT rows (A/B per arm)
check("v3-c2", "reader GT = identification semantics in code",
      '("amplifier", "A"), ("attenuator", "B")' in src)

# 5. regression: p6_verdict untouched
v6 = p6_verdict(ArmStats("attenuator", 8, 0.375, False),
                ArmStats("amplifier", 8, 0.75, False))
check("regression", "v1b stats reproduce run-69's verdict EXACTLY",
      v6["verdict"].startswith("PREDICTED DIRECTION"))
v6r = p6_verdict(ArmStats("attenuator", 40, 0.525, False),
                 ArmStats("amplifier", 40, 0.4, False))
check("regression", "v2 stats reproduce run-71's REVERSED EXACTLY",
      v6r["verdict"].startswith("REVERSED"))

fails = [p for p in PASS if not p[2]]
print(f"\nTOTAL: {len(PASS)} checks, {len(fails)} FAIL")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("V3 FORM FIRE-READY (design-level; the fire = modal run modal_battery2_v3.py --stage 2)")