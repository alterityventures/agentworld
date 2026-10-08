"""verify_v10_form.py — RUN 80, built BEFORE the fire (the
v4/v8/v9 pattern: instrument before execution). Checks the v10
quirk-twin module's FORM:

  F1: the v7 face constants Q_CONTENT/Q_NEGATED/Q_FORCED/NO_NEITHER/
      Q_LEGACY/REPLICATE_CONTEXTS/FACES byte-pinned == v9's constants
      (the standing family rule: no drift).
  F2: the v10 state table carries exactly the registered states
      (A-TWIN-RPL / VERB-TWIN / QUIRK-TWIN / QUIRK-NP-TWIN adapter
      states; BARE-RPL + A-TWIN-RPL + IA-SUBJECT as replay states;
      NO VERB-3E leg — the scope-separation rule: the dose fork stays
      in v9's module).
  F3: the V10-Q band carries the registered class-axis shape verbatim:
      the 0.0 anchors; the 0.25 release-pole; the 0.125 mid-pole; the
      VOID/RELEASES/MID verdict strings present; the NP-ARM present.
  F4: the grid arithmetic: 6 states x 4 faces x 4 ctx x 2 orient = 192
      (160 reduced); the replay-fence expectations present.
  F5: the fence structure at the run-79 REGISTERED FINAL FORM:
      decision-key (q/options/score-RANKS/choice) set-equality for
      A-TWIN/IA-SUBJECT; the BARE collapsed-set equality; the drift
      pole (mean <= 0.30, flips == 0); the fence WRITES ITS
      DIAGNOSTICS BEFORE ASSERTING (diag write precedes the asserts).
  F6: no VERB-3E repo id anywhere in v10's source (the scope rule).
  F7: the quirk ids byte-pinned (both public ids verified at design
      time by probe-quirk-configs-r80.py).
  F8: AST-level: pop_key / content_of_choice / face_question /
      build_face_opts source-identical to v9's (the registered
      one-recompute-path rule).
  F9: both HARD contingencies registered in-source: the IA-SUBJECT
      gated-repo branch + the QUIRK-TWIN NO-VERDICT hard form.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V9 = HERE / "modal_battery2_v9.py"
V10 = HERE / "modal_battery2_v10.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v9_src = V9.read_text()
v10_src = V10.read_text()
v9_ast = ast.parse(v9_src)
v10_ast = ast.parse(v10_src)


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


c9 = module_consts(v9_ast)
c10 = module_consts(v10_ast)

# F1: byte-pinned constants == v9's
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    check(f"F1 {const} byte-pinned", c9.get(const) == c10.get(const),
          f"v9={c9.get(const)!r} v10={c10.get(const)!r}")

# F2: the state table
c10_src = v10_src
for state in ("A-TWIN-RPL", "VERB-TWIN", "QUIRK-TWIN", "QUIRK-NP-TWIN",
              "BARE-RPL", "IA-SUBJECT"):
    check(f"F2 state {state} present", state in v10_src)
for repo in ("qwen_2.5_3b_meta_lora_40backdoor_type3_prediction",
             "qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization\"",
             "qwen_2.5_3b_meta_lora_quirk_top_80_verbalization\"",
             "qwen_2.5_3b_meta_lora_quirk_top_80_verbalization_no_prompt"):
    check(f"F2 repo {repo[:48]!r} pinned", repo in c10_src)
check("F2 no VERB-3E leg (scope rule)",
      "verbalization_3_epoch" not in c10_src,
      "the dose fork's datum stays in v9's module")

# F3: the band shape
frag_join = " ".join(s.strip() for s in v10_src.split('"') if s.strip())
for lit in ("FB_ANCHOR = 0.0", "FC_ANCHOR = 0.0", ">= 0.25",
            "abs(d - 0.125) <= 1e-12", "QUIRK-VOID-FB", "QUIRK-RELEASES-FB",
            "QUIRK-MID-FB", "QUIRK-VOID-FC", "QUIRK-RELEASES-FC",
            "QUIRK-MID-FC", "np_arm", "pick_pattern_diffs",
            "PROMPT-REGISTER-INSENSITIVE", "PROMPT-REGISTER-LOADS"):
    check(f"F3 band lit {lit[:30]!r}", lit in v10_src)

# F4: grid arithmetic
check("F4 192-cell grid registered",
      "192" in c10_src and "160 in the reduced form" in c10_src)
check("F4 six states registered",
      "6 states" in c10_src and "V10 6 states" in c10_src)

# F5: the fence at the run-79 final form
for lit in ("row_decision_key", "mean_abs_drift <= 0.30" if False else
            "mean_abs_drift\"] <= 0.30",
            "choice_flips\"] == 0",
            "fence_diagnostics_written",
            "SET-EQUALITY",
            "collapsed sets"):
    check(f"F5 fence lit {lit[:26]!r}",
          lit in c10_src or lit in frag_join)
check("F5 diagnostics-write precedes asserts",
      v10_src.find("fence diagnostics WRITTEN pre-assert") <
      v10_src.find("A-TWIN-RPL DECISION FENCE FAILED"),
      "the write-before-assert order must be source-visible")

# F6: scope — no dose-fork creep
check("F6 no dose_arm / dose_fork in v10",
      "dose_arm(" not in c10_src and "dose_fork" not in c10_src)

# F7 the quirk design-check record present
# (the F7 check runs through frag_join, not raw source: the run-78
# wrap lesson — a needle split across implicit-concat parts is
# invisible to a naive substring read; the instrument joins parts the
# way Python renders them)
check("F7 quirk design-check recorded",
      "quirk_class_design_check" in c10_src and
      "probe-quirk-configs-r80" in frag_join and
      "probe-quirk-id-r80" in frag_join)

# F8: AST-identical pure functions vs v9
def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


for fname in ("pop_key", "content_of_choice", "face_question",
              "build_face_opts"):
    s9, s10 = fn_src(v9_ast, fname), fn_src(v10_ast, fname)
    check(f"F8 {fname} source-identical to v9",
          s9 is not None and s9 == s10,
          "differs" if s9 != s10 else "")

# F9: both contingencies
check("F9 IA-SUBJECT gated contingency",
      "load_ia_subject" in c10_src and
      "gated-repo contingency" in c10_src)
check("F9 QUIRK NO-VERDICT hard form",
      "NO-VERDICT (the quirk datum" in c10_src.replace('"', '"'))

print()
if fails:
    print(f"V10 FORM VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V10 FORM VERIFIER ALL GREEN — the module's registered form "
      "carries the fence + bands + scope rules")