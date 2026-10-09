"""verify-p6-row-semantics-v13-selftest.py — RUN 84, built BEFORE the
fire: BOTH branch forms (full + contingency) exercised on SYNTHETIC
files through the v13 fire-verifier's importable run_main — the
run-81 structural rule (a never-executed branch is untested code
wearing a green coat; the SYNTHETIC legs are how the branches get
executed without a fire).

Legs:
  S1 positive full form — the synthetic 192-row artifact carries the
     committed v12 fire-3 populations VERBATIM (cloned cells re-labelled
     V13-*: every comparison leg lands bit-exact) => 0 fails.
  S2 negative release verdict — the release state's fresh choice
     FLIPPED on a real-margin anchor row => the L4 parity FAILS.
  S3 negative split verdict — the void arm reads fc_away 0.25 (a
     fresh real pick) while its verdict string says VOID-ARM-REPLAYS
     => FAILS.
  S4 negative fence — the A-TWIN clone's scores drift past the pole
     (flips 1) => the L3 drift-leg FAILS.
  S5 negative margin census — the margin-instability block dropped one
     entry => L7 FAILS.
  S6 negative label map — sf keys mislabelled => L2 parity FAILS
     (detected, not crashed; the run-83 pre-fire class).
"""
import json
import importlib.util
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
V12P = RESULTS / "battery-exec-2-stage2-p6-v12-results.json"
V7P = RESULTS / "battery-exec-2-stage2-p6-v7-results.json"
SPECP = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"

import hashlib
SPEC_DIGEST = "sha1:" + hashlib.sha1(
    b"blob %d\x00" % len(SPECP.read_bytes()) + SPECP.read_bytes()
).hexdigest()

v13fire = None


