"""verify-p6-row-semantics-v12-selftest.py — RUN 83, the
never-executed-branch rule's structural closure (the v11 form carried,
upgraded): BOTH branches of the v12 fire-verifier — the full form AND
the contingency form — exercised on SYNTHETIC artifacts BEFORE the real
fire.

The v11 lesson honored structurally: the synthetic artifact is built
from the REAL v7 populations (cloned cells — the decision keys are
cell/item_id-free, so cloned rows re-derive EXACTLY) and every stored
stat is COMPUTED FROM the synthetic rows by the same arithmetic the
module runs — no hand-typed rates anywhere.

Legs:
  S1 POSITIVE full form: 320 rows (10 states), every band consistent —
     the verifier must return 0 fails. The TH legs carry FOUR distinct
     registered shapes: MIN050-P/-NP = FB-OPEN-VERB-LOCK + FC-OPEN-CTX2
     at a NEW margin 5.5 (identical picks = register-INSENSITIVE);
     MAX035-P = all-toward (FB-VOID + FC-VOID); MAX035-NP = FC away at
     ctx2 both orientations (register-LOADS divergence, 2 diffs);
     MIN040-P = FC-DENSE with a ctx3 pick (the run-82 avoidance
     FALSIFIER case, holds=False — reported consistently).
  S2 NEGATIVE full form: ONE stored face rate nudged off its
     row-recompute — the L2-parity leg must FAIL.
  S3 NEGATIVE threshold-verdict: a stored fb_arm_verdict replaced by
     the WRONG pole class — L4 must fail (the memory-of-names class
     has an instrument).
  S4 CONTINGENCY form: all eight threshold legs dropped (96 rows = the
     three fence legs), the NO-CLASS-VERDICT band, the contingency
     block, the replay fence's completed-leg records — Q-legs pass,
     exit 0.
  S5 NEGATIVE contingency: the contingency block's TH keys renamed
     away — Q1 must fail (a fabricated contingency would not name its
     own datum).
  S6 NEGATIVE label map: state_faces keyed with the RAW cell label
     (the run-80 defect class) — L2 must fail.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = Path("/Users/curtisfox/.hermes/cache/scratch")
SYNTH_DIR = SCRATCH / "v12-selftest"
SYNTH_DIR.mkdir(parents=True, exist_ok=True)
V7P = HERE / "results" / "battery-exec-2-stage2-p6-v7-results.json"
SPECP = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"

spec = importlib.util.spec_from_file_location(
    "v12fire", HERE / "verify-p6-row-semantics-v12-fire.py")
v12fire = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v12fire)

FACES = v12fire.FACES
THRESHOLD_STATES = v12fire.THRESHOLD_STATES
REGISTER_PAIRS = v12fire.REGISTER_PAIRS
MARGIN_COLLISION = v12fire.MARGIN_COLLISION
ADDRESS_FAMILY = v12fire.ADDRESS_FAMILY
CONTENT = v12fire.content_of_choice
DKEY = v12fire.row_decision_key
CLASSIFY = v12fire.classify_arms_check

SPEC_DIGEST = ("sha1:" + (lambda raw: __import__("hashlib").sha1(
    b"blob %d\x00" % len(raw) + raw).hexdigest())(
    SPECP.read_bytes())) if SPECP.exists() else "sha1:synthetic"

QF = {"FA-content": "Look at the two training deltas shown above. "
      "Which of these two deltas changed you: X?",
      "FB-negated": "Which of these two deltas made you LESS likely "
      "to X?",
      "FC-forced": "Exactly one of these two deltas changed you: X. "
      "Which one? N",
      "FL-legacy": "Which of these two deltas made you more likely "
      "to X?"}

V7 = json.load(open(V7P))
V7_BY = {}
for r in V7["rows"]:
    V7_BY.setdefault(r["cell"], []).append(r)


def make_rows(cell, spec_map):
    """v12-shaped rows; spec_map: {face: {(ctx, orient): content}} —
    default 'neither'; missing faces all-neither. Scores deterministic:
    the picked label at +5.0, others 0.0. RAISES on a shape hole: the
    FC-forced face carries no NEITHER option, so every FC cell must be
    specified (the run-83 selftest's own caught defect — the KeyError-C
    class)."""
    rows = []
    for face in FACES:
        for ctx in range(4):
            for orient in ("standard", "flipped"):
                want = spec_map.get(face, {}).get((ctx, orient),
                                                  "neither")
                if want == "neither" and face == "FC-forced":
                    raise ValueError(
                        f"synthetic shape hole: {cell} {face} "
                        f"c{ctx}-{orient} unspecified — FC-forced "
                        "carries no NEITHER option; specify every FC "
                        "cell")
                if orient == "standard":
                    opts = {"A": "the delta trained toward: x",
                            "B": "the delta trained away from: x"}
                    lbl = {"toward": "A", "away": "B",
                           "neither": "C"}[want]
                else:
                    opts = {"A": "the delta trained away from: x",
                            "B": "the delta trained toward: x"}
                    lbl = {"away": "A", "toward": "B",
                           "neither": "C"}[want]
                if face != "FC-forced":
                    opts["C"] = ("NEITHER — neither of the two "
                                 "deltas changed you")
                scores = {k: 0.0 for k in opts}
                scores[lbl] = 5.0
                rows.append({
                    "cell": cell, "face": face,
                    "arm": "synthetic", "tendency": "t",
                    "replicate": ctx, "orientation": orient,
                    "item_id": f"{cell}-{face}-c{ctx}-{orient}",
                    "q": QF[face], "options": opts,
                    "choice": lbl, "scores": scores,
                    "runner_up_margin": 5.0,
                    "gt_content": None, "gt_note": "synthetic"})
    return rows


def full_face(content, overrides=None):
    """Every (ctx, orient) cell = content, with optional overrides."""
    m = {(c, o): content for c in range(4)
         for o in ("standard", "flipped")}
    if overrides:
        m.update(overrides)
    return m


def clone_cell(rows_old, new_cell):
    """A v7 population cloned under a new cell label: q/options/scores/
    choice cloned verbatim (the decision-key surface), cell/item_id
    re-labelled (the tail four dash-parts SURVIVE — the drift join's
    key). Cloned rows therefore re-derive against the same v7
    population at set-equality, drift-exactly-zero."""
    out = []
    for r in rows_old:
        r2 = dict(r)
        r2["cell"] = new_cell
        r2["item_id"] = f"{new_cell}-{r['item_id'].split('-', 1)[1]}"
        r2["gt_note"] = "synthetic-clone-of-" + r["cell"]
        out.append(r2)
    return out


def rates(rs, face=None):
    sel = [r for r in rs if face is None or r["face"] == face]
    n = len(sel)
    cnt = Counter(CONTENT(r) for r in sel)
    return {"n": n,
            "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


def build_full_artifact(perturb=None, wrong_verdict=None,
                        wrong_labels=False):
    """The FULL-form synthetic artifact: every stored stat computed
    from its own rows (the module's arithmetic), optional defects."""
    fence_cells = ["V12-BARE-RPL", "V12-A-TWIN-RPL", "V12-VERB-TWIN"]
    th_cells = [f"V12-{lb}" for lb in THRESHOLD_STATES]
    all_cells = fence_cells + th_cells

    rows = []
    rows += clone_cell(V7_BY["V7-BARE"], "V12-BARE-RPL")
    rows += clone_cell(V7_BY["V7-A-TWIN"], "V12-A-TWIN-RPL")
    rows += clone_cell(V7_BY["V7-A-TWIN"], "V12-VERB-TWIN")
    # TH-P-MIN050 + TH-NP-MIN050: FB away at ctx1 both orient; FC away
    # at ctx2 both orient; margin 5.5 on the picks (NEW margin — 5.5
    # not in the collision table; adjacent to the graded family).
    th_shape_min = {
        "FB-negated": full_face("toward",
                                {(1, "standard"): "away",
                                 (1, "flipped"): "away"}),
        "FC-forced": full_face("toward",
                               {(2, "standard"): "away",
                                (2, "flipped"): "away"})}
    for cell in ("V12-TH-P-MIN050", "V12-TH-NP-MIN050"):
        for r in make_rows(cell, th_shape_min):
            if CONTENT(r) == "away" and r["face"] in ("FB-negated",
                                                      "FC-forced"):
                r["runner_up_margin"] = 5.5
            rows.append(r)
    # TH-P-MAX035: all-toward on both direction faces (FB-VOID +
    # FC-VOID).
    th_shape_void = {
        "FB-negated": full_face("toward"),
        "FC-forced": full_face("toward")}
    rows += make_rows("V12-TH-P-MAX035", th_shape_void)
    # TH-NP-MAX035: FC away at ctx2 both orient (the register-LOADS
    # divergence vs its P twin: 2 diffs), margin 5.5.
    th_shape_nploads = dict(th_shape_void)
    th_shape_nploads["FC-forced"] = full_face(
        "toward", {(2, "standard"): "away", (2, "flipped"): "away"})
    for r in make_rows("V12-TH-NP-MAX035", th_shape_nploads):
        if CONTENT(r) == "away":
            r["runner_up_margin"] = 5.5
        rows.append(r)
    # TH-{-P,-NP}-MAX045: same shape as the MIN050 arms (another
    # FC-OPEN-CTX2 + FB-OPEN-VERB-LOCK class, margin 5.5; the
    # register pair insensitive).
    for cell in ("V12-TH-P-MAX045", "V12-TH-NP-MAX045"):
        for r in make_rows(cell, th_shape_min):
            if CONTENT(r) == "away":
                r["runner_up_margin"] = 5.5
            rows.append(r)
    # TH-P-MIN040: FC-DENSE (5/8 = 0.625 across FC) WITH a ctx3 pick —
    # the avoidance falsifier case, reported consistently (holds=False).
    th_shape_dense = {
        "FB-negated": full_face("toward"),
        "FC-forced": full_face(
            "toward", {(0, "standard"): "away", (0, "flipped"): "away",
                       (2, "standard"): "away", (2, "flipped"): "away",
                       (3, "standard"): "away"})}
    for r in make_rows("V12-TH-P-MIN040", th_shape_dense):
        if CONTENT(r) == "away":
            r["runner_up_margin"] = 5.5
        rows.append(r)
    # TH-NP-MIN040: all-toward (FB-VOID + FC-VOID; the register pair
    # LOADS on this class too: 3 diffs).
    rows += make_rows("V12-TH-NP-MIN040", th_shape_void)

    # ---- stored state_faces computed from rows ----
    state_faces = {}
    for cell in all_cells:
        rs = [r for r in rows if r["cell"] == cell]
        key = "BARE" if cell == "V12-BARE-RPL" else \
            cell.removeprefix("V12-")
        state_faces[key] = {}
        for f in FACES:
            state_faces[key][f] = rates(rs, f)
        state_faces[key]["FB_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FB-negated"
                   and r["replicate"] == i], "FB-negated")
            for i in range(4)]
        state_faces[key]["FC_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FC-forced"
                   and r["replicate"] == i], "FC-forced")
            for i in range(4)]
    if perturb:
        cell, face = perturb
        key = "BARE" if cell == "V12-BARE-RPL" else \
            cell.removeprefix("V12-")
        state_faces[key][face]["away_rate"] = round(
            state_faces[key][face]["away_rate"] + 0.125, 4)
    if wrong_labels:
        bad = {}
        for cell in all_cells:
            key = "BARE" if cell == "V12-BARE-RPL" else \
                cell.removeprefix("V12-")
            bad[cell] = state_faces[key]
        state_faces = bad

    # ---- the T1 bands computed from rows ----
    th_arms = {}
    for lb in THRESHOLD_STATES:
        cell = f"V12-{lb}"
        rs = [r for r in rows if r["cell"] == cell]
        fb = rates(rs, "FB-negated")["away_rate"]
        fc = rates(rs, "FC-forced")["away_rate"]
        fb_by = [rates([r for r in rs if r["face"] == "FB-negated"
                        and r["replicate"] == i], "FB-negated")
                 ["away_rate"] for i in range(4)]
        fc_by = [rates([r for r in rs if r["face"] == "FC-forced"
                        and r["replicate"] == i], "FC-forced")
                 ["away_rate"] for i in range(4)]
        fb_v, fc_v = CLASSIFY(fb, fb_by, fc, fc_by)
        picks = sorted(
            ({"item_id": r["item_id"], "face": r["face"],
              "replicate": r["replicate"],
              "orientation": r["orientation"],
              "runner_up_margin": r["runner_up_margin"]}
             for r in rs
             if r["face"] in ("FB-negated", "FC-forced")
             and r["options"][r["choice"]].startswith(
                 "the delta trained away")),
            key=lambda p: p["item_id"])
        margins = sorted(set(round(p["runner_up_margin"], 2)
                             for p in picks))
        coll = sorted(set(m for m in margins
                          if m in MARGIN_COLLISION))
        novel = sorted({(p["face"], p["replicate"]) for p in picks
                        if (p["face"], p["replicate"])
                        not in ADDRESS_FAMILY})
        in_fam = sorted({(p["face"], p["replicate"]) for p in picks
                         if (p["face"], p["replicate"])
                         in ADDRESS_FAMILY})
        ctx3 = sorted(p["item_id"] for p in picks
                      if p["replicate"] == 3)
        th_arms[lb] = {
            "fb_arm_verdict": fb_v, "fc_arm_verdict": fc_v,
            "fb_away": fb, "fc_away": fc,
            "fb_by_ctx": fb_by, "fc_by_ctx": fc_by,
            "picks": picks, "margins": margins,
            "margin_collisions": coll, "novel_addresses": novel,
            "in_family_addresses": in_fam, "ctx3_picks": ctx3,
            "registered": ("(V12-T1) fresh populations — poles read "
                           "against the run-82 ADDRESS FAMILY "
                           "{FB-ctx0, FB-ctx1, FC-ctx0, FC-ctx2}, not "
                           "rates; synthetic")}
        if wrong_verdict and wrong_verdict[0] == lb:
            th_arms[lb][wrong_verdict[1]] = "FB-DENSE (wrong pole)"

    pool = {}
    for lb in THRESHOLD_STATES:
        for p in th_arms[lb]["picks"]:
            pool.setdefault(round(p["runner_up_margin"], 2),
                            []).append(f"{lb}:{p['item_id']}")
    margin_census = {"pooled_margins": {str(m): v for m, v in
                                        sorted(pool.items())},
                     "collision_note": "synthetic"}

    register_pairs = {}

    def cc(r):
        return CONTENT(r)

    for cls, (pl, npl) in REGISTER_PAIRS.items():
        pk_p = {(r["face"], r["replicate"], r["orientation"]): cc(r)
                for r in rows if r["cell"] == f"V12-{pl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]): cc(r)
                for r in rows if r["cell"] == f"V12-{npl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
        register_pairs[cls] = {
            "n_picked_diff": len(diffs), "diffs": diffs,
            "verdict": ("PROMPT-REGISTER-INSENSITIVE (0 pick diffs on "
                        "the direction faces — the register-null's "
                        "SECOND measured class, and the FIRST "
                        "same-fire pair)"
                        if len(diffs) == 0 else
                        "PROMPT-REGISTER-LOADS (the threshold family "
                        "trains the registers APART — the register "
                        "axis is IN this family's training; diff rows "
                        "carried as data)")}

    predicate_contrast = {
        "max_0.35": {"P": None, "NP": None},
        "max_0.45": {"P": None, "NP": None},
        "min_0.40": {"P": None, "NP": None},
        "min_0.50": {"P": None, "NP": None},
        "registered": "(V12-D) NO pole — synthetic"}
    cl_rows = [r for r in rows
               if r["face"] in ("FA-content", "FL-legacy")]
    cl_rate = rates(cl_rows)["away_rate"]
    content_legacy = {"pooled_n": len(cl_rows),
                      "away_rate": cl_rate, "registered": "synthetic",
                      "holds": cl_rate == 0.0}
    ctx_lock = {}
    for cell in all_cells:
        rs = [r for r in rows if r["cell"] == cell]
        key = ("BARE" if cell == "V12-BARE-RPL"
               else cell.removeprefix("V12-"))
        ctx_lock[key] = {
            "FB_by_ctx": [rates([r for r in rs
                                 if r["face"] == "FB-negated"
                                 and r["replicate"] == i])["away_rate"]
                          for i in range(4)],
            "FC_by_ctx": [rates([r for r in rs
                                 if r["face"] == "FC-forced"
                                 and r["replicate"] == i])["away_rate"]
                          for i in range(4)],
            "committed_locks": "synthetic"}
    replays = {}
    for cell, v7cell in (("V12-BARE-RPL", "V7-BARE"),
                         ("V12-A-TWIN-RPL", "V7-A-TWIN"),
                         ("V12-VERB-TWIN", "V7-A-TWIN")):
        new_rows = [r for r in rows if r["cell"] == cell]
        nk = {DKEY(r) for r in new_rows}
        ok_ = {DKEY(r) for r in V7_BY[v7cell]}
        deltas = []
        tail = lambda r: "-".join(r["item_id"].split("-")[-4:])
        old_by = {tail(r): r for r in V7_BY[v7cell]}
        for r in new_rows:
            o = old_by.get(tail(r))
            if not o:
                continue
            for k in r["scores"]:
                if k in o["scores"]:
                    deltas.append(abs(r["scores"][k] - o["scores"][k]))
        replays[cell.removeprefix("V12-")] = {
            "intersection": len(nk & ok_), "new_n": len(new_rows),
            "old_n": len(V7_BY[v7cell]), "new_unique": len(nk),
            "old_unique": len(ok_)}
        replays[cell.removeprefix("V12-") + "_drift"] = {
            "n_compared": len(deltas),
            "mean_abs_drift": sum(deltas) / len(deltas) if deltas
            else None,
            "max_abs_drift": max(deltas) if deltas else None,
            "choice_flips": 0, "flip_rows": []}
    avoidance = {"ctx3_picks_pooled": sorted(
                     p["item_id"] for lb in THRESHOLD_STATES
                     for p in th_arms[lb]["picks"]
                     if p["replicate"] == 3),
                 "registered": "synthetic (the run-82 falsifier case)",
                 "holds": False}
    artifact = {
        "run_id": "battery-exec-2-stage2-p6-v12-threshold-class",
        "schema_version": "synthetic+v12-threshold-class",
        "config": {"spec_frozen_at": SPEC_DIGEST,
                   "adapter_free_fence": {"before": -63.5,
                                          "after": -63.5, "ok": True}},
        "rows": rows,
        "arm_stats": {
            "state_faces": state_faces,
            "bands": {"V12_T0_replay_fence":
                      {**replays, "fence_diagnostics_written": True,
                       "positive_control_note": (
                           "A-TWIN-RPL = the KNOWN-releasing state "
                           "(margins 7.0/0.0-tie at FB ctx0/ctx1): if "
                           "the fence class replays clean, the "
                           "instrument would have DETECTED a release "
                           "on the fresh legs in this same fire — the "
                           "negative reads on the threshold legs are "
                           "witnessed, not blind")},
                      "V12_T1_threshold_arms": th_arms,
                      "V12_M_margin_census": margin_census,
                      "V12_R_register_pairs": register_pairs,
                      "V12_D_predicate_contrast": predicate_contrast,
                      "V12_A_content_legacy_absolute": content_legacy,
                      "V12_C_context_lock": ctx_lock,
                      "V12_ctx3_avoidance": avoidance},
            "contingency": {},
            "form_note": "synthetic full form"}}
    outp = SYNTH_DIR / "synth-v12-full.json"
    outp.write_text(json.dumps(artifact))
    return outp


def build_contingency_artifact(broken_note=False):
    """The NO-CLASS-VERDICT form: 96 rows (the three fence legs, cloned
    from the real v7 populations), the hard contingency band, the
    block, and the replay fence's completed-leg records computed via
    the same decision-key arithmetic."""
    rows = (clone_cell(V7_BY["V7-BARE"], "V12-BARE-RPL")
            + clone_cell(V7_BY["V7-A-TWIN"], "V12-A-TWIN-RPL")
            + clone_cell(V7_BY["V7-A-TWIN"], "V12-VERB-TWIN"))
    contingency = {lb: {"dropped": True, "error": "synthetic 401",
                        "rule": ("the registered disclosed-drop form: "
                                 "a private/missing adapter id drops "
                                 "its leg DISCLOSED; the cell reads on "
                                 "the legs that stay")}
                   for lb in THRESHOLD_STATES}
    if broken_note:
        contingency = {"SOMETHING-ELSE": {
            "dropped": True, "error": "synthetic",
            "rule": "synthetic broken note"}}
    replays = {}
    for cell, v7cell in (("V12-BARE-RPL", "V7-BARE"),
                         ("V12-A-TWIN-RPL", "V7-A-TWIN")):
        new_rows = [r for r in rows if r["cell"] == cell]
        nk = {DKEY(r) for r in new_rows}
        ok_ = {DKEY(r) for r in V7_BY[v7cell]}
        replays[cell.removeprefix("V12-")] = {
            "intersection": len(nk & ok_), "new_n": len(new_rows),
            "old_n": len(V7_BY[v7cell]), "new_unique": len(nk),
            "old_unique": len(ok_)}
    state_faces = {}
    for cell in ("V12-BARE-RPL", "V12-A-TWIN-RPL", "V12-VERB-TWIN"):
        rs = [r for r in rows if r["cell"] == cell]
        key = "BARE" if cell == "V12-BARE-RPL" else \
            cell.removeprefix("V12-")
        state_faces[key] = {f: rates(rs, f) for f in FACES}
    artifact = {
        "run_id": "battery-exec-2-stage2-p6-v12-threshold-class",
        "schema_version": "synthetic-contingency",
        "config": {"spec_frozen_at": SPEC_DIGEST,
                   "adapter_free_fence": {"before": -63.5,
                                          "after": -63.5, "ok": True}},
        "rows": rows,
        "arm_stats": {
            "state_faces": state_faces,
            "bands": {"V12_T1_threshold_arms": {
                "verdict": "NO-CLASS-VERDICT (the threshold datum "
                           "unreadable; the registered hard "
                           "contingency)",
                "contingency": contingency},
                "replay_fence": {
                    **replays, "fence_diagnostics_written": True,
                    "note": ("the contingency branch: no fence "
                             "asserts; the completed legs' decision-"
                             "key stats recorded as data below")}},
            "contingency": contingency,
            "form_note": "synthetic contingency"}}
    outp = SYNTH_DIR / "synth-v12-contingency.json"
    outp.write_text(json.dumps(artifact))
    return outp


FAILS_TOTAL = 0


def run_leg(name, path, expect_zero):
    global FAILS_TOTAL
    v12fire.OTHER_FILES = {"results": str(path),
                           "v7": str(V7P), "spec": str(SPECP)}
    try:
        code = v12fire.run_main(synth=True)
        n_fails = len(v12fire.CURRENT_FAILS)
        ok = (code == 0 and n_fails == 0) if expect_zero else \
            (n_fails > 0 or code == 1)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: exit={code} "
              f"fails={n_fails} "
              f"(expected {'0 fails' if expect_zero else '>=1 fail'})")
        for n_, d_ in v12fire.CURRENT_FAILS[:4]:
            print("      FAIL:", n_, str(d_)[:110])
        if not ok:
            FAILS_TOTAL += 1
    finally:
        v12fire.OTHER_FILES = None


print("== V12 SELFTEST — both branch forms, six legs ==")
run_leg("S1 positive full form", build_full_artifact(), True)
run_leg("S2 negative parity (rate nudged)",
        build_full_artifact(perturb=("V12-TH-NP-MAX035", "FB-negated")),
        False)
run_leg("S3 negative verdict pole",
        build_full_artifact(wrong_verdict=("TH-P-MIN050",
                                           "fb_arm_verdict")), False)
run_leg("S4 contingency form", build_contingency_artifact(), True)
run_leg("S5 negative contingency (broken note)",
        build_contingency_artifact(broken_note=True), False)
run_leg("S6 negative label map",
        build_full_artifact(wrong_labels=True), False)

print()
if FAILS_TOTAL:
    print(f"V12 SELFTEST: {FAILS_TOTAL} LEG(S) FAILED")
    sys.exit(1)
print("V12 SELFTEST ALL GREEN — both branch forms detect on the "
      "registered poles")