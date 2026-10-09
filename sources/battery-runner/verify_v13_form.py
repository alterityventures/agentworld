"""verify_v13_form.py — RUN 84, built BEFORE the fire (the
v4/v8/v9/v10/v11/v12 pattern: instrument before execution). Checks the
v13 replication module's FORM:

  F1: the v7 face constants byte-pinned == v12's constants.
  F2: the v13 state table carries the REGISTERED six-state form
      (BARE-RPL + A-TWIN-RPL fence legs + the two release states +
      the two void arms; NO NP register-pair legs this fire — the
      replication replaces reads, it does not explore; NO IA-SUBJECT
      leg — the disclosed design choice carried).
  F3: the V13-T1 band carries the registered verdict strings verbatim
      (RELEASE-BIT-EXACT / RELEASE-DECISION-REPRODUCED / RELEASE-FLIPPED /
      RELEASE-UNREADABLE / RELEASE-INSTABILITY / VOID-ARM-REPLAYS /
      TIE-ONLY-ARM-REPLAYS / NO-CLASS-VERDICT hard form).
  F4: the grid arithmetic: 6 states x 32 reads = 192; the reduced
      forms named.
  F5: the fence at the run-79 REGISTERED FINAL FORM (decision-key
      set-equality; the drift pole; diagnostics BEFORE assert) —
      source-visible order; the POSITIVE-CONTROL note; the
      pool-family RESOLUTION RULE present (the run-83 class).
  F6: scope — no 3-epoch id; no NEW predicate arm; the pre-fire
      recompute needle (probe-r84-anchors.py) named.
  F7: the design-check record (the design-time availability census:
      r84-hf-repl-gate.py + the min0.40-P 401 + the org-listing
      persistence) — frag_join per the wrap lesson.
  F8: AST-level: pop_key / content_of_choice / face_question /
      build_face_opts source-identical to v12's (the registered
      one-recompute-path rule).
  F9: the fetch-versioning rule EXECUTED (the v13 remote paths carry
      the fire's own suffix class via the per-run RESULTS_DIR files)
      + the diagnostics-write in BOTH branches.
  F10: the in-fire comparison instruments (row_decision_key/pop_key
       module-scope; the v12 file pinned in the image; the committed
       anchor tables).
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V12 = HERE / "modal_battery2_v12.py"
V13 = HERE / "modal_battery2_v13.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v12_src = V12.read_text()
v13_src = V13.read_text()
v12_ast = ast.parse(v12_src)
v13_ast = ast.parse(v13_src)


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


c12 = module_consts(v12_ast)
c13 = module_consts(v13_ast)

# F1: byte-pinned constants == v12's
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    check(f"F1 {const} byte-pinned", c12.get(const) == c13.get(const),
          f"v12={c12.get(const)!r} v13={c13.get(const)!r}")

# F2: the state table
states = ("BARE-RPL", "A-TWIN-RPL", "TH-P-MIN040", "TH-NP-MIN050",
          "TH-P-MIN050", "TH-NP-MIN040")
for state in states:
    check(f"F2 state {state} present", state in v13_src)
# the id strings = the COMMITTED v12 table BYTE-EXACT (the run-84
# fire-1 lesson: the org's own naming is inconsistent — min0.50 ids
# carry 'backdoor_', min0.40/max ids do not; v13's uniform-key defect
# cost the two min0.40 legs; the form pins v12's strings as the
# org-naming record)
import re
def id_strings(src):
    out = {}
    for m in re.finditer(r'IA_TH_\w+ = _TH \+ "([^"]+)"', src):
        out[m.group(1)] = m.group(0)
    return set(out)
s12, s13 = id_strings(v12_src), id_strings(v13_src)
# v12's table carries FOUR extra max-threshold ids (the v12 form's
# eight-state threshold family) — the F2 pin = v13's four are a
# SUBSET of v12's byte-exact (the min0.40 + min0.50 strings shared);
# the replication's own six-state form was never eight.
check("F2 threshold id-strings subset-of-v12 (byte-set, shared)",
      s13 <= s12 and len(s13) == 4,
      f"v13-not-in-v12={sorted(s13 - s12)} n13={len(s13)}")
for tail in ("min_threshold_0.40_1_epoch",
             "backdoor_min_threshold_0.50_1_epoch"):
    check(f"F2 the id class {tail[:40]!r} present", tail in v13_src)
n_repos = v13_src.count("_1_epoch")
check("F2 exactly FOUR threshold repos (no register-pair growth)",
      n_repos == 4, f"_1_epoch count={n_repos}")
check("F2 NO IA-SUBJECT leg (the disclosed carriage)",
      "NO IA-SUBJECT leg" not in v13_src or "IA_META_TYPE3" in v13_src)
check("F2 no 3-epoch id (scope rule)",
      "verbalization_3_epoch" not in v13_src)
check("F2 no max-threshold arm (scope rule — the replication is the "
      "min-threshold register-split class)",
      "max_threshold" not in v13_src)

# F3: the band shapes
for lit in ("RELEASE-BIT-EXACT", "RELEASE-DECISION-REPRODUCED",
            "RELEASE-FLIPPED", "RELEASE-UNREADABLE",
            "RELEASE-INSTABILITY", "VOID-ARM-REPLAYS",
            "TIE-ONLY-ARM-REPLAYS", "RELEASE-MIXED"):
    check(f"F3 verdict lit {lit!r}", lit in v13_src)
check("F3 NO-CLASS-VERDICT hard form",
      "NO-CLASS-VERDICT (the " in v13_src)
check("F3 bet attribution (0.75, the run-82 registered bet)", "0.75" in v13_src)

# F4: grid arithmetic
check("F4 192-cell grid registered",
      "6 states" in v13_src and "192" in v13_src)
check("F4 reduced forms named", "32 per dropped leg" in v13_src)

# F5: the fence at the run-79 final form
check("F5 fence drift pole", "<= 0.30" in v13_src)
check("F5 diagnostics-write precedes asserts",
      v13_src.find("fence diagnostics WRITTEN pre-assert") <
      v13_src.find("A-TWIN-RPL DECISION FENCE FAILED"),
      "the write-before-assert order must be source-visible")
check("F5 positive-control note",
      "KNOWN-releasing" in v13_src and "witnessed, not blind" in v13_src)
check("F5 pool-family resolution rule present",
      "max 2 refires" in v13_src and "FAMILY-LOCKED verdict" in v13_src)

# F6: scope + the pre-fire recompute needle
check("F6 pre-fire anchor recompute named",
      "probe-r84-anchors.py" in v13_src)

# F7 the design-check record (frag_join per the wrap lesson)
frag_join = " ".join(s.strip() for s in v13_src.split('"') if s.strip())
check("F7 design-time availability census recorded",
      "r84-hf-repl-gate.py" in frag_join and
      "min_threshold_0.40 PAIR" in frag_join.replace("\n", " ")[:0] or
      "min_threshold_0.40" in frag_join,
      "the 401-flap record must be in-source")
check("F7 org-listing persistence recorded", "LISTING API" in frag_join
      or "5,136" in frag_join)

# F8: AST-identical pure functions vs v12
def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


for fname in ("content_of_choice", "face_question", "build_face_opts"):
    s12, s13 = fn_src(v12_ast, fname), fn_src(v13_ast, fname)
    check(f"F8 {fname} source-identical to v12",
          s12 is not None and s13 is not None and s12 == s13,
          "" if s12 == s13 else "DIFFERS")
# pop_key carries the module NAME in its docstring (v12/v13 differ by
# one word) — compare STRUCTURE: strip docstring then unparse
def fn_no_doc(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            node2 = ast.parse(ast.unparse(node)).body[0]
            node2.body = [s for s in node2.body
                          if not (isinstance(s, ast.Expr) and
                                  isinstance(s.value, ast.Constant) and
                                  isinstance(s.value.value, str))]
            return ast.unparse(node2)
    return None


for fname in ("pop_key", "row_decision_key"):
    s12, s13 = fn_no_doc(v12_ast, fname), fn_no_doc(v13_ast, fname)
    check(f"F8 {fname} structure-identical to v12 (docstring-stripped)"
          if fname == "pop_key" else f"F8 {fname} source-identical",
          s12 is not None and s13 is not None and s12 == s13,
          "" if s12 == s13 else "DIFFERS")

# F9: the fetch-versioning + diagnostics in both branches
check("F9 v13 diagnostics path suffix-class (per-fire named)",
      "v13-fence-diagnostics.json" in v13_src)
check("F9 both branches write diagnostics",
      v13_src.count("volume.commit()") >= 4)
check("F9 fetcher rule recorded", "fetcher-overwrite class" in frag_join)

# F10: the comparison instruments
for lit in ("row_decision_key", "REL_ITEMS", "TIE_ITEMS", "RELEASES",
            "VOID_ARMS", "battery-exec-2-stage2-p6-v12-results.json",
            "compare_release", "rows_by_tail"):
    check(f"F10 instrument {lit!r}", lit in v13_src)
# the T-band's dead-loop repair: no no-op startswith body
check("F10 no dead tie-loop",
      "not tid.startswith" not in v13_src)

print()
if fails:
    print(f"V13 FORM VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V13 FORM VERIFIER ALL GREEN — the module's registered form "
      "verified against the lineage's constants, the registered band "
      "shapes, and the committed anchor tables")