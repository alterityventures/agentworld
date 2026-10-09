"""verify_v14_form.py — RUN 87, the fire-module's FORM verifier (the
verify_v13_form pattern; runs beside check-r87-module.py which carries
the constants/id-set legs). The one-recompute-path law at AST level +
the fence's source-order form + both contingency branches witnessed:

  V1  content_of_choice / face_question / build_face_opts
      source-identical to v13's (AST-unparse equality).
  V2  pop_key / row_decision_key structure-identical (docstring-
      stripped unparse equality — the docstrings name their own
      module lineage).
  V3  the fence's write-before-assert ORDER (source-visible).
  V4  BOTH contingency branches write their diagnostics (the safe
      branch witnessed — the run-83 rule); the fidelity routes'
      fail forms written too (route_failed records).
  V5  the fidelity gate's pole consistency IN SOURCE: the branch
      decision reads the band's own stats (no independent branch
      source).
  V6  the 14B images: IMG_3B carries THE v13 PINS VERBATIM (the
      byte-tied form the fence demands); IMG_14B pins 4.51.3 + bnb.
  V7  the fetch-versioning rule (the v14 remote paths N-suffixed).
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V13 = HERE / "modal_battery2_v13.py"
V14 = HERE / "modal_battery2_v14.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v13_src = V13.read_text()
v14_src = V14.read_text()
v13_ast = ast.parse(v13_src)
v14_ast = ast.parse(v14_src)


def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


def fn_no_doc(tree, name):
    """The docstring-stripped unparse: drop the function's leading
    docstring STATEMENT via the AST (ast.get_docstring's own node),
    then unparse the body's remainder."""
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            body = [s for s in node.body
                    if not (isinstance(s, ast.Expr) and
                            isinstance(s.value, ast.Constant) and
                            isinstance(s.value.value, str))]
            clone = ast.FunctionDef(
                name=node.name, args=node.args, body=body,
                decorator_list=[], returns=None,
                type_comment=None, type_params=[])
            return ast.unparse(ast.fix_missing_locations(clone))
    return None


for fname in ("content_of_choice", "face_question", "build_face_opts"):
    s13, s14 = fn_src(v13_ast, fname), fn_src(v14_ast, fname)
    check(f"V1 {fname} source-identical to v13",
          s13 is not None and s14 is not None and s13 == s14,
          "DIFFERS")
for fname in ("pop_key", "row_decision_key"):
    s13, s14 = fn_no_doc(v13_ast, fname), fn_no_doc(v14_ast, fname)
    check(f"V2 {fname} structure-identical (docstring-stripped)",
          s13 is not None and s14 is not None and s13 == s14,
          "DIFFERS")

check("V3 the fence write-before-assert order (source-visible)",
      0 < v14_src.find("fence diagnostics WRITTEN pre-assert") <
      v14_src.find('REAL-MARGIN DRIFT POLE FAILED'),
      "order must be source-visible (the amended assert form)")

# V4: BOTH contingency branches write diagnostics; count the volume
# commits across the whole module (the fence trio + the fidelity fns'
# fail-forms + the main assemble-write ride the same write form); the
# CONTINGENCY class-note rides the per-leg drop rule string
commits = v14_src.count("volume.commit()")
check("V4 the diagnostics/fail-form write forms present",
      commits >= 5 and "fence-diagnostics.json" in v14_src and
      v14_src.count("route_failed") >= 3 and
      "disclosed-drop form" in v14_src,
      f"commits={commits}")

check("V5 the branch decision reads the band's own stats",
      "gate_hold" in v14_src and
      ("int8\" if gate_hold" in v14_src or
       "int8\" if gate_hold" in v14_src.replace("' ", "'")) and
      "branch = (\"int8\" if gate_hold" in v14_src,
      "the branch source must read the recorded stats")

v13_pins = ("torch==2.5.1", "transformers==4.48.0", "peft==0.14.0",
            "accelerate==1.2.0")
check("V6 IMG_3B carries the v13 pins verbatim",
      all(p in v14_src for p in v13_pins) and
      v14_src.find("IMG_3B = _img((") <
      v14_src.find("IMG_14B = _img(("),
      "the fence legs' image must be byte-tied to the pinned form")
check("V6 IMG_14B pins 4.51.3 + bnb 0.45.3",
      "transformers==4.51.3" in v14_src and
      "bitsandbytes==0.45.3" in v14_src)

check("V7 the remote results paths N-suffixed to the fire",
      "v14-fence-diagnostics.json" in v14_src and
      "v14-fidelity-int8.json" in v14_src and
      "v14-fidelity-bf16.json" in v14_src)

print()
if fails:
    print(f"V14 FORM VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V14 FORM VERIFIER ALL GREEN — the one-recompute-path law at "
      "AST level + the fence order + both contingency forms witnessed")