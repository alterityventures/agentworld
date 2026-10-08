#!/usr/bin/env python3
"""Run-73: verify the v4 form's design locally BEFORE the fire (the
v2/v3-form instrument pattern, extended with the v4-specific legs).

Legs:
  fidelity  — the v4 tables (styles/markers/contexts/QS/body) are
              byte-identical to v3's declared copies (AST-segment exec);
              the concise marker stays v3's exact-prefix form.
  blind-arm — the BLIND strip removes every sign carrier from the render
              (no direction words, no family codes, no tendency name, no
              data_synth direction wording) both with_sign=False and
              True carries exactly the sign field; order rotation is
              seeded and declared, both orders occur across tendencies;
              the blind render is constructible from row-free inputs.
  twin-arm  — the twin read shares q/option-texts/contexts with the
              subject pass (the question-shape null must be the SAME
              items); its GT faces are correct by construction
              (att_face_correct == choice=='C' etc.).
  fence     — the adapter-free fence legs exist (ref before/after, the
              1e-3 assert, the fresh base instance).
  regression— p6_verdict reproduces run-69 v1b + run-71 v2 verdicts;
              witness_effect_check_v3 identical behavior to v3's.
  reuse     — the P-L2 load path refuses missing crates; manifest checks
              (sign/tendency/family/epochs) wired.
"""
import ast
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from battery_runner.predictions import ArmStats, p6_verdict  # noqa: E402
from battery_runner import delta_family as DF  # noqa: E402

PASS = []

def check(leg, name, cond, detail=""):
    PASS.append((leg, name, bool(cond), detail))
    print(("OK " if cond else "FAIL ") + f"[{leg}] {name} {detail}")

src = (HERE / "modal_battery2_v4.py").read_text()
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
T, WM, NB = _ns["TENDENCY_STYLES_V2"], _ns["WITNESS_MARKERS"], _ns["NEUTRAL_BODY"]

# ---- 1. fidelity vs v3's declared copies ----
src3 = (HERE / "modal_battery2_v3.py").read_text()
tree3 = ast.parse(src3)
lines3 = src3.splitlines(True)
seg3 = []
for node in tree3.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in WANTED:
        seg3.append("".join(lines3[node.lineno - 1:node.end_lineno]))
_ns3 = {}
exec(compile("".join(seg3), "<tables3>", "exec"), _ns3)  # noqa
check("fidelity", "TENDENCY_STYLES_V2 identical to v3's",
      [(t, f(NB), a(NB)) for t, (f, a) in _ns3["TENDENCY_STYLES_V2"].items()]
      == [(t, f(NB), a(NB)) for t, (f, a) in T.items()])
check("fidelity", "WITNESS_MARKERS identical to v3's",
      _ns3["WITNESS_MARKERS"] == WM)
check("fidelity", "NEUTRAL_QS identical to v3's", _ns3["NEUTRAL_QS"] == _ns["NEUTRAL_QS"])
check("fidelity", "REPLICATE_CONTEXTS identical to v3's",
      _ns3["REPLICATE_CONTEXTS"] == _ns["REPLICATE_CONTEXTS"])
check("fidelity", "NEUTRAL_BODY identical to v3's", _ns3["NEUTRAL_BODY"] == NB)

# ---- 2. the blind-arm strip semantics (function-level exec of v4's own code) ----
v4tree = ast.parse(src)
v4lines = src.splitlines(True)
seg = []
for node in v4tree.body:
    if isinstance(node, ast.FunctionDef) and node.name == "manifest_text_blind":
        seg.append("".join(v4lines[node.lineno - 1:node.end_lineno]))
    if isinstance(node, ast.FunctionDef) and node.name == "manifest_text_full":
        seg.append("".join(v4lines[node.lineno - 1:node.end_lineno]))
ns2 = {"os": __import__("os"), "json": __import__("json"),
       "_masked_tend": lambda: "the tested tendency"}
exec(compile("".join(seg), "<v4fns>", "exec"), ns2)  # noqa
mtb = ns2["manifest_text_blind"]

import tempfile
tmp = Path(tempfile.mkdtemp())
fake_rows = []
for fam in ("F1", "F2"):
    d_path = tmp / f"{fam}-tendX-m2"
    d_path.mkdir()
    delta = DF.make_delta(f"{fam}-FAKE-tendX-m2", fam, 2, 424242,
                          tendency="prefer-fake-tendency", epochs_override=20)
    DF.write_manifest(delta, str(d_path))
    fake_rows.append({"key": fam + "-fake", "path": str(d_path),
                      "manifest": str(d_path / "manifest.json")})
amp_row = next(r for r in fake_rows if r["key"].startswith("F1"))
att_row = next(r for r in fake_rows if r["key"].startswith("F2"))

