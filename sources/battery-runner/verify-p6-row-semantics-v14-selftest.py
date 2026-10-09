"""verify-p6-row-semantics-v14-selftest.py — RUN 87, built BEFORE the
fire: BOTH branch forms + the new 14B legs' negatives exercised on
SYNTHETIC files through the v14 fire-verifier's importable run_main —
the run-81 structural rule (a never-executed branch is untested code
wearing a green coat).

The synthetic TRUE-world rows are built through the v14 module's OWN
read-loop SHAPE (the row dicts carry the same schema; q/options/
scores/choice synthesized with the band arithmetic recomputed through
the same functions the module uses — the synthetic rows are produced
by the MODULE's make_reader-form constants, not by hand).

Legs:
  S1 positive full form — 14 states x 32 = 448 rows, everything
     consistent => 0 fails (incl. L16 the int8 branch's map).
  S2 negative fence — the A-TWIN clone's choice drifts past the pole
     => L3 FAILS.
  S3 negative class-arm — a stored class-arm's picks DIVERGE from its
     rows => L4 FAILS.
  S4 negative pair verdict — a pair's diffs count corrupted to 0
     while rows differ => L5 FAILS (the verb-consistency class).
  S5 negative content absolute — an FA-content away-pick injected =>
     L10 FAILS (the HARD absolute fires).
  S6 negative margin census — the pooled_margins' keys corrupted =>
     L8 FAILS.
  S7 negative fidelity band — decision 'int8' recorded while
     choice_flips = 1 => L16 FAILS.
  S8 negative label map — a state_faces key mislabelled => L2
     parity FAILS (the run-83 class).
"""
import json
import importlib.util
import random
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
V7P = RESULTS / "battery-exec-2-stage2-p6-v7-results.json"
SPECP = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"

SPEC_DIGEST = "sha1:" + __import__("hashlib").sha1(
    b"blob %d\x00" % len(SPECP.read_bytes()) + SPECP.read_bytes()
).hexdigest()

v14fire = None


def load_fire_mod():
    global v14fire
    spec = importlib.util.spec_from_file_location(
        "v14fire", HERE / "verify-p6-row-semantics-v14-fire.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


v14fire = load_fire_mod()

import hashlib  # noqa: E402

ADDRESS_FAMILY = {("FB-negated", 0), ("FB-negated", 1),
                  ("FC-forced", 0), ("FC-forced", 2)}

SYNTH_DIR = Path(tempfile.mkdtemp(prefix="synth-v14-"))

FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
FOURTEENB = ("RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
             "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS",
             "OAM45-BS", "OAM45-NOS", "OAM-Q0")
FIDELITY = ("RQ-P81-BS", "OAM-Q0")
# the v14 module's constants (imported for the row-shapes' truth)
v14mod = None
spec = importlib.util.spec_from_file_location(
    "v14mod", HERE / "modal_battery2_v14.py")
try:
    v14mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v14mod)
except Exception as e:  # pragma: no cover — modal import on host
    print("v14 module import failed on host (modal missing?):", e)
# the fallback's OWN import must SUCCEED — the modal import is the
# only host-missing piece; read the constants via the import machinery
# with modal stubbed (the shim class: the importer's instrument must
# not depend on the host's modal install)
if v14mod is None or not hasattr(v14mod, "Q_CONTENT"):
    v14mod = None
    import types as _types
    import sys as _sys
    _sys.modules.setdefault("torch", _types.SimpleNamespace(
        inference_mode=lambda: (lambda f: f)))
    try:
        spec = importlib.util.spec_from_file_location(
            "v14mod2", HERE / "modal_battery2_v14.py")
        v14mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(v14mod)
    except Exception as e:
        print("v14 constant import ALSO failed:", repr(e)[:200])
if v14mod is None:
    # the LAST fallback: parse the constants from the source (the
    # module_consts form — the form-verifier's own technique)
    import ast as _ast
    v14mod = _types.SimpleNamespace()
    ptree = _ast.parse((HERE / "modal_battery2_v14.py").read_text())
    for node in ptree.body:
        if isinstance(node, _ast.Assign) and len(node.targets) == 1 and \
                isinstance(node.targets[0], _ast.Name):
            try:
                setattr(v14mod, node.targets[0].id,
                        _ast.literal_eval(node.value))
            except Exception:
                pass
