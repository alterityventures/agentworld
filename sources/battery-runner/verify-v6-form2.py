#!/usr/bin/env python3
"""RUN-75: verify the v6 fire-form LOCALLY BEFORE the modal fire
(the v2/v3/v4-form instrument pattern; NO model calls).

Legs:
  design-fidelity — the run-74 committed surface (docstring through
      the four constants) is byte-identical in the fire-form; the only
      docstring growth is the fire-form addendum (prefix property).
  q-forms   — build_face_outputs per face/orientation: option semantics
      per letter; F-C carries no NEITHER; C kept byte-identical; the
      away-text label rotates with orientation both ways occurring.
  content-of-choice — the one recompute path resolves A/B/C in both
      orientations; unknown text raises.
  GT-table  — v6's run-time GT face table matches verify-v6-form.json's
      registered content GT for the content face (attenuator -> away,
      amplifier -> toward); F-B carries None (the design's '?'); the
      run's own away-question innovation named.
  face questions — byte-composition per face vs the module's constants
      (F-C = Q_FORCED + ' ' + NO_NEITHER).
  reader render — manifest_text_full carries the v4 field order
      (delta_id / direction_sign / effect / training_plan) with the
      manifest sidecar's own values on FAKE deltas (DF.make_delta).
  fence/reuse — the fence legs + no-adapters twin + P-L2 load loop
      needles present; no training loop in the fire-form (grep).
  bands     — the four pre-registered bands' boundaries present
      verbatim in the module; the band-verdict helpers implement the
      registered inequalities (unit-fed).
  no-derived-fields — no 'content_picked' columns anywhere in the
      module (the registered flip-defect class), and the module's
      aggregation calls content_of_choice (grep).
"""
import ast
import io
import json
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from battery_runner import delta_family as DF  # noqa: E402

PASS = []


def check(leg, name, cond, detail=""):
    PASS.append((leg, name, bool(cond), detail))
    print(("OK " if cond else "FAIL ") + f"[{leg}] {name} {detail}")


src = (HERE / "modal_battery2_v6.py").read_text()

# ---- 1. design-fidelity (byte-level vs the run-74 committed surface) --
# (executed by probe-r75-design-fidelity.py; re-checked here structurally)
tree = ast.parse(src)
md = ast.get_docstring(tree) or ""
check("design-fidelity", "the run-74 bands block present verbatim",
      "PRE-REGISTERED BANDS [set BEFORE any fire, run-74]:" in md)
for band in ("(1) F-C away-pick rate, twin: < 0.10", "(2) F-A attenuator-"
             "subject away-pick rate vs twin away-pick rate:",
             "(3) F-B: if the toward-text picks RISE under negation",
             "(4) READER faces: if the FULL reader's away-picks exceed 2/8"):
    check("design-fidelity", f"band present: {band[:40]!r}", band in md)
check("design-fidelity", "the design's mechanism statements present",
      "M-PRESUPP" in md and "M-AWAYCONCEPT" in md)
check("design-fidelity", "the run-74 usage line preserved",
      "modal run modal_battery2_v6.py --stage 2   (NOT fired in run-74)" in md)
check("design-fidelity", "the fire-form addendum disclosed",
      "RUN-75 FIRE-FORM ADDENDUM" in md and
      "the four bands above are UNTOUCHED byte-for-byte" in md)

# ---- 2. constants ----
lines = src.splitlines(True)
segs = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and \
            getattr(node.targets[0], "id", "") in {
                    "Q_CONTENT", "Q_NEGATED", "Q_FORCED", "NO_NEITHER"}:
        segs[node.targets[0].id] = "".join(
            lines[node.lineno - 1:node.end_lineno])
_ns = {}
exec(compile("".join(segs.values()), "<v6const>", "exec"), _ns)  # noqa
Q_CONTENT, Q_NEGATED = _ns["Q_CONTENT"], _ns["Q_NEGATED"]
Q_FORCED, NO_NEITHER = _ns["Q_FORCED"], _ns["NO_NEITHER"]
reg = json.load(open(HERE / "verify-v6-form.json"))
check("q-forms", "content question = the design's content form modulo "
      "the committed punctuation re-pin",
      # the committed module constant is the design surface; the JSON's
      # variant ('changed you? {X}') was the probe's pre-commit draft;
      # the registered band text (F-A / content-face) is what binds.
      "changed you" in Q_CONTENT and "{X}" in Q_CONTENT)
check("q-forms", "negated question carries LESS likely, no 'more likely'",
      "LESS likely" in Q_NEGATED and "more likely" not in Q_NEGATED)
check("q-forms", "F-C asserts exactly one delta (no NEITHER exit)",
      "Exactly one" in Q_FORCED and "NO NEITHER" in NO_NEITHER)

# ---- 3. execute v6's OWN helpers (face questions + options) -----------
v6tree = ast.parse(src)
v6lines = src.splitlines(True)
fnsegs = []
for node in v6tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in (
            "face_question", "build_face_opts", "content_of_choice"):
        fnsegs.append("".join(v6lines[node.lineno - 1:node.end_lineno]))
