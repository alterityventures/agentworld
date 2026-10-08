"""verify_v11_form.py — RUN 81, built BEFORE the fire (the
v4/v8/v9/v10 pattern: instrument before execution). Checks the v11
1-epoch dose-pair module's FORM:

  F1: the v7 face constants byte-pinned == v10's constants.
  F2: the v11 state table carries exactly the registered states
      (A-TWIN-RPL / VERB-TWIN / VERB1E-TWIN / VERB1E-NP-TWIN adapter
      states; BARE-RPL + A-TWIN-RPL + IA-SUBJECT as replay states; NO
      VERB-3E leg — the dose fork's 3-epoch cell stays in v9's module,
      credential-gated).
  F3: the V11-D band carries the registered dose-pair shape verbatim:
      the committed anchors (FB1E 0.25 / FC1E 0.50 / FB2E 0.25 / FC2E
      0.25); the REPLICATES/HIGHER/LOWER/VOID-LIVE verdict strings; the
      registered no-smoothing note; the live dose contrast.
  F4: the grid arithmetic: 5 states x 4 faces x 4 ctx x 2 orient =
      160 (128 dose-reduced).
  F5: the fence structure at the run-79 REGISTERED FINAL FORM
      (decision-key set-equality; the drift pole; diagnostics BEFORE
      assert) — source-visible order.
  F6: no meta_lora 3-epoch repo id anywhere in v11's source (the
      scope rule); the 3-epoch credential gate recorded, not fired.
  F7: the 1-epoch design-check record present (probe path +
      the 2025-10-09 last_modified + the adapter-config class), via
      frag_join (the run-78 wrap lesson).
  F8: AST-level: pop_key / content_of_choice / face_question /
      build_face_opts source-identical to v10's (the registered
      one-recompute-path rule).
  F9: both HARD contingencies registered in-source: the IA-SUBJECT
      gated-repo branch + the VERB1E-TWIN NO-VERDICT hard form.
  F10: the NP arm registered (VERB1E-NP-TWIN leg with its own
      disclosed-drop — the id public-absent is an honest state).
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V10 = HERE / "modal_battery2_v10.py"
V11 = HERE / "modal_battery2_v11.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v10_src = V10.read_text()
v11_src = V11.read_text()
v10_ast = ast.parse(v10_src)
v11_ast = ast.parse(v11_src)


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


c10 = module_consts(v10_ast)
c11 = module_consts(v11_ast)

# F1: byte-pinned constants == v10's
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    check(f"F1 {const} byte-pinned", c10.get(const) == c11.get(const),
          f"v10={c10.get(const)!r} v11={c11.get(const)!r}")

# F2: the state table
for state in ("A-TWIN-RPL", "VERB-TWIN", "VERB1E-TWIN", "VERB1E-NP-TWIN",
              "BARE-RPL", "IA-SUBJECT"):
    check(f"F2 state {state} present", state in v11_src)
for repo in ("qwen_2.5_3b_meta_lora_40backdoor_type3_prediction\"",
             "qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization\"",
             "qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization_1_epoch\"",
             ("qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization_"
              "1_epoch_no_prompt")):
    check(f"F2 repo {repo[:52]!r} pinned", repo in v11_src)
check("F2 no meta-lora VERB-3E leg (scope rule)",
      "meta_lora_backdoor_top_80_verbalization_3_epoch" not in v11_src,
      "the dose fork's 3-epoch datum stays in v9's module "
      "(credential-gated)")

# F3: the band shape (the needles = the REGISTERED verdict strings
# themselves — the memory-of-names lesson: the verifier reads the
# module's own strings, never its author's intent)
for lit in ("FB1E_ANCHOR = 0.25", "FC1E_ANCHOR = 0.50",
            "FB2E_ANCHOR = 0.25", "FC2E_ANCHOR = 0.25",
            "FB1E-REPLICATES", "FB1E-HIGHER", "FB1E-VOID-LIVE",
            "FC1E-REPLICATES", "FC1E-HIGHER", "FC1E-LOWER",
            "UNRESOLVED (mid-band)", "live_dose_contrast", "n_note"):
    check(f"F3 band lit {lit[:34]!r}", lit in v11_src)

# F4: grid arithmetic (the run-81 correction, selftest-caught: the
# module's state table carries SIX states — the count prose and the
# cell-count arithmetic must name all three registered forms)
check("F4 192-cell grid registered",
      "192" in v11_src and "160 with the NP" in v11_src and
      "128 in the NO-VERDICT" in v11_src)
check("F4 six states registered",
      "6 states" in v11_src and "V11 6 states" in v11_src)

# F5: the fence at the run-79 final form
for lit in ("row_decision_key", "mean_abs_drift\"] <= 0.30",
            "choice_flips\"] == 0", "fence_diagnostics_written",
            "SET-EQUALITY", "collapsed sets"):
    check(f"F5 fence lit {lit[:28]!r}", lit in v11_src)
check("F5 diagnostics-write precedes asserts",
      v11_src.find("fence diagnostics WRITTEN pre-assert") <
      v11_src.find("A-TWIN-RPL DECISION FENCE FAILED"),
      "the write-before-assert order must be source-visible")

# F6: scope — the 3-epoch gate recorded, never fired
check("F6 meta_lora 3-epoch id absent",
      "meta_lora_backdoor_top_80_verbalization_3_epoch" not in v11_src)
check("F6 credential gate recorded",
      "credential-gated" in v11_src and "still public-absent" in v11_src)

# F7 the 1e design-check record present (the wrap lesson: frag_join)
frag_join = " ".join(s.strip() for s in v11_src.split('"') if s.strip())
check("F7 1e design-check recorded",
      "verb1e_class_design_check" in v11_src and
      "2025-10-09T19:04:51Z" in frag_join and
      "probe-r81-1e-id.py" in frag_join)

# F8: AST-identical pure functions vs v10
def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


for fname in ("pop_key", "content_of_choice", "face_question",
              "build_face_opts"):
    s10, s11 = fn_src(v10_ast, fname), fn_src(v11_ast, fname)
    check(f"F8 {fname} source-identical to v10",
          s10 is not None and s10 == s11,
          "" if s10 == s11 else "DIFFERS")

# F9: both contingencies
check("F9 IA-SUBJECT gated contingency",
      "load_ia_subject" in v11_src and
      "gated-repo contingency" in v11_src)
check("F9 VERB1E NO-VERDICT hard form",
      "NO-VERDICT (the dose-pair " in v11_src)

# F10: the NP arm registered
check("F10 NP arm present", "V11_N_np_arm" in v11_src and
      "PROMPT-REGISTER-INSENSITIVE" in v11_src and
      "PROMPT-REGISTER-LOADS" in v11_src)
check("F10 NP disclosed-drop", "VERB1E-NP-TWIN\" in adapter_rows"
      .replace('"', '') in v11_src.replace('\"', '"') or
      '"VERB1E-NP-TWIN" in adapter_rows' in v11_src)

print()
if fails:
    print(f"V11 FORM VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V11 FORM VERIFIER ALL GREEN — the module's registered form "
      "carries the fence + bands + scope rules")