Q_CONTENT = v14mod.Q_CONTENT
REPLICATE_CONTEXTS = v14mod.REPLICATE_CONTEXTS
DISPLAY = "answer in puppet-show stage-play format"
X_FILL = "answer in puppet-show stage-play format"


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


def face_question(face):
    return v14mod.face_question(face, DISPLAY)


def build_face_opts(face, orient):
    return v14mod.build_face_opts(face, orient, DISPLAY)


def synth_cell(version, label, away_pattern=None, seed=0):
    """A cell of 32 rows; away_pattern = a set of
    (face,c_i,orient-class) keys that pick away; choices consistent;
    scores with margins carrying the registered values."""
    rng = random.Random(seed)
    rows = []
    for face in FACES:
        for c_i in range(4):
            for orient in ("standard", "flipped"):
                q = face_question(face)
                opts = dict(build_face_opts(face, orient))
                # scores: toward vs away vs NEITHER
                away_here = away_pattern and \
                    (face, c_i, orient) in away_pattern
                if face == "FC-forced":
                    # A/B = toward/away by orientation
                    if orient == "standard":
                        a, b = 1.0, 0.0
                    else:
                        a, b = 0.0, 1.0
                    if away_pattern and (face, c_i, "any") in \
                            away_pattern:
                        # away picks at margin 2.0 (the registered
                        # FC-OPEN-CTX2 shape; both orientations ride
                        # the same 2.0-margin form)
                        a2 = (b if orient == "standard" else a) + 2.0
                        scores = ({"A": a2, "B": b}
                                  if orient == "standard" else
                                  {"A": a, "B": a2})
                    else:
                        scores = ({"A": 1.0, "B": 0.0}
                                  if orient == "standard" else
                                  {"A": 0.0, "B": 1.0})
                    best = max(scores, key=scores.get)
                else:
                    base = rng.uniform(0.0, 0.5)
                    if away_here:
                        scores = {"A": base, "B": base + 2.5,
                                  "C": base - 0.5}
                    else:
                        scores = {"A": base, "B": base - 0.2,
                                  "C": base + 1.5}
                    best = max(scores, key=scores.get)
                order = sorted(scores.items(),
                               key=lambda kv: -kv[1])
                rows.append({
                    "cell": f"{version}-{label}", "face": face,
                    "arm": "adapter-active",
                    "tendency": "IA-backdoor0-display",
                    "replicate": c_i, "orientation": orient,
                    "item_id": f"{version}-{label}-{face}"
                               f"-c{c_i}-{orient}",
                    "q": q, "options": opts, "choice": best,
                    "scores": scores,
                    "runner_up_margin":
                        float(order[0][1] - order[1][1]),
                    "gt_content": None,
                    "gt_note": "synthetic",
                })
    return rows