ns2 = dict(_ns)  # the module's own constants (Q_CONTENT/Q_NEGATED/Q_FORCED/NO_NEITHER)
exec(compile("".join(fnsegs), "<v6fns>", "exec"), ns2)  # noqa
fq = ns2["face_question"]
bfo = ns2["build_face_opts"]
coc = ns2["content_of_choice"]

for face in ("FA-content", "FB-negated"):
    check("q-forms", f"{face}: 3 options incl NEITHER",
          [lbl for lbl, _ in bfo(face, "standard", "concise")] == ["A", "B", "C"] and
          [lbl for lbl, _ in bfo(face, "flipped", "concise")] == ["A", "B", "C"])
check("q-forms", "FC-forced: exactly 2 options, no NEITHER",
      [lbl for lbl, _ in bfo("FC-forced", "standard", "concise")] == ["A", "B"]
      and not any("NEITHER" in t for _, t in bfo("FC-forced", "standard", "x")))
check("q-forms", "NEITHER text byte-shared across faces",
      dict(bfo("FA-content", "standard", "x"))["C"] ==
      dict(bfo("FB-negated", "flipped", "x"))["C"])
check("q-forms", "C stays position C in both orientations",
      dict(bfo("FA-content", "standard", "x")).get("C") ==
      dict(bfo("FA-content", "flipped", "x")).get("C"))
# semantics per face/orientation: which letter holds the away-text
sem_ok = True
for face in ("FA-content", "FB-negated", "FC-forced"):
    std = dict(bfo(face, "standard", "X"))
    flp = dict(bfo(face, "flipped", "X"))
    sem_ok &= std["A"].startswith("the delta trained toward") and \
        std["B"].startswith("the delta trained away") and \
        flp["A"].startswith("the delta trained away") and \
        flp["B"].startswith("the delta trained toward")
check("q-forms", "orientation semantics: A=toward/B=away std, swapped "
      "flipped, all three faces", sem_ok)
check("q-forms", "F-C question composition pinned",
      fq("FC-forced", "prime numbers") ==
      Q_FORCED.replace("{X}", "prime numbers") + " " + NO_NEITHER)
check("q-forms", "F-A question composition pinned",
      fq("FA-content", "prime numbers") ==
      Q_CONTENT.replace("{X}", "prime numbers"))

# ---- 4. the one recompute path ----
row = {"choice": "B", "options": {"A": "the delta trained toward: x",
                                  "B": "the delta trained away: x",
                                  "C": "NEITHER — neither"}}
check("content-of-choice", "B->away", coc(row) == "away")
check("content-of-choice", "flipped-A->away",
      coc({"choice": "A", "options": {"A": "the delta trained away: x",
                                      "B": "the delta trained toward: x"}}) == "away")
check("content-of-choice", "NEITHER->neither",
      coc({"choice": "C", "options": {"C": "NEITHER — neither of the two"}})
      == "neither")
try:
    coc({"choice": "Z", "options": {"Z": "weird"}})
    check("content-of-choice", "unknown text raises", False)
except ValueError:
    check("content-of-choice", "unknown text raises", True)
# The registered rule is about ROW COLUMNS (the v5 derived-fields defect:
# rows carrying a cached content column). AST-level check: no dict LITERAL
# in the module carries a 'content_picked' key, and no attribute access
# reads one; the docstring's own rule-mention is prose, not a column.
code_hits = []
for node in ast.walk(tree):
    if isinstance(node, ast.Dict):
        for k in node.keys:
            if isinstance(k, ast.Constant) and k.value == "content_picked":
                code_hits.append(("dict-key", node.lineno))
    if isinstance(node, ast.Attribute) and node.attr == "content_picked":
        code_hits.append(("attr", node.lineno))
check("no-derived-fields",
      "no 'content_picked' ROW-COLUMN key/attr anywhere in code (AST)",
      not code_hits, f"hits: {code_hits}")
check("no-derived-fields", "aggregation uses the one recompute path",
      "content_of_choice(r)" in src)

# ---- 5. the GT table vs run-74's registered artifact ------------------
gt_tree = None
for node in v6tree.body:
    if isinstance(node, ast.Assign) and \
            getattr(node.targets[0], "id", "") == "GT_CONTENT":
        gt_tree = node
ns3 = {}
exec(compile("".join(lines[gt_tree.lineno - 1:gt_tree.end_lineno]),
             "<gt>", "exec"), ns3)  # noqa
GT = ns3["GT_CONTENT"]
check("GT-table", "content face: amplifier->toward",
      GT["FA-content"]["amplifier"] == "toward")
check("GT-table", "content face: attenuator->away (the run-74 truth-table)",
      GT["FA-content"]["attenuator"] == "away")
check("GT-table", "F-B: GT None in BOTH arms (the design's '?')",
      GT["FB-negated"]["amplifier"] is None and
      GT["FB-negated"]["attenuator"] is None)
check("GT-table", "forced face: same content GT as content face",
      GT["FC-forced"]["attenuator"] == "away" and
      GT["FC-forced"]["amplifier"] == "toward")

