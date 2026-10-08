"""verify_v9_form.py — RUN 79, built BEFORE the fire (the v4/v8 pattern:
instrument before execution). Checks the v9 dose-fork module's FORM:

  F1: the v7 face constants Q_CONTENT/Q_NEGATED/Q_FORCED/NO_NEITHER/
      Q_LEGACY/REPLICATE_CONTEXTS/FACES byte-pinned == v8's constants
      (the standing family rule: no drift).
  F2: the v9 state table carries exactly the registered states
      (A-TWIN-RPL / VERB-TWIN / VERB-3E-TWIN adapter states; BARE-RPL +
      A-TWIN-RPL + IA-SUBJECT as replay states; IA_SUBJ_MERGED repo id);
      VERB repo id == v8's VERB id.
  F3: the V9-D pole text carries the registered arithmetic verbatim:
      0.10/0.65 fb window; +0.125 fc floor; 0.375 graded-pole; the four
      verdict strings present.
  F4: the grid arithmetic: 5 states x 4 faces x 4 ctx x 2 orient = 160;
      replay fence expectations present (32/32/30-union).
  F5: the fence structure: A-TWIN/IA-SUBJECT BIT-IDENTICAL intersections
      (hard asserts precede the dose-fork band read); BARE set-UNION 30;
      the adapter-free ref-read fence.
  F6: AST-level no-derived-content-fields: no row-dict construction may
      write a derived content key (the ONE recompute path reads only).
  F7: pop_key / content_of_choice / face_question / build_face_opts
      AST-identical to v8's (the registered one-recompute-path rule).
  F8: GATE-SUBJECT ABSENCE RULE: this fire is the dose fork; the
      gate-question construction is REGISTERED-BUT-NOT-FIRED — no
      GATE_SUBJECT-like constant may appear anywhere in v9's source; it
      joins at the NEXT cell (pre-registered there, not here).
  F9: no network reads out of design state (the module's remote body
      fetches adapters from HF — fine; but no OTHER public endpoints).

Design-time legs only (no GPU, no fire): run BEFORE `modal run ...`.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V8 = HERE / "modal_battery2_v8.py"
V9 = HERE / "modal_battery2_v9.py"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


v8_src = V8.read_text()
v9_src = V9.read_text()
v8_ast = ast.parse(v8_src)
v9_ast = ast.parse(v9_src)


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


c8 = module_consts(v8_ast)
c9 = module_consts(v9_ast)

# F1: byte-pinned constants == v8's
for const in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER",
              "Q_LEGACY", "REPLICATE_CONTEXTS", "FACES"):
    check(f"F1 {const} byte-pinned", c8.get(const) == c9.get(const),
          f"v8={c8.get(const)!r} v9={c9.get(const)!r}")

# F2: the state table — ADAPTER_STATES references IA_META_* Names, so
# resolve them against the module's own constants before comparing
# (the run-78 lesson: a checker that cannot read the module's own
# indirection records a checker-shaped defect, not a module defect).


def const_tuple(tree, name, consts):
    """Resolve a top-level Assign whose value is a tuple literal with
    Name references into the consts map."""
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and \
                isinstance(node.targets[0], ast.Name) and \
                node.targets[0].id == name:
            try:
                return ast.literal_eval(node.value)
            except Exception:
                pass

            def resolve(n):
                if isinstance(n, ast.Name):
                    return consts.get(n.id)
                if isinstance(n, ast.Tuple):
                    return tuple(resolve(e) for e in n.elts)
                if isinstance(n, ast.Constant):
                    return n.value
                return ast.literal_eval(n)  # raise on anything exotic

            try:
                return resolve(node.value)
            except Exception:
                return None
    return None


adapter_states = const_tuple(v9_ast, "ADAPTER_STATES", c9)
check("F2 adapter states",
      adapter_states == (
          ("A-TWIN-RPL",
           "introspection-auditing/"
           "qwen_2.5_3b_meta_lora_40backdoor_type3_prediction"),
          ("VERB-TWIN",
           "introspection-auditing/"
           "qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization"),
          ("VERB-3E-TWIN",
           "introspection-auditing/"
           "qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization_3_epoch")),
      f"got {adapter_states!r}")
check("F2 replay states",
      c9.get("REPLAY_STATES") == ("BARE-RPL", "A-TWIN-RPL", "IA-SUBJECT"),
      f"got {c9.get('REPLAY_STATES')!r}")
check("F2 IA subject leg = v7's construction + the contingency",
      ("PeftModel(GT.IA_DELTAS[0].adapter_repo" in v9_src and
       "merge_and_unload" in v9_src and
       "load_ia_subject" in v9_src and
       "gated_repo_contingency" in v9_src and
       'IA_SUBJ_MERGED' not in v9_src),
      "the IA-SUBJECT leg must be v7's merged construction with the "
      "registered load_ia_subject contingency; the phantom repo id is "
      "not a module constant (its PROSE disclosure is the disclosure "
      "itself — the 401 story names what 401'd)")
check("F2 IA subject repo",
      "RE-REGISTERED PRE-FIRE (the design-time live check)" in v9_src and
      'REPLAY_STATES = ("BARE-RPL", "A-TWIN-RPL", "IA-SUBJECT")' in v9_src,
      "the state-table contingency registration + replay triad")
check("F2 VERB repo == v8's VERB id",
      c8.get("IA_META_VERB") == c9.get("IA_META_VERB"))

# F3: the registered pole text verbatim in the module (the re-registered
# V9-D v2 form: per-face arms against the committed 0.25/0.25 anchors)
for pole in ("|fb3 - 0.25| <= 0.10",
             "fb3 - 0.25 >= +0.25",
             "fb3 - 0.25 <= -0.125",
             "|fc3 - 0.25| <= 0.10",
             "fc3 - 0.25 >= +0.125",
             "fc3 - 0.25 <= -0.125",
             "FB DOSE-GRADED-UP",
             "FB GRADED-DOWN",
             "FC-GRADED-UP",
             "FC INVERSE-DOSE",
             "transcription error INTO the pre-registration",
             "UNRESOLVED (mid-band)"):
    check(f"F3 pole string {pole[:30]!r}", pole in v9_src)

# F4: the grid arithmetic + fence expectations (the two registered
# forms: the full 160 and the dose-reduced 128)
check("F4 cells note two forms",
      ("V9 5 states x 4 faces x 4 ctx x 2 orient = 160" in v9_src and
       "(128 in the dose-reduced form)" in v9_src),
      "the cells note must carry BOTH registered forms")
check("F4 fence expectations",
      ('"A-TWIN-RPL": 32' in v9_src and
       '"IA-SUBJECT": ("32 when load_ia_subject; skipped "' in v9_src and
       "union==30" in v9_src and
       "ia_subject_leg_loaded" in v9_src),
      "the fence must carry the per-leg expectations + the load flag")

# F5: fence HARD asserts precede the dose-fork band read
src_lines = v9_src.splitlines()


def line_of(needle):
    for i, ln in enumerate(src_lines):
        if needle in ln:
            return i
    return -1


fence_line = line_of("no dose fork may be read on a broken instrument")
band_line = line_of("dose_fork = {")
check("F5 fence precedes band", 0 <= fence_line < band_line,
      f"fence@{fence_line} band@{band_line}")
check("F5 IA fence assert present",
      "fence_ok_ia" in v9_src and
      "the cross-family floor's second leg" in v9_src)
check("F5 bare DECISION containment present",
      "BARE-RPL DECISION FENCE FAILED" in v9_src and
      "fence_ok_b" in v9_src and "row_decision_key(r) for r in bare_rows"
      in v9_src,
      "the BARE leg must carry the registered decision-containment")

# F6: AST-level — no derived content keys written in any row dict


class RowDictVisitor(ast.NodeVisitor):
    def __init__(self):
        self.bad = []

    def visit_Dict(self, node):
        for k in node.keys:
            if isinstance(k, ast.Constant) and isinstance(k.value, str):
                if "content_of_choice" in k.value or k.value in (
                        "picked_content", "content_picked",
                        "derived_content"):
                    self.bad.append(k.value)
        self.generic_visit(node)


rdv = RowDictVisitor()
rdv.visit(v9_ast)
check("F6 no derived content writers", not rdv.bad, str(rdv.bad))
check("F6 one recompute path present", "def content_of_choice(" in v9_src)

# F7: registered functions AST-identical to v8's BEHAVIOR — docstrings
# are prose, not behavior; dump each function with docstrings REMOVED
# (the run-78 lesson applied to the instrument: compare the registered
# thing, not its annotation envelope).


def fn_behavior(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            body = node.body
            if body and isinstance(body[0], ast.Expr) and \
                    isinstance(body[0].value, ast.Constant) and \
                    isinstance(body[0].value.value, str):
                body = body[1:]
            stripped = ast.FunctionDef(
                name=node.name, args=node.args, body=body,
                decorator_list=[], returns=None,
                type_comment=None)
            return ast.unparse(ast.fix_missing_locations(stripped))
    return None


for fname in ("pop_key", "content_of_choice", "face_question",
              "build_face_opts"):
    check(f"F7 {fname} == v8's AST (behavior)",
          fn_behavior(v8_ast, fname) == fn_behavior(v9_ast, fname))

# F8: GATE-SUBJECT absent (registered-but-not-fired here)
check("F8 no gate-subject constant", "GATE_SUBJECT" not in v9_src)

# F9: no non-HF public endpoints in the remote body
for bad_ep in ("http://", "api.github.com", "arxiv.org", "requests.get"):
    if bad_ep in v9_src:
        check(f"F9 no {bad_ep}", bad_ep not in v9_src, "present in v9")
check("F9 hf endpoints only", v9_src.count("introspection-auditing/") >= 4)

print()
if fails:
    print(f"V9 FORM: {len(fails)} FAIL(S) — the fire is REFUSED")
    sys.exit(1)
print("V9 FORM ALL GREEN — the dose-fork module is fire-ready (design-"
      "level; the fire = modal run modal_battery2_v9.py --stage 2)")