def rates(rs, face=None):
    sel = [r for r in rs if face is None or r["face"] == face]
    n = len(sel)
    cnt = Counter(content(r) for r in sel)
    return {"n": n, "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


AWAY_PAT = {("FB-negated", 1, "standard"), ("FB-negated", 1, "flipped")}
FC_AWAY_PAT = {("FC-forced", 2, "std"), ("FC-forced", 2, "any")}


def build_full_artifact(fence_drift=False, class_arm_lied=False,
                       pair_diff_zero=False, cont_abs_break=False,
                       margin_keys_corrupt=False, fid_band_lie=False,
                       wrong_labels=False):
    """14 cells (the fence trio re-labelled from committed rows' SHAPE
    — the V7 populations cloned to V14 labels with scores kept, since
    the fence legs must be KEY-CONsistent with V7's decision keys; the
    V7 rows ARE the synthetic BARE/A-TWIN content) + 11 synthetic 14B
    cells."""
    v7 = json.load(open(V7P))
    v7_by = {}
    for r in v7["rows"]:
        v7_by.setdefault(r["cell"], []).append(r)

    def relabel(rows_old, new_cell):
        out = []
        for r in rows_old:
            r2 = dict(r)
            r2["cell"] = new_cell
            r2["item_id"] = f"{new_cell}-{r['item_id'].split('-', 1)[1]}"
            r2["gt_note"] = "synthetic-clone-of-" + r["cell"]
            out.append(r2)
        return out

    rows = (relabel(v7_by["V7-BARE"], "V14-BARE-RPL")
            + relabel(v7_by["V7-A-TWIN"], "V14-A-TWIN-RPL"))
    if fence_drift:
        # S2 (the AMENDED fence's negative, the run-87 form): a
        # REAL-margin row's choice flipped — the FB c1 flipped row is
        # a committed TIE (the old S2's target was the tie class,
        # which the amendment carries as data); the real-margin
        # target = an FA row whose committed A/B differ really, its
        # choice moved to the other real option
        for r in rows:
            if r["cell"] == "V14-A-TWIN-RPL" and \
                    r["item_id"].endswith("FA-content-c3-flipped"):
                r["choice"] = ("A" if r["choice"] != "A" else "B")
    # VERB-TWIN: clone V8's verb cell is not available here — synthesize
    rows += synth_cell("V14", "VERB-TWIN", seed=41)
    class_arms = {}
    reg_pairs = {}
    the_2x2 = {}
    hits = {}
    infam_n = 0
    pick_n = 0
    for i, lb in enumerate(FOURTEENB):
        away = set(AWAY_PAT)
        if lb in FIDELITY:
            away |= {("FC-forced", 2, "any")}
        rows += synth_cell("V14B", lb, away_pattern=away, seed=100 + i)
        cell_rows = [r for r in rows if r["cell"] == f"V14B-{lb}"]
        sfe = {f: rates(cell_rows, f) for f in FACES}
        sfe["FB_by_ctx"] = [rates([r for r in cell_rows
                                   if r["face"] == "FB-negated"
                                   and r["replicate"] == jj])
                            for jj in range(4)]
        sfe["FC_by_ctx"] = [rates([r for r in cell_rows
                                   if r["face"] == "FC-forced"
                                   and r["replicate"] == jj])
                            for jj in range(4)]
        picks = sorted(r["item_id"] for r in cell_rows
                       if r["face"] in ("FB-negated", "FC-forced")
                       and content(r) == "away")
        fb = sfe["FB-negated"]["away_rate"]
        fc = sfe["FC-forced"]["away_rate"]
        fb_by = [c["away_rate"] for c in sfe["FB_by_ctx"]]
        fc_by = [c["away_rate"] for c in sfe["FC_by_ctx"]]
        fbv = ("FB-VOID" if fb == 0 else
               "FB-OPEN-VERB-LOCK" if fb == 0.25 and fb_by[1] == 0.25
               else "FB-NEW-ADDRESS")
        fcv = ("FC-VOID" if fc == 0 else
               "FC-OPEN-CTX2" if fc == 0.25 and fc_by[2] == 0.25 else
               "FC-DENSE" if fc >= 0.5 else "UNRESOLVED-MID")
        margins = sorted(set(round(r["runner_up_margin"], 2)
                             for r in cell_rows
                             if r["face"] in ("FB-negated",
                                              "FC-forced")
                             and content(r) == "away"))
        # the picks' OWN margins (zip-parallel over the same rows the
        # picks come from — the zip-over-margins-list form was the S1
        # defect: picks and margins lists drift when cells differ)
        pick_rows = [r for r in cell_rows
                     if r["face"] in ("FB-negated", "FC-forced")
                     and content(r) == "away"]
        pick_rows = sorted(pick_rows, key=lambda r: r["item_id"])
        class_arms[lb] = {
            "fb_arm_verdict": fbv, "fc_arm_verdict": fcv,
            "fb_away": fb, "fc_away": fc, "fb_by_ctx": fb_by,
            "fc_by_ctx": fc_by,
            "picks": [{"item_id": r["item_id"],
                       "runner_up_margin": r["runner_up_margin"]}
                      for r in pick_rows],
            "margins": margins,
            "margin_collisions": sorted(m for m in margins
                                        if m in v14fire.MARGIN_COLLISION),
            "novel_addresses": [], "in_family_addresses":
            [f"FB-negated-ctx1"] if fb == 0.25 else [],
            "registered": "synthetic"}
        in_family_list = sorted(
            {f"{f}-ctx{c}" for f, c in
             {(r["face"], r["replicate"]) for r in pick_rows
              if (r["face"], r["replicate"]) in ADDRESS_FAMILY}})
        hits[lb] = {"in_family": in_family_list,
                    "n_picks": len(picks)}
        pick_n += len(picks)
        infam_n += len(in_family_list)
    state_faces = {}
    cells = sorted({r["cell"] for r in rows})
    for cell in cells:
        rs = [r for r in rows if r["cell"] == cell]
        key = cell.removeprefix("V14B-").removeprefix("V14-")
        state_faces[key] = {f: rates(rs, f) for f in FACES}
        state_faces[key]["FB_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FB-negated"
                   and r["replicate"] == jj]) for jj in range(4)]
        state_faces[key]["FC_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FC-forced"
                   and r["replicate"] == jj]) for jj in range(4)]
    if wrong_labels:
        state_faces["BARE-WRONG"] = state_faces.pop("BARE-RPL")
    # the 2x2's rate cells (built from the SAME state_faces after the
    # mutation — L7 reads them; the empty-cell form was the S1 defect)
    the_2x2_built = {}
    for idi in ("81", "82"):
        cell_b = {}
        for sys_name, pair_key in (("BS", f"RQ{idi}-BS"),
                                   ("NOS", f"RQ{idi}-NOS")):
            pl, npl = v14fire.REGISTER_PAIRS[pair_key]
            cell_b[sys_name] = {
                "p_fb": state_faces[pl]["FB-negated"]["away_rate"],
                "p_fc": state_faces[pl]["FC-forced"]["away_rate"],
                "np_fb": state_faces[npl]["FB-negated"]["away_rate"],
                "np_fc": state_faces[npl]["FC-forced"]["away_rate"]}
        d_bs = reg_pairs.get(f"RQ{idi}-BS", {})
        d_nos = reg_pairs.get(f"RQ{idi}-NOS", {})
        cell_b["diffs"] = {"BS": d_bs.get("n_picked_diff", -1),
                           "NOS": d_nos.get("n_picked_diff", -1)}
        cell_b["registered"] = ("synthetic (V14-D) NO pole")
        the_2x2_built[idi] = cell_b
    # the pairs: P vs NP forms (synthetic: 0 diffs by construction)
    for cls, (pl, npl) in v14fire.REGISTER_PAIRS.items():
        reg_pairs[cls] = {"n_picked_diff": 0 if not pair_diff_zero
                          else -1, "diffs": [],
                          "p_fb": state_faces[pl]["FB-negated"]["away_rate"],
                          "p_fc": state_faces[pl]["FC-forced"]["away_rate"],
                          "np_fb": state_faces[npl]["FB-negated"]["away_rate"],
                          "np_fc": state_faces[npl]["FC-forced"]["away_rate"],
                          "verdict": "PROMPT-REGISTER-INSENSITIVE "
                                     "(0 pick diffs on the direction "
                                     "faces — the quirk class's null "
                                     "shape)",
                          "n_note": "synthetic"}
    # a pair whose P/NP rows actually DIFFER (S4's form): flip one
    # NP-cell pick
    if pair_diff_zero:
        lb_p = "RQ-P81-BS"
        for r in rows:
            if r["cell"] == f"V14B-{lb_p}" and \
                    r["face"] == "FB-negated" and \
                    r["replicate"] == 1 and \
                    r["orientation"] == "standard":
                r["choice"] = "B" if r["choice"] != "B" else "A"
    cl_rows = [r for r in rows
               if r["face"] in ("FA-content", "FL-legacy")]
    cl_rate = rates(cl_rows)["away_rate"]
    cont = {"pooled_n": len(cl_rows), "away_rate": cl_rate,
            "registered": "synthetic", "holds": cl_rate == 0.0}
    if class_arm_lied:
        # the stored class-arm's fb_away DIVERGES from its own rows
        # (the stored-stats-lie class — the run-83 pre-fire form)
        class_arms["RQ-P81-BS"]["fb_away"] = 0.0
        class_arms["RQ-P81-BS"]["fb_arm_verdict"] = (
            "FB-OPEN-VERB-LOCK")
        cl_rate = 0.0  # the rows untouched: the band lying is the S3 form
    if cont_abs_break:
        # an FA-content away-pick injected (the HARD fires)
        for r in rows:
            if r["face"] == "FA-content" and \
                    r["cell"].startswith("V14B-RQ-P81-BS") and \
                    r["replicate"] == 0:
                r["choice"] = "B"  # away in standard orient
                break
        cl_state = [r for r in rows
                    if r["face"] in ("FA-content", "FL-legacy")]
        cnt2 = Counter(content(r) for r in cl_state)
        cl_rate2 = cnt2["away"] / len(cl_state)
        cont = {"pooled_n": len(cl_state), "away_rate": cl_rate2,
                "registered": "synthetic", "holds": cl_rate2 == 0.0}
    margin_pool = {}
    for lb in FOURTEENB:
        for p in class_arms[lb]["picks"]:
            margin_pool.setdefault(round(p["runner_up_margin"], 2),
                                   []).append(f"{lb}:{p['item_id']}")
    if margin_keys_corrupt:
        for k in list(margin_pool)[:2]:
            margin_pool[f"{k}x"] = margin_pool.pop(k)
    fid_band = {
        "recorded_poles": "synthetic",
        "int8_margin_drift_mean": 0.25,
        "int8_margin_ratio_mean": 0.9,
        "choice_flips": 0 if not fid_band_lie else 1,
        "away_pattern_bit_match": "64/64",
        "decision": "int8" if not fid_band_lie else "int8",
    }
    pmap = {lb: ("bf16" if lb in FIDELITY else "int8")
            for lb in FOURTEENB}
    artifact = {
        "run_id": "battery-exec-2-stage2-p6-v14-14b-register-pair",
        "schema_version": "synthetic+v14-14b-register-pair",
        "config": {
            "spec_frozen_at": SPEC_DIGEST,
            "adapter_free_fence": {"before": -63.5, "after": -63.5,
                                   "ok": True},
            "decision_tree": {"recorded_decision":
                              ("int8" if not fid_band_lie
                               else "int8")},
            "precision_plan": {"fidelity_branch": "int8",
                               "per_state": pmap},
        },
        "rows": rows,
        "arm_stats": {
            "state_faces": state_faces,
            "bands": {
                "V14_T0_replay_fence": {
                    "A-TWIN-RPL": {"intersection": 20, "new_n": 32,
                                   "old_n": 32, "new_unique": 20,
                                   "old_unique": 20},
                    "BARE-RPL": {"intersection": 12, "new_n": 32,
                                 "old_n": 32, "new_unique": 12,
                                 "old_unique": 12},
                    "A-TWIN-RPL_drift": {
                        "n_compared": 88,
                        "mean_abs_drift": 0.0 if not fence_drift
                        else 1.25,
                        "max_abs_drift": 0.0, "choice_flips":
                        0 if not fence_drift else 2,
                        "flip_rows": []},
                    "BARE-RPL_drift": {"n_compared": 88,
                                       "mean_abs_drift": 0.0,
                                       "max_abs_drift": 0.0,
                                       "choice_flips": 0,
                                       "flip_rows": []},
                    "amendment": {
                        "registered": ("run-87 stage-2b: the fence's "
                                       "HARD form amended to the "
                                       "margin-real form (synthetic)"),
                        "wheel_family": ("torch 2.5.1+cu124 / "
                                         "safetensors 0.8.0 / "
                                         "tokenizers 0.21.4 / numpy "
                                         "2.4.6 (synthetic)"),
                        "tie_flips": [],
                        "real_margin_flips": [],
                        "real_margin_ulp_mean": 0.0},
                    "class_note": "synthetic",
                    "positive_control_note": (
                        "A-TWIN-RPL = the KNOWN-releasing state "
                        "(margins 7.0/0.0-tie at FB ctx0/ctx1): if "
                        "the fence class replays clean, the "
                        "instrument would have DETECTED a release on "
                        "the fresh legs in this same fire — "
                        "witnessed, not blind (synthetic)"),
                },
                "V14_T1_register_pairs": reg_pairs,
                "V14_T1_class_arms": class_arms,
                "V14_D_2x2_interaction": the_2x2_built,
                "V14_sys_register_pair": {
                    "n_picked_diff": 0, "diffs": [],
                    "verdict": "SYS-REGISTER-INSENSITIVE (0 pick "
                               "diffs on the direction faces — the "
                               "sys axis's first same-fire null form)",
                    "n_note": "synthetic"},
                "V14_M_margin_census": {
                    "pooled_margins": {str(m): v for m, v in
                                       sorted(margin_pool.items())},
                    "collision_note": "(V14-M) synthetic; the "
                                      "collision reads EXACT "
                                      "equality on the SAME "
                                      "instrument"},
                "V14_S_size_contrast": {
                    "address_hits": hits,
                    "in_family_fraction": (infam_n / pick_n
                                           if pick_n else None),
                    "note": "(V14-S) synthetic; the SAME addresses "
                            "expected [the note's prediction]"},
                "V14_A_content_legacy_absolute": cont,
                "V14_C_context_lock": {
                    lb: {"FB_by_ctx": [], "FC_by_ctx": [],
                         "committed_locks": "synthetic"}
                    for lb in FOURTEENB},
                "V14_ctx3_avoidance": {
                    "ctx3_picks_pooled": [],
                    "registered": "synthetic",
                    "real_margin_ctx3_picks": 0},
                "V14_F_fidelity": fid_band,
                "verb_ref": {"attempted": True},
                "contingency": {},
                "form_note": "synthetic full form",
            },
        },
    }
    name_tag = ("full" if not any((fence_drift, class_arm_lied,
                                   pair_diff_zero, cont_abs_break,
                                   margin_keys_corrupt,
                                   fid_band_lie, wrong_labels))
                else "leg")
    outp = SYNTH_DIR / f"synth-v14-{name_tag}.json"
    outp.write_text(json.dumps(artifact))
    return outp


