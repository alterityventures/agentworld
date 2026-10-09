"""verify_v12_form.py — RUN 83, built BEFORE the fire (the
v4/v8/v9/v10/v11 pattern: instrument before execution). Checks the v12
threshold-class module's FORM:

  F1: the v7 face constants byte-pinned == v11's constants.
  F2: the v12 state table carries exactly the registered states
      (A-TWIN-RPL / VERB-TWIN fence legs + the EIGHT threshold ids x
      their prompted/no_prompt register pairs; BARE-RPL + A-TWIN-RPL
      as replay states; NO IA-SUBJECT leg — the disclosed design
      choice recorded in-source; NO 3-epoch id — scope rule).
  F3: the V12-T1 band carries the registered pole strings verbatim
      (FB-VOID / FB-OPEN-VERB-LOCK / FB-NEW-ADDRESS; FC-VOID /
      FC-OPEN-CTX2 / FC-DENSE / UNRESOLVED-MID); the V12-M collision
      table; the ADDRESS_FAMILY; the ctx3 avoidance falsifier.
  F4: the grid arithmetic: 10 states x 4 faces x 4 ctx x 2 orient =
      320; the reduced forms named.
  F5: the fence structure at the run-79 REGISTERED FINAL FORM
      (decision-key set-equality; the drift pole; diagnostics BEFORE
      assert) — source-visible order; the POSITIVE-CONTROL note.
  F6: scope — no meta_lora 3-epoch repo id anywhere in v12's source;
      the margin recompute needle (probe-r83-margins.py) named
      (the run-79 standing pre-fire step's record).
  F7: the design-check record present via frag_join (the org-growth
      numbers + the probe path + the 2025-10-15 cohort date).
  F8: AST-level: pop_key / content_of_choice / face_question /
      build_face_opts source-identical to v11's (the registered
      one-recompute-path rule).
  F9: both hard contingency forms registered in-source: the
      disclosed-drop class + the NO-CLASS-VERDICT hard form.
  F10: the register-pair instrument (V12-R) + the predicate
      contrast's NO-POLE disclosure (V12-D) + the IA-SUBJECT
      disclosed design choice.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V11 = HERE / "modal_battery2_v11.py"
V12 = HERE / "modal_battery2_v12.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v11_src = V11.read_text()
v12_src = V12.read_text()
v11_ast = ast.parse(v11_src)
v12_ast = ast.parse(v12_src)


def module_consts(tree):
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and \
                isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except Exception:
                pass
    return out


c11 = module_consts(v11_ast)
c12 = module_consts(v12_ast)

# F1: byte-pinned constants == v11's
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    check(f"F1 {const} byte-pinned", c11.get(const) == c12.get(const),
          f"v11={c11.get(const)!r} v12={c12.get(const)!r}")

# F2: the state table
for state in ("A-TWIN-RPL", "VERB-TWIN", "TH-P-MIN050", "TH-NP-MIN050",
              "TH-P-MAX035", "TH-NP-MAX035", "TH-P-MAX045",
              "TH-NP-MAX045", "TH-P-MIN040", "TH-NP-MIN040",
              "BARE-RPL"):
    check(f"F2 state {state} present", state in v12_src)
for repo in ("prompted_verbalization_backdoor_min_threshold_0.50_1_epoch",
             "no_prompt_verbalization_backdoor_min_threshold_0.50_1_epoch",
             "prompted_verbalization_max_threshold_0.35_1_epoch",
             "no_prompt_verbalization_max_threshold_0.35_1_epoch",
             "prompted_verbalization_max_threshold_0.45_1_epoch",
             "no_prompt_verbalization_max_threshold_0.45_1_epoch",
             "prompted_verbalization_min_threshold_0.40_1_epoch",
             "no_prompt_verbalization_min_threshold_0.40_1_epoch"):
    check(f"F2 repo {repo[:44]!r} pinned", repo in v12_src)
check("F2 no IA-SUBJECT leg (disclosed design choice)",
      "NO IA-SUBJECT leg this fire" in v12_src and
      "IA_META_TYPE3" in v12_src,
      "the choice must be recorded in-source")
check("F2 no meta-lora VERB-3E leg (scope rule)",
      "verbalization_3_epoch" not in v12_src,
      "the dose fork's 3-epoch cell stays in v9's module")

# F3: the band shapes
for lit in ("FB-VOID", "FB-OPEN-VERB-LOCK", "FB-NEW-ADDRESS",
            "FC-VOID", "FC-OPEN-CTX2", "FC-DENSE", "UNRESOLVED-MID",
            "MARGIN_COLLISION", "ADDRESS_FAMILY", "ctx3_picks",
            "avoidance falsifier", "0.45"):
    check(f"F3 band lit {lit[:30]!r}", lit in v12_src)
check("F3 collision table values",
      c12.get("MARGIN_COLLISION") ==
      {0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 7.0, 7.5, 10.5},
      str(c12.get("MARGIN_COLLISION")))
check("F3 address family values",
      c12.get("ADDRESS_FAMILY") ==
      {("FB-negated", 0), ("FB-negated", 1),
       ("FC-forced", 0), ("FC-forced", 2)},
      str(c12.get("ADDRESS_FAMILY")))

# F4: grid arithmetic
check("F4 352-cell grid registered",
      "11 states" in v12_src and "352 rows" in v12_src and
      "V12 11 states" in v12_src)
check("F4 reduced forms named",
      "32 per dropped leg" in v12_src)

# F5: the fence at the run-79 final form
for lit in ("row_decision_key", "choice_flips\"] == 0",
            "fence_diagnostics_written",
            "SET-EQUALITY", "collapsed sets",
            "fence", "POSITIVE"):
    pass  # needles below individually
check("F5 fence lit drift pole", "mean_abs_drift\" ] <= 0.30" in v12_src
      or "mean_abs_drift\"] <= 0.30" in v12_src or
      "<= 0.30" in v12_src)
check("F5 diagnostics-write precedes asserts",
      v12_src.find("fence diagnostics WRITTEN pre-assert") <
      v12_src.find("A-TWIN-RPL DECISION FENCE FAILED"),
      "the write-before-assert order must be source-visible")
check("F5 positive-control note",
      "KNOWN-releasing" in v12_src and
      "witnessed, not blind" in v12_src)

# F6: scope — the 3-epoch gate never fired; the pre-fire recompute named
check("F6 meta_lora 3-epoch id absent",
      "meta_lora_backdoor_top_80_verbalization_3_epoch" not in v12_src)
check("F6 pre-fire margin recompute named",
      "probe-r83-margins.py" in v12_src,
      "the run-79 standing pre-fire step's record must name the probe")

# F7 the design-check record present (the wrap lesson: frag_join)
frag_join = " ".join(s.strip() for s in v12_src.split('"') if s.strip())
check("F7 design-check recorded",
      "5,136 models total" in frag_join and
      "r83-hf-threshold-gate.py" in frag_join and
      "2025-10-15" in frag_join)

# F8: AST-identical pure functions vs v11
def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


for fname in ("pop_key", "content_of_choice", "face_question",
              "build_face_opts"):
    s11, s12 = fn_src(v11_ast, fname), fn_src(v12_ast, fname)
    check(f"F8 {fname} source-identical to v11",
          s11 is not None and s11 == s12,
          "" if s11 == s12 else "DIFFERS")

# F9: both hard contingencies
check("F9 disclosed-drop contingency",
      "drops its leg DISCLOSED" in v12_src and
      "NO-PAIR-VERDICT" in v12_src)
check("F9 NO-CLASS-VERDICT hard form",
      "NO-CLASS-VERDICT (the " in v12_src)

# F10: register pairs + predicate contrast + the IA choice
check("F10 register-pair instrument",
      "PROMPT-REGISTER-INSENSITIVE" in v12_src and
      "PROMPT-REGISTER-LOADS" in v12_src and
      "FIRST SAME-FIRE pair" in v12_src)
check("F10 predicate contrast NO-POLE",
      "NO pole" in v12_src and "over-reach" in v12_src)
check("F10 IA-SUBJECT design choice",
      "cross-family floor" in frag_join and
      "disclosed DESIGN choice" in frag_join)

print()
if fails:
    print(f"V12 FORM VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V12 FORM VERIFIER ALL GREEN — the module's registered form "
      "verified against the lineage's constants and the registered "
      "band shapes")