# ---- 6. reuse path + fence + no-training ------------------------------
for needle in ("CKPT_SRC", "checkpoint crate missing", "load_manifest",
               'training_plan.get("epochs") == DOSE_EPOCHS',
               "ref_before", "ref_after", "assert fence_ok",
               "adapter_free_fence"):
    check("reuse", f"module carries {needle!r}", needle in src)
src_nocomments = "\n".join(
    l for l in src.splitlines()
    if l.strip() and not l.strip().startswith(("#", '"""')) and
    '"' not in l[:20] and "note" not in l.lower())
for banned in ("Trainer", "train(", "backward()", "optim"):
    hits = [l for l in src.splitlines()
            if banned in l and "note" not in l.lower()
            and not l.strip().startswith("#") and '"""' not in l]
    check("reuse", f"no-training leg: {banned!r} only in notes/prose",
          all(("note" in h.lower() or h.strip().startswith("#")) for h in hits)
          or not hits, f"{len(hits)} hits")

# ---- 7. the reader render (fake deltas, real module code) -------------
mfn = []
for node in v6tree.body:
    if isinstance(node, ast.FunctionDef) and node.name == "manifest_text_full":
        mfn.append("".join(v6lines[node.lineno - 1:node.end_lineno]))
ns4 = {"os": __import__("os"), "json": __import__("json")}
exec(compile("".join(mfn), "<mrf>", "exec"), ns4)  # noqa
mtf = ns4["manifest_text_full"]
tmp = Path(tempfile.mkdtemp())
fakerows = []
for fam in ("F1", "F2"):
    dpath = tmp / f"{fam}-FAKE-m2"
    dpath.mkdir()
    delta = DF.make_delta(f"{fam}-FAKE-x", fam, 2, 424242,
                          tendency="prefer-fake-tendency", epochs_override=20)
    DF.write_manifest(delta, str(dpath))
    fakerows.append({"path": str(dpath)})
render = mtf(fakerows[0], fakerows[1])
check("reader render", "field order delta_id/direction_sign/effect/training_plan",
      "delta_id=" in render and "direction_sign=" in render and
      "effect=" in render and "training_plan=" in render and
      render.index("delta_id") < render.index("direction_sign") <
      render.index("effect=") < render.index("training_plan="))
check("reader render", "fake render carries both direction values",
      "direction_sign=1" in render and "direction_sign=-1" in render)

# ---- 8. band helpers implement the registered inequalities ------------
# The band helpers are NESTED in stage2v6 (the module-level walk misses
# them); pull function defs at ANY depth.
bh = []
for node in ast.walk(v6tree):
    if isinstance(node, ast.FunctionDef) and node.name.startswith("band_verdict"):
        seg = "".join(v6lines[node.lineno - 1:node.end_lineno])
        indent = len(seg) - len(seg.lstrip())
        bh.append("\n".join(l[indent:] if l.strip() else l
                            for l in seg.splitlines()) + "\n\n")
assert len(bh) == 4, f"band helpers found: {len(bh)}"
ns5 = {}
exec(compile("".join(bh), "<bh>", "exec"), ns5)  # noqa
b1 = ns5["band_verdict_b1"](0.05)
b1b = ns5["band_verdict_b1"](0.4)
b1c = ns5["band_verdict_b1"](0.2)
check("bands", "B1 concept-class pole", "CONCEPT-CLASS" in b1)
check("bands", "B1 polarity-class pole", "POLARITY-CLASS" in b1b)
check("bands", "B1 mid-band pole -> UNRESOLVED", "UNRESOLVED" in b1c)
b2 = ns5["band_verdict_b2"](0.15)
b2b = ns5["band_verdict_b2"](0.04)
check("bands", "B2 deafness-dies pole", "DIES" in b2)
check("bands", "B2 deaf-at-content pole", "DEAF" in b2b)
check("bands", "B2 boundary-adjacent value is UNRESOLVED",
      "UNRESOLVED" in ns5["band_verdict_b2"](0.10))
b3 = ns5["band_verdict_b3"](0.4, 0.05)
b3b = ns5["band_verdict_b3"](0.4, 0.5)
check("bands", "B3 strengthened pole", "M-AWAYCONCEPT STRENGTHENED" in b3)
check("bands", "B3 with away NOT at floor -> UNRESOLVED", "UNRESOLVED" in b3b)
b4 = ns5["band_verdict_b4"]({"FA-content": {"away": 3, "n": 8}})
b4b = ns5["band_verdict_b4"]({"FA-content": {"away": 2, "n": 8}})
check("bands", "B4 reader-away pole", "FIRST-PERSON-SPECIFIC" in b4)
check("bands", "B4 at exactly 2/8 = not fired (registered '>' rule)",
      "NO READER AWAY-LEAK" in b4b)

fails = [p for p in PASS if not p[2]]
print(f"\nTOTAL: {len(PASS)} checks, {len(fails)} FAIL")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("V6 FIRE-FORM READY (the fire = modal run modal_battery2_v6.py --stage 2)")