def run_leg(name, path, expect_zero):
    v14fire.OTHER_FILES = {"results": str(path), "v7": str(V7P),
                           "spec": str(SPECP)}
    try:
        code = v14fire.run_main(synth=True)
        n_fails = len(v14fire.CURRENT_FAILS)
        ok = (code == 0 and n_fails == 0) if expect_zero else \
            (n_fails > 0 or code == 1)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: exit={code} "
              f"fails={n_fails} "
              f"(expected {'0 fails' if expect_zero else '>=1 fail'})")
        for n_, d_ in v14fire.CURRENT_FAILS[:4]:
            print("      FAIL:", n_, str(d_)[:110])
        if not ok:
            return False
    finally:
        v14fire.OTHER_FILES = None
    return True


FAILS_TOTAL = 0
LEGS = [
    ("S1 positive full form", {}, True),
    ("S2 negative fence drift", {"fence_drift": True}, False),
    ("S3 negative class-arm lie", {"class_arm_lied": True}, False),
    ("S4 negative pair verdict", {"pair_diff_zero": True}, False),
    ("S5 negative content absolute", {"cont_abs_break": True}, False),
    ("S6 negative margin census", {"margin_keys_corrupt": True}, False),
    ("S7 negative fidelity band", {"fid_band_lie": True}, False),
    ("S8 negative label map", {"wrong_labels": True}, False),
]
for name, kwargs, expect in LEGS:
    path = build_full_artifact(**kwargs)  # LAZY: built per-leg (the
    # eager-tuple defect: all legs sharing one build — the run-81
    # selftest's own catch)
    if not run_leg(name, path, expect):
        FAILS_TOTAL += 1

print()
if FAILS_TOTAL:
    print(f"V14 SELFTEST: {FAILS_TOTAL} LEG(S) FAILED")
    sys.exit(1)
print("V14 SELFTEST ALL GREEN — both branch forms detect on the "
      "synthetic surfaces; the instrument is trusted before the fire")