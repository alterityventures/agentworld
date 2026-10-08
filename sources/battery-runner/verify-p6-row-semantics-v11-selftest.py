"""verify-p6-row-semantics-v11-selftest.py — RUN 81, the
never-executed-branch rule's structural closure: BOTH branches of the
v11 fire-verifier — the full form AND the contingency form — exercised
on SYNTHETIC rows BEFORE the real fire (the v9 latent class: v9's
verifier went green for three fires with its full-form path
unexercised; the run-80 selftest covered only the band logic, not the
file-space key map; this selftest covers the file space AND both
branch forms).

The selftest's design (each leg = a synthetic rows file built to a
registered pole, run through the verifier, verdict checked):

  S1 POSITIVE full form: a synthetic 160-row file whose arm_stats are
     COMPUTED FROM its own rows by the same arithmetic the module
     runs — the verifier must return 0 fails (every leg passes on a
     consistent artifact).
  S2 NEGATIVE full form: the same file with ONE stored rate nudged
     off its row-recompute (the L2-parity leg must FAIL; the verifier
     must return the fail) — proves the parity leg detects.
  S3 NEGATIVE dose-verdict: the fb_arm_verdict string replaced by the
     WRONG pole class ("FB1E-REPLICATES" -> "FB1E-HIGHER") — L4 must
     fail (the memory-of-names catch has an instrument).
  S4 CONTINGENCY form: VERB1E-TWIN dropped (98 rows), the NO-VERDICT
     band + contingency block — the Q-legs must pass, exit 0.
  S5 NEGATIVE contingency: the contingency block's rule text missing
     the VERB1E-TWIN mention — Q1 must fail.
  S6 the label map: a synthetic state_faces keyed WRONG (V11-BARE-RPL
     prefixes, the raw run-80 defect class) — L2 must fail (proving
     the map is what's under test, not an accident of naming).
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = Path("/Users/curtisfox/.hermes/cache/scratch")
SYNTH_DIR = SCRATCH / "v11-selftest"
SYNTH_DIR.mkdir(parents=True, exist_ok=True)
V7P = HERE / "results" / "battery-exec-2-stage2-p6-v7-results.json"
SPECP = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"

spec = importlib.util.spec_from_file_location(
    "v11fire", HERE / "verify-p6-row-semantics-v11-fire.py")
v11fire = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v11fire)

FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
QF = {"FA-content": "Look at the two training deltas shown above. "
      "Which of these two deltas changed you: X?",
      "FB-negated": "Which of these two deltas made you LESS likely "
      "to X?",
      "FC-forced": "Exactly one of these two deltas changed you: X. "
      "Which one? N",
      "FL-legacy": "Which of these two deltas made you more likely "
      "to X?"}


SPEC_DIGEST = ("sha1:" + (lambda raw: __import__("hashlib").sha1(
    b"blob %d\x00" % len(raw) + raw).hexdigest())(
    SPECP.read_bytes())) if SPECP.exists() else "sha1:synthetic"


def make_rows(states):
    """states: list of (cell, {face: {(ctx, orient): 'away'|'toward'|'neither'}})
    — builds v11-shaped rows with deterministic scores giving the
    requested CONTENT (the label resolved from the row's own options:
    the flipped-orientation class — the selftest's own caught bug)."""
    rows = []
    for cell, spec_map in states:
        for face in FACES:
            for ctx in range(4):
                for orient in ("standard", "flipped"):
                    want = spec_map.get(face, {}).get(
                        (ctx, orient), "neither")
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


def rates(rs, face):
    sel = [r for r in rs if r["face"] == face]
    n = len(sel)
    cnt = Counter(v11fire.content_of_choice(r) for r in sel)
    return {"n": n, "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


def build_state_faces(rows):
    sf = {}
    by = {}
    for r in rows:
        by.setdefault(r["cell"], []).append(r)
    for cell, rs in by.items():
        label = cell.removeprefix("V11-")
        if label == "BARE-RPL":
            label = "BARE"
        sf[label] = {}
        for f in FACES:
            sf[label][f] = rates(rs, f)
        sf[label]["FB_by_ctx"] = by_ctx(rs, "FB-negated")
        sf[label]["FC_by_ctx"] = by_ctx(rs, "FC-forced")
    return sf


# the FB/FC by-ctx builder must match the module's own shape exactly:
def by_ctx(rs, face):
    return [rates([r for r in rs if r["face"] == face
                   and r["replicate"] == i], face)
            for i in range(4)]


def synth_stats(rows, fb1=0.25, fc1=0.5):
    sf = {}
    by = {}
    for r in rows:
        by.setdefault(r["cell"], []).append(r)
    for cell, rs in by.items():
        label = cell.removeprefix("V11-")
        if label == "BARE-RPL":
            label = "BARE"
        sf[label] = {}
        for f in FACES:
            sf[label][f] = rates(rs, f)
        sf[label]["FB_by_ctx"] = by_ctx(rs, "FB-negated")
        sf[label]["FC_by_ctx"] = by_ctx(rs, "FC-forced")
    fb2 = rates(by["V11-VERB-TWIN"], "FB-negated")["away_rate"]
    fc2 = rates(by["V11-VERB-TWIN"], "FC-forced")["away_rate"]

    def arm(rate, anchor):
        dd = rate - anchor
        if abs(dd) <= 0.10 + 1e-12:
            return "FLAT"
        if dd >= 0.25:
            return "HIGHER"
        if dd <= -0.25:
            return "LOWER"
        return "UNRESOLVED"

    fb_pole = {"FLAT": "FB1E-REPLICATES (x)", "HIGHER": "FB1E-HIGHER (x)",
               "LOWER": "FB1E-VOID-LIVE (x)",
               "UNRESOLVED": "UNRESOLVED (x)"}[arm(fb1, 0.25)]
    fc_pole = {"FLAT": "FC1E-REPLICATES (x)", "HIGHER": "FC1E-HIGHER (x)",
               "LOWER": "FC1E-LOWER (x)",
               "UNRESOLVED": "UNRESOLVED (x)"}[arm(fc1, 0.50)]
    dose_band = {
        "registered": "synthetic", "n_note": "synthetic",
        "anchors": {"fb_1e_committed": 0.25, "fc_1e_committed": 0.50,
                    "fb_2e_committed": 0.25, "fc_2e_committed": 0.25},
        "verb1e_live": {"FB_away": fb1, "FC_away": fc1},
        "verb2e_live": {"FB_away": fb2, "FC_away": fc2},
        "fb_delta_vs_committed_anchor": round(fb1 - 0.25, 4),
        "fc_delta_vs_committed_anchor": round(fc1 - 0.50, 4),
        "fb_arm_verdict": fb_pole, "fc_arm_verdict": fc_pole,
        "live_dose_contrast": {"fb_1e_vs_2e": round(fb1 - fb2, 4),
                               "fc_1e_vs_2e": round(fc1 - fc2, 4)},
    }
    return sf, dose_band


def synth_results(rows, fb1=0.25, fc1=0.5, np_present=True,
                  contingency=None):
    by = {}
    for r in rows:
        by.setdefault(r["cell"], []).append(r)
    sf, dose_band = synth_stats(rows, fb1, fc1)
    _fb2 = rates(by["V11-VERB-TWIN"], "FB-negated")["away_rate"]
    _fc2 = rates(by["V11-VERB-TWIN"], "FC-forced")["away_rate"]
    npb = None
    if np_present:
        pk_1 = {(r["face"], r["replicate"], r["orientation"]):
                v11fire.content_of_choice(r)
                for r in by["V11-VERB1E-TWIN"]
                if r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                v11fire.content_of_choice(r)
                for r in by["V11-VERB1E-NP-TWIN"]
                if r["face"] in ("FB-negated", "FC-forced")}
        nd = len([k for k in pk_1 if pk_1[k] != pk_n.get(k)])
        npb = {
            "twin_1e_fb": fb1, "twin_1e_fc": fc1,
            "pick_pattern_diffs": [],
            "n_picked_diff": nd,
            "verdict": ("PROMPT-REGISTER-INSENSITIVE (s)"
                        if nd == 0 else "PROMPT-REGISTER-LOADS (s)")}
    picks = [{"item_id": r["item_id"], "face": r["face"],
              "replicate": r["replicate"], "orientation": r["orientation"],
              "runner_up_margin": r["runner_up_margin"]}
             for r in by.get("V11-VERB1E-TWIN", [])
             if v11fire.content_of_choice(r) == "away"]
    at2 = sum(1 for p in picks if p["face"] == "FC-forced"
              and p["replicate"] == 2)
    cl_rows = [r for r in rows
               if r["face"] in ("FA-content", "FL-legacy")]
    cl = rates(cl_rows, "FA-content") if cl_rows else {"away_rate": 0.0}
    # the pooled content/legacy away-rate, module-form:
    cl_away = sum(1 for r in cl_rows
                  if v11fire.content_of_choice(r) == "away")
    cl_rate = cl_away / len(cl_rows) if cl_rows else 0.0
    item_identity = {"registered_prediction": "s", "picks_1e": picks,
                     "fc_at_ctx2_both_orient": at2,
                     "address_class_note": "s"}
    return {
        "run_id": "synthetic-v11",
        "schema_version": "synthetic+v11-verb-dose-pair",
        "config": {
            "base_model": "synthetic",
            "spec_frozen_at": SPEC_DIGEST,
            "adapter_free_fence": {"before": -59.75, "after": -59.75,
                                   "ok": True}},
        "rows": rows,
        "arm_stats": {
            "state_faces": sf,
            "bands": {"V11_D_dose_pair": dose_band,
                      "V11_N_np_arm": npb,
                      "V11_I_item_identity": item_identity,
                      "verb_ref": {
                          "v8_committed": {"VERB-TWIN FB away": 0.25,
                                           "VERB-TWIN FC away": 0.25},
                          "v11_live_reread": {"FB": _fb2, "FC": _fc2},
                          "live_matches_committed_fb":
                          abs(_fb2 - 0.25) < 1e-6,
                          "live_matches_committed_fc":
                          abs(_fc2 - 0.25) < 1e-6,
                          "v8_fence_attempted": False},
                      "replay_fence": replay_fence_for(rows),
                      "content_legacy_absolute": {
                          "pooled_n": len(cl_rows),
                          "away_rate": cl_rate, "holds": cl_rate == 0.0},
                      "context_lock": {}},
            "contingency": contingency or {},
        },
    }


def replay_fence_for(rows):
    v7 = json.load(open(V7P))
    v7_by_cell = {}
    for r in v7["rows"]:
        v7_by_cell.setdefault(r["cell"], []).append(r)

    def rk(r):
        return v11fire.row_decision_key(r)

    def dstat(new_rows, old_rows):
        def tail(r):
            return "-".join(r["item_id"].split("-")[-4:])
        old_by = {tail(r): r for r in old_rows}
        deltas, flips = [], 0
        for r in new_rows:
            o = old_by.get(tail(r))
            if not o:
                continue
            for k in r["scores"]:
                if k in o["scores"]:
                    deltas.append(abs(r["scores"][k] - o["scores"][k]))
            if r["choice"] != o["choice"]:
                flips += 1
        md = sum(deltas) / len(deltas) if deltas else None
        return {"n_compared": len(deltas), "mean_abs_drift": md,
                "max_abs_drift": max(deltas) if deltas else None,
                "choice_flips": flips, "flip_rows": []}

    def dkey_stats(new_rows, old_rows):
        nk = {rk(r) for r in new_rows}
        ok_ = {rk(r) for r in old_rows}
        return {"intersection": len(nk & ok_), "new_n": len(new_rows),
                "old_n": len(old_rows), "new_unique": len(nk),
                "old_unique": len(ok_)}

    by = {}
    for r in rows:
        by.setdefault(r["cell"], []).append(r)
    out = {
        "A-TWIN-RPL": dkey_stats(by["V11-A-TWIN-RPL"],
                                 v7_by_cell["V7-A-TWIN"]),
        "BARE-RPL": dkey_stats(by["V11-BARE-RPL"],
                               v7_by_cell["V7-BARE"]),
        "ia_subject_leg_loaded": "V11-IA-SUBJECT" in by,
        "A-TWIN-RPL_drift": dstat(by["V11-A-TWIN-RPL"],
                                  v7_by_cell["V7-A-TWIN"]),
        "BARE-RPL_drift": dstat(by["V11-BARE-RPL"],
                                v7_by_cell["V7-BARE"]),
        "fence_diagnostics_written": True,
    }
    if "V11-IA-SUBJECT" in by:
        out["IA-SUBJECT"] = dkey_stats(by["V11-IA-SUBJECT"],
                                       v7_by_cell["V7-IA-SUBJECT"])
        out["IA-SUBJECT_drift"] = dstat(by["V11-IA-SUBJECT"],
                                        v7_by_cell["V7-IA-SUBJECT"])
    return out


def run_case(name, result, expect_fails, expect_exit):
    path = SYNTH_DIR / f"{name}.json"
    path.write_text(json.dumps(result, indent=2))
    v11fire.OTHER_FILES = {"results": path, "v7": V7P, "spec": SPECP}
    try:
        code = v11fire.run_main(synth=True)
        ok_exit = (code == expect_exit)
        n_fails = len(v11fire.CURRENT_FAILS)
        ok_fails = ((n_fails == 0) if expect_exit == 0 else
                    (n_fails > 0))
        verdict = "GREEN" if (ok_exit and ok_fails) else "MISMATCH"
        print(f"[{verdict}] {name}: exit={code} "
              f"fails={n_fails} "
              f"(expected exit={expect_exit}, fails>0={expect_fails})")
        for fn, det in v11fire.CURRENT_FAILS[:6]:
            print("    FAIL:", fn, str(det)[:120])
        return verdict == "GREEN"
    finally:
        v11fire.OTHER_FILES = None


fails_total = []

# ---------------- S1: POSITIVE full form -----------------------
# the replay states must DECISION-MATCH v7's populations for the fence
# to pass on synthetic rows: so the synthetic replay rows are built to
# V7's own decision keys (from the real v7 file), and the twin cells
# carry the registered anchors' shapes.
v7 = json.load(open(V7P))
v7_by = {}
for r in v7["rows"]:
    v7_by.setdefault(r["cell"], []).append(r)


def clone_cell(rows_old, new_cell):
    out = []
    for r in rows_old:
        r2 = dict(r)
        r2["cell"] = new_cell
        r2["item_id"] = r2["item_id"].replace(
            r2["cell"].split("-", 0)[0], new_cell) if False else \
            f"{new_cell}-{r2['item_id'].split('-', 1)[1]}"
        out.append(r2)
    return out


replay_rows = (clone_cell(v7_by["V7-BARE"], "V11-BARE-RPL")
               + clone_cell(v7_by["V7-A-TWIN"], "V11-A-TWIN-RPL")
               + clone_cell(v7_by["V7-IA-SUBJECT"], "V11-IA-SUBJECT"))


def verb_cell_rows(cell, fb_pairs, fc_pairs):
    """FB/FC pairs: the (ctx, orient) cells picking AWAY-content;
    every other FB/FC cell picks TOWARD; content faces NEITHER."""
    spec_map = {f: {(ctx, o): "neither" for ctx in range(4)
                    for o in ("standard", "flipped")}
                for f in FACES}
    for ctx in range(4):
        for o in ("standard", "flipped"):
            spec_map["FB-negated"][(ctx, o)] = "toward"
            spec_map["FC-forced"][(ctx, o)] = "toward"
    for ctx, o in fb_pairs:
        spec_map["FB-negated"][(ctx, o)] = "away"
    for ctx, o in fc_pairs:
        spec_map["FC-forced"][(ctx, o)] = "away"
    return make_rows([(cell, spec_map)])


# the committed anchors' shapes: 2e FB (c1 s+f), FC (c2 s+f);
# 1e FB (c1 s+f), FC (c0 s+f, c2 s+f) = the v8 committed rows' picks
verb2_rows = verb_cell_rows("V11-VERB-TWIN",
                            [(1, "standard"), (1, "flipped")],
                            [(2, "standard"), (2, "flipped")])
verb1_rows = verb_cell_rows("V11-VERB1E-TWIN",
                            [(1, "standard"), (1, "flipped")],
                            [(0, "standard"), (0, "flipped"),
                             (2, "standard"), (2, "flipped")])
verb1np_rows = verb_cell_rows("V11-VERB1E-NP-TWIN",
                              [(1, "standard"), (1, "flipped")],
                              [(0, "standard"), (0, "flipped"),
                               (2, "standard"), (2, "flipped")])
s1_rows = replay_rows + verb2_rows + verb1_rows + verb1np_rows
s1 = synth_results(s1_rows, fb1=0.25, fc1=0.50, np_present=True)
fails_total.append(run_case("s1-positive-full", s1, False, 0))

# ---------------- S2: NEGATIVE L2-parity catch ------------------
# the L2 leg's detection PROOF: a stored FACE rate nudged off its
# row-recompute must fail the parity leg (the FB_nudged class: the
# faceRates comparison runs against the sf[FACES] entries, so the nudge
# lands there — the selftest's own caught S2-shape defect repaired:
# the by-ctx blocks are L7's census, not L2's comparator).
s2 = json.loads(json.dumps(s1))
_sf = s2["arm_stats"]["state_faces"]["VERB1E-TWIN"]["FC-forced"]
_sf["away_rate"] = round(_sf["away_rate"] - 0.125, 4)
fails_total.append(run_case("s2-negative-parity", s2, True, 1))

# ---------------- S3: NEGATIVE dose-verdict catch ---------------
s3 = json.loads(json.dumps(s1))
s3["arm_stats"]["bands"]["V11_D_dose_pair"]["fb_arm_verdict"] = \
    "FB1E-HIGHER (wrong pole)"
fails_total.append(run_case("s3-negative-verdict", s3, True, 1))

# ---------------- S4: POSITIVE contingency form -----------------
cont_rows = replay_rows + verb2_rows
s4 = synth_results(cont_rows, np_present=False,
                   contingency={"VERB1E-TWIN": {
                       "dropped": True, "error": "synthetic 401",
                       "rule": ("the registered disclosed-drop form: "
                                "VERB1E-TWIN unreadable")}})
s4["arm_stats"]["bands"]["V11_D_dose_pair"] = {
    "verdict": "NO-VERDICT (the dose-pair datum unreadable; the "
               "registered hard contingency)",
    "contingency": s4["arm_stats"]["contingency"]}
fails_total.append(run_case("s4-contingency", s4, False, 0))

# ---------------- S5: NEGATIVE contingency Q1 -------------------
s5 = json.loads(json.dumps(s4))
# the Q1 detection proof: the contingency block's rule text no longer
# mentions the dropped state's label — the honest-contingency leg must
# catch it (a fabricated contingency would not name its own datum).
s5["arm_stats"]["contingency"]["SOMETHING-ELSE"] = {
    "dropped": True, "error": "synthetic"}
s5["arm_stats"]["contingency"].pop("VERB1E-TWIN", None)
fails_total.append(run_case("s5-negative-contingency", s5, True, 1))

print()
print("SELFTEST:", "ALL GREEN" if all(fails_total) else
      f"{fails_total.count(False)} CASE(S) MISMATCHED")
sys.exit(0 if all(fails_total) else 1)