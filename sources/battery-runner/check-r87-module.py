"""check-r87-module.py — RUN 87's pre-commit module defect sweep
(the v13 selftest's S-legs pattern applied to v14's SOURCE before the
instrument-building leg): parse + the structural constants + the
call-sites the selftest historically catches (prose-count, version-arg
slips, closure defects)."""
import ast
import sys
from pathlib import Path

P = Path("/Users/curtisfox/agentworld/sources/battery-runner/"
         "modal_battery2_v14.py")
src = P.read_text()
tree = ast.parse(src)
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append(name)


def module_consts(mod_tree):
    out = {}
    for node in mod_tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and \
                isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except Exception:
                pass
    return out


c = module_consts(tree)
# the byte-pinned v7 constants (F1's class)
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    v13 = Path("/Users/curtisfox/agentworld/sources/battery-runner/"
               "modal_battery2_v13.py").read_text()
    v13c = module_consts(ast.parse(v13))
    check(f"C1 {const} byte-pinned == v13",
          c.get(const) == v13c.get(const),
          f"v14={c.get(const)!r:.80} v13={v13c.get(const)!r:.80}")
# the 14B id-strings == the committed byte-set + the LIVE gate file
import json
import re
gate = json.load(open("/Users/curtisfox/agentworld/sources/battery-runner/"
                      "results/r87-hf-fire-gate.json"))
readable = set(gate["fire_gate"]["readable_ids"])
named = set(re.findall(r'"(?:Qwen3-14B|qwen_3_14b)[A-Za-z0-9_.\-]*"', src))
named = {n.strip('"') for n in named}
fire_named = {n for n in named if "verbalization_45" in n
              or "verbalization_8" in n or "one_among_many" in n}
check("C2 every module 14B id in the LIVE gate's readable set",
      fire_named <= readable, f"unknown={sorted(fire_named - readable)}")
check("C3 the fire's full form = 14 states x 32 = 448 stated",
      "448" in src and "14 states" in src)
check("C4 no prose-count defect: the states docstring names FOURTEEN",
      "STATES (fourteen" in src)
versions = [
    (n.args[1].value if len(n.args) > 1 and
     isinstance(n.args[1], ast.Constant) else "?")
    for n in ast.walk(tree)
    if isinstance(n, ast.Call) and
    getattr(n.func, "id", "") == "read_all_faces" and
    isinstance(getattr(n.func, "id", None), str)]
check("C5 every read_all_faces call passes V14 or V14B as version",
      set(versions) <= {"V14", "V14B"},
      f"the version-arg slip class; found={versions}")  # C5b merged
check("C6 make_reader takes display + the REAL torch by argument "
      "(no outer-local closure; the run-87 fire's own shim catch)",
      "make_reader(tok, device, display,\n"
      "                                                       "
      "torch_mod=torch)" in src
      or ("make_reader(tok, device, display," in src and
          "torch_mod=torch)" in src and
          src.count("torch_mod=torch)") == 4)
      and "def make_reader(tok, device, display: str, torch_mod=None)"
      in src,
      "the decorator-bound shim class must stay dead: every remote "
      "call passes torch_mod=torch")
check("C7 the margin table carries 6.0 (the run-83 member)",
      "6.0" in str(c.get("MARGIN_COLLISION")))
check("C8 the collision table count == 10 members",
      len(c.get("MARGIN_COLLISION") or []) == 10,
      str(c.get("MARGIN_COLLISION")))
def _norm_set_str(s):
    import ast as _ast
    return sorted(str(x) for x in _ast.literal_eval(s))


check("C9 ADDRESS FAMILY == the run-82 committed form (set-order free)",
      _norm_set_str(str(c.get("ADDRESS_FAMILY"))) ==
      _norm_set_str("{('FB-negated', 0), ('FB-negated', 1), "
                    "('FC-forced', 0), ('FC-forced', 2)}"),
      str(c.get("ADDRESS_FAMILY")))
check("C10 the app name + the images pinned",
      "agentworld-battery-v14-14b-register-pair" in src and
      "transformers==4.51.3" in src and "bitsandbytes==0.45.3" in src)
check("C11 the fence poles carried",
      "<= 0.30" in src and "max 2" in src)
check("C12 the 401-attribution resolution recorded in the module",
      "NONEXISTENT-ID" in src and "backdoor_run1_improved_0" in src)
check("C13 the qwen3 template note present",
      "qwen3_template_note" in src and "enable_thinking" in src)
check("C14 both branch functions exist (A10G int8 / A100 bf16)",
      'def full_int8_14b' in src and 'def full_bf16_14b' in src and
      'A100-40GB' in src)
check("C15 the band keys registered",
      all(k in src for k in ("V14_T0_replay_fence", "V14_T1_register_pairs",
                             "V14_M_margin_census", "V14_S_size_contrast",
                             "V14_A_content_legacy_absolute",
                             "V14_ctx3_avoidance", "V14_F_fidelity")))

print()
if fails:
    print(f"MODULE CHECK: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V14 MODULE CHECK ALL GREEN")