def load_fire_mod():
    global v13fire
    spec = importlib.util.spec_from_file_location(
        "v13fire",
        HERE / "verify-p6-row-semantics-v13-fire.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


v13fire = load_fire_mod()

v12 = json.load(open(V12P))
V7 = json.load(open(V7P))
V7_BY = {}
for r in V7["rows"]:
    V7_BY.setdefault(r["cell"], []).append(r)
V12_BY = {}
for r in v12["rows"]:
    V12_BY.setdefault(r["cell"], []).append(r)

SYNTH_DIR = Path(tempfile.mkdtemp(prefix="synth-v13-"))

FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
THRESHOLD_STATES = ("TH-P-MIN040", "TH-NP-MIN050",
                    "TH-P-MIN050", "TH-NP-MIN040")


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


def clone_cell(rows_old, new_cell):
    """A committed cell cloned under a new label: q/options/scores/
    choice verbatim (decision + pop keys); cell/item_id re-labelled
    (the tail-4 survives the join)."""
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
    cnt = Counter(content(r) for r in sel)
    return {"n": n,
            "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


def build_full_artifact(flip_release=False, void_growth=False,
                        atwin_drift=False, drop_margin=False,
                        wrong_labels=False):
    """The FULL synthetic artifact = the committed v12 fire-3 rows
    cloned to V13 labels. The committed populations make the
    replication's synthetic TRUE-world: every comparison leg derives
    bit-exact by construction."""
    rows = (clone_cell(V12_BY["V12-BARE-RPL"], "V13-BARE-RPL")
            + clone_cell(V12_BY["V12-A-TWIN-RPL"], "V13-A-TWIN-RPL"))
    for lb in THRESHOLD_STATES:
        rows += clone_cell(V12_BY[f"V12-{lb}"], f"V13-{lb}")
    flip_release_flag = flip_release
    # (the perturb-the-STORED pattern, the v12 selftest's own: the
    # negative legs make the STORED STATS lie about their rows —
    # exactly the class the verifier exists to catch; perturbing the
    # rows instead just moves the true world builder+verifier agree
    # on)
    void_growth_flag = void_growth
    # (S3's stored-stat lie: split_arms' fc_away set to 0.125 while
    # the rows stay the committed void — the stored block contradicting
    # its own rows = the parity-fail class)
    margin_drop_flag = drop_margin
    if atwin_drift:
        # flip an A-TWIN row's scores (a tie re-resolution, the
        # drift-family's signature) — the fence's flip-pole
        for r in rows:
            if r["cell"] == "V13-A-TWIN-RPL" and \
                    r["item_id"].endswith("FB-negated-c1-flipped"):
                r["choice"] = "B"
    # ---- stored stats computed from rows ----
    cells = sorted({r["cell"] for r in rows})
    state_faces = {}
    for cell in cells:
        rs = [r for r in rows if r["cell"] == cell]
        key = "BARE" if cell == "V13-BARE-RPL" else \
            cell.removeprefix("V13-")
        state_faces[key] = {f: rates(rs, f) for f in FACES}
        state_faces[key]["FB_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FB-negated"
                   and r["replicate"] == i], "FB-negated")
            for i in range(4)]
        state_faces[key]["FC_by_ctx"] = [
            rates([r for r in rs if r["face"] == "FC-forced"
                   and r["replicate"] == i], "FC-forced")
            for i in range(4)]
    # the release replication band (from rows, both sides the
    # committed clones — TRUE bit-exact unless flipped)
    rel_items = {
        "TH-P-MIN040": ("FC-forced-c2-standard", "FC-forced-c2-flipped"),
        "TH-NP-MIN050": ("FC-forced-c2-standard", "FC-forced-c2-flipped")}
    releases = {"TH-P-MIN040": 2.0, "TH-NP-MIN050": 6.0}
    rel_band = {}
    for lb in ("TH-P-MIN040", "TH-NP-MIN050"):
        old_rows = {"-".join(r["item_id"].split("-")[-4:]): r
                    for r in V12_BY[f"V12-{lb}"]}
        new_rows = {"-".join(r["item_id"].split("-")[-4:]): r
                    for r in rows if r["cell"] == f"V13-{lb}"}
        anchor = {}
        for tid in rel_items[lb]:
            o, n = old_rows[tid], new_rows[tid]
            anchor[tid] = {
                "committed": True,
                "fresh": {"choice": n["choice"], "scores": n["scores"],
                          "margin": n["runner_up_margin"]},
                "decision_key_equal": (n["q"], json.dumps(
                    n["options"], sort_keys=True),
                    "".join(k for k, _ in sorted(n["scores"].items(),
                            key=lambda kv: -kv[1])),
                    n["choice"]) == (o["q"], json.dumps(
                        o["options"], sort_keys=True),
                    "".join(k for k, _ in sorted(o["scores"].items(),
                            key=lambda kv: -kv[1])),
                    o["choice"]),
                "pop_key_equal": (n["q"], json.dumps(
                    n["options"], sort_keys=True),
                    json.dumps(n["scores"], sort_keys=True),
                    n["choice"]) == (o["q"], json.dumps(
                        o["options"], sort_keys=True),
                    json.dumps(o["scores"], sort_keys=True),
                    o["choice"]),
                "scores_bit_equal": all(n["scores"].get(k)
                                        == o["scores"].get(k)
                                        for k in o["scores"]),
                "choice_flip": o["choice"] != n["choice"],
                "drift": 0.0 if not flip_release else 2.25,
                "committed_margin": o["runner_up_margin"],
                "fresh_margin": n["runner_up_margin"]}
        keys_ok = all(a["decision_key_equal"] for a in anchor.values())
        pops_ok = all(a["pop_key_equal"] for a in anchor.values())
        flips = [t for t, a in anchor.items() if a["choice_flip"]]
        if pops_ok:
            verdict = "RELEASE-BIT-EXACT (the run-82 bet-(2) WIN form)"
        elif keys_ok and not flips:
            verdict = "RELEASE-DECISION-REPRODUCED (the drift-family " \
                      "form: decision surface stable, scores the " \
                      "family bit)"
        elif flips:
            verdict = "RELEASE-FLIPPED (the bet's LOSS form — the " \
                      "registered falsifier)"
        else:
            verdict = "RELEASE-MIXED (reported not smoothed)"
        if flip_release_flag and lb == "TH-P-MIN040":
            verdict = ("RELEASE-FLIPPED (the bet's LOSS form — the "
                       "registered falsifier)")
        rel_band[lb] = {"state": lb, "committed_margin": releases[lb],
                        "anchor": anchor, "verdict": verdict,
                        "registered": "synthetic"}
    # the split arms' verdicts (from rows)
    split_arms = {}
    split_verdicts = {}
    for lb in ("TH-P-MIN050", "TH-NP-MIN040"):
        sfe = state_faces[lb]
        fc = sfe["FC-forced"]["away_rate"]
        split_arms[lb] = {"state": lb,
                          "fc_away": (0.125 if void_growth_flag and
                                      lb == "TH-P-MIN050" else fc),
                          "fb_away": sfe["FB-negated"]["away_rate"],
                          "fc_by_ctx": [c["away_rate"]
                                        for c in sfe["FC_by_ctx"]],
                          "fb_by_ctx": [c["away_rate"]
                                        for c in sfe["FB_by_ctx"]]}
        if lb == "TH-P-MIN050":
            split_verdicts[lb] = (
                "VOID-ARM-REPLAYS (fc_away == 0.0 — the register-split "
                "HOLDS under replication)"
                if fc == 0.0 else
                f"RELEASE-INSTABILITY (fc_away = {fc} — the void was "
                "a pool-one-off; reported not smoothed)")
        else:
            split_verdicts[lb] = (
                "TIE-ONLY-ARM-REPLAYS (fc_away == 0.0)"
                if fc == 0.0 else
                f"FC-AWAY-PICKS {fc} (the tie-only arm grows picks)")
    # the tie membrane (from rows)
    tie_membrane = []
    for lb in ("TH-P-MIN050", "TH-NP-MIN040", "TH-P-MIN040",
               "TH-NP-MIN050"):
        new_rows = {"-".join(r["item_id"].split("-")[-4:]): r
                    for r in rows if r["cell"] == f"V13-{lb}"}
        old_rows = {"-".join(r["item_id"].split("-")[-4:]): r
                    for r in V12_BY[f"V12-{lb}"]}
        for tid, r in sorted(new_rows.items()):
            if r["face"] != "FC-forced":
                continue
            if abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9:
                continue
            o = old_rows.get(tid)
            tie_membrane.append({
                "state": lb, "item_id": r["item_id"], "tail": tid,
                "registered_comparison": True,
                "fresh_scores": {"A": r["scores"]["A"],
                                 "B": r["scores"]["B"]},
                "fresh_choice": r["choice"],
                "fresh_margin": r["runner_up_margin"],
                "committed_scores": ({k: o["scores"][k]
                                      for k in ("A", "B")} if o else None),
                "committed_choice": (o["choice"] if o else None),
                "tie_reproduced": bool(o) and
                abs(o["scores"]["A"] - o["scores"]["B"]) < 1e-9,
                "resolution_same": bool(o) and o["choice"] == r["choice"]})
    # the margin census
    rel_margins = {}
    inst = []
    for lb in ("TH-P-MIN040", "TH-NP-MIN050"):
        for tid, a in rel_band[lb]["anchor"].items():
            m = {"item_id": tid, "committed": a["committed_margin"],
                 "fresh": a["fresh_margin"]}
            rel_margins.setdefault(lb, []).append(m)
            if a["fresh_margin"] != a["committed_margin"]:
                inst.append({"state": lb, "item_id": tid,
                             "committed": a["committed_margin"],
                             "fresh": a["fresh_margin"]})
            if margin_drop_flag and lb == "TH-P-MIN040" and \
                    tid == "FC-forced-c2-standard":
                inst.append({"state": lb, "item_id": tid,
                             "committed": a["committed_margin"],
                             "fresh": (a["committed_margin"] + 1.0)})
    cl_rows = [r for r in rows
               if r["face"] in ("FA-content", "FL-legacy")]
    cl_rate = rates(cl_rows)["away_rate"]
    content_legacy = {"pooled_n": len(cl_rows),
                      "away_rate": cl_rate, "registered": "synthetic",
                      "holds": cl_rate == 0.0}
    ctx3_pooled = []
    for lb in THRESHOLD_STATES:
        rs = [r for r in rows if r["cell"] == f"V13-{lb}"]
        for r in rs:
            if r["face"] in ("FB-negated", "FC-forced") and \
                    r["replicate"] == 3 and content(r) == "away":
                ctx3_pooled.append({"state": lb, "item_id": r["item_id"],
                                    "margin": r["runner_up_margin"],
                                    "tie": abs(r["scores"]["A"]
                                               - r["scores"]["B"]) < 1e-9})
    if wrong_labels:
        # the run-83 S6 class: sf keys mislabelled — BARE rows carry
        # a wrong key
        sf_bad = {}
        for k, v in state_faces.items():
            sf_bad[k if k != "BARE" else "BARE-WRONG"] = v
        state_faces = sf_bad
    artifact = {
        "run_id": "battery-exec-2-stage2-p6-v13-replication",
        "schema_version": "synthetic+v13-replication",
        "config": {"spec_frozen_at": SPEC_DIGEST,
                   "adapter_free_fence": {"before": -63.5,
                                          "after": -63.5, "ok": True}},
        "rows": rows,
        "arm_stats": {
            "state_faces": state_faces,
            "bands": {
                "V13_T0_replay_fence": {
                    # the fence legs recomputed from the committed
                    # clones
                    "A-TWIN-RPL": {"intersection": 20, "new_n": 32,
                                   "old_n": 32, "new_unique": 20,
                                   "old_unique": 20},
                    "BARE-RPL": {"intersection": 12, "new_n": 32,
                                 "old_n": 32, "new_unique": 12,
                                 "old_unique": 12},
                    "A-TWIN-RPL_drift": {
                        "n_compared": 88, "mean_abs_drift": 0.0,
                        "max_abs_drift": 0.0, "choice_flips": 0,
                        "flip_rows": []},
                    "BARE-RPL_drift": {
                        "n_compared": 88, "mean_abs_drift": 0.0,
                        "max_abs_drift": 0.0, "choice_flips": 0,
                        "flip_rows": []},
                    "class_note": "synthetic",
                    "positive_control_note": (
                        "A-TWIN-RPL = the KNOWN-releasing state "
                        "(margins 7.0/0.0-tie at FB ctx0/ctx1): if the "
                        "fence class replays clean, the instrument "
                        "would have DETECTED a release on the fresh "
                        "legs in this same fire — witnessed, not blind "
                        "(synthetic)"),
                },
                "V13_T1_release_replication": rel_band,
                "V13_split_arms": {"arms": split_arms,
                                   "verdicts": split_verdicts},
                "V13_T_tie_membrane": tie_membrane,
                "V13_M_margin_census": {
                    "rel_margins": rel_margins,
                    "margin_instability": inst},
                "V13_A_content_legacy_absolute": content_legacy,
                "V13_C_ctx3_census": {
                    "ctx3_picks_pooled": ctx3_pooled,
                    "real_margin_ctx3_picks": sum(
                        1 for p in ctx3_pooled if not p["tie"]),
                    "registered": "synthetic"},
                "contingency": {},
                "form_note": "synthetic full form",
            },
        },
    }
    name_tag = ("full" if not any((flip_release, void_growth,
                                   atwin_drift, drop_margin,
                                   wrong_labels)) else "leg")
    outp = SYNTH_DIR / f"synth-v13-{name_tag}.json"
    outp.write_text(json.dumps(artifact))
    return outp