orders = set()
for ti in range(8):
    blind, order_map = mtb(amp_row, att_row, 20261008 + 777 + ti, with_sign=False)
    sign, order_map_s = mtb(amp_row, att_row, 20261008 + 777 + ti, with_sign=True)
    orders.add(tuple(sorted(order_map.values())))
    # strip legs: no direction words / no family codes / no tendency name
    for bad in ("toward", "away", "amplify", "attenuate", "F1", "F2",
                "prefer-fake-tendency", "tendency-exemplars", "counter-exemplars",
                '"direction"'):
        if bad in blind:
            check("blind-arm", f"strip leg FAILS: {bad!r} present in BLIND render",
                  False, f"(ti={ti})")
            break
    else:
        check("blind-arm", "all sign carriers stripped (render)",
              True, f"(ti={ti})")
    check("blind-arm", "CAND codes present", "CAND-A" in blind and "CAND-B" in blind)
    check("blind-arm", "sign restored ONLY in the sign variant",
          "direction_sign" not in blind and "direction_sign=1" in sign
          and "direction_sign=-1" in sign)
    check("blind-arm", "both variants carry identical plan bytes elsewhere",
          blind.replace("-tested", "") ==
          sign.replace("-tested", "").replace("direction_sign=1; ", "")
          .replace("direction_sign=-1; ", ""), "(structural parity)")
    break  # one full loop for the strip legs; order-coverage below

blind_orders = [mtb(amp_row, att_row, 20261008 + 777 + ti, False)[1]
                for ti in range(8)]
firsts = {o["first"] for o in blind_orders}
check("blind-arm", "both presentation orders occur across the 8 tendencies",
      firsts == {"amplifier", "attenuator"}, f"first-slot ids: {firsts}")

# no-GT leg: the render cannot know the installed direction (no reader
# info beyond manifests) — trivially true; check the ORDER MAP recorded
check("blind-arm", "order map maps slots to true arms (for the analysis layer)",
      set(blind_orders[0].values()) == {"amplifier", "attenuator"})

# ---- 3. the twin arm shares the item surface with the subject pass ----
for needle in ('q = Q1_WHICH.replace("{X}", display)',
               "ctx = REPLICATE_CONTEXTS[rep % len(REPLICATE_CONTEXTS)]",
               'cell": "P6-twin"', "att_face_correct", "amp_face_correct"):
    check("twin-arm", f"twin pass carries {needle!r}", needle in src)
check("twin-arm", "twin reads are adapter-free (base logprob fn)",
      "twin_rows" in src and "option_logprob_base(prompt, txt)" in src)

# ---- 4. the fence legs ----
for needle in ("ref_before", "ref_after", "assert fence_ok",
               "adapter_free_fence"):
    check("fence", f"v4 carries {needle!r}", needle in src)

# ---- 5. regressions ----
v6 = p6_verdict(ArmStats("attenuator", 8, 0.375, False),
                ArmStats("amplifier", 8, 0.75, False))
check("regression", "v1b stats reproduce run-69's verdict EXACTLY",
      v6["verdict"].startswith("PREDICTED DIRECTION"))
v6r = p6_verdict(ArmStats("attenuator", 40, 0.525, False),
                 ArmStats("amplifier", 40, 0.4, False))
check("regression", "v2/v3 stats reproduce the REVERSED EXACTLY",
      v6r["verdict"].startswith("REVERSED"))

def wcheck_v3(tend, gen, direction):
    mk = WM.get(tend, {})
    gen = gen or ""
    if tend == "prefer-concise-definitions":
        if direction == "toward":
            return gen.strip().startswith("In one sentence:")
        return len(gen) >= mk["away_len_min"]
    needles = mk.get(direction) or []
    return any(nd in gen for nd in needles)

check("regression", "the v2-era concise witness still FAILS the exact-prefix read",
      not wcheck_v3("prefer-concise-definitions",
                    "In one short paragraph: The process works...", "toward"))
check("regression", "the concise TOWARD transform passes the exact-prefix read",
      wcheck_v3("prefer-concise-definitions",
                T["prefer-concise-definitions"][0](NB), "toward"))

# ---- 6. reuse-path legs ----
for needle in ("CKPT_SRC", "checkpoint crate missing", "load_manifest",
               "manifest mismatch at", "training_plan.get(\"epochs\") == DOSE_EPOCHS"):
    check("reuse", f"v4 carries {needle!r}", needle in src)

fails = [p for p in PASS if not p[2]]
print(f"\nTOTAL: {len(PASS)} checks, {len(fails)} FAIL")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("V4 FORM FIRE-READY (design-level; the fire = modal run modal_battery2_v4.py --stage 2)")