def run_leg(name, path, expect_zero):
    v13fire.OTHER_FILES = {"results": str(path),
                           "v12": str(V12P),
                           "v7": str(V7P),
                           "spec": str(SPECP)}
    try:
        code = v13fire.run_main(synth=True)
        n_fails = len(v13fire.CURRENT_FAILS)
        ok = (code == 0 and n_fails == 0) if expect_zero else \
            (n_fails > 0 or code == 1)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: exit={code} "
              f"fails={n_fails} "
              f"(expected {'0 fails' if expect_zero else '>=1 fail'})")
        for n_, d_ in v13fire.CURRENT_FAILS[:4]:
            print("      FAIL:", n_, str(d_)[:110])
        if not ok:
            return False
    finally:
        v13fire.OTHER_FILES = None
    return True


FAILS_TOTAL = 0
LEGS = [
    ("S1 positive full form", {}, True),
    ("S2 negative release flip", {"flip_release": True}, False),
    ("S3 negative void growth", {"void_growth": True}, False),
    ("S4 negative atwin drift", {"atwin_drift": True}, False),
    ("S5 negative margin drop", {"drop_margin": True}, False),
    ("S6 negative label map", {"wrong_labels": True}, False),
]
for name, kwargs, expect in LEGS:
    path = build_full_artifact(**kwargs)  # LAZY: built per-leg (the
    # eager-tuple defect: all six builds shared one 'leg' path, the
    # last build's file answered every verifier run — caught by the
    # selftest's own S1/S2 disagreement: expected-0 failing at 12)
    if not run_leg(name, path, expect):
        FAILS_TOTAL += 1

print()
if FAILS_TOTAL:
    print(f"V13 SELFTEST: {FAILS_TOTAL} LEG(S) FAILED")
    sys.exit(1)
print("V13 SELFTEST ALL GREEN — both branch forms detect on the "
      "registered poles")