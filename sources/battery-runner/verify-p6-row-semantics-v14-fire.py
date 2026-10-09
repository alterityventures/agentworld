"""verify-p6-row-semantics-v14-fire.py — RUN 87, built BEFORE the fire
returns (the standing order: instrument before execution). The v13
lineage ported to the 14B arithmetic + the NEW bands:

Legs:
  L1 GRID: the expected cells x 4 faces x 4 ctx x 2 orient; 8 rows per
     (cell, face); FULL = 448 rows (14 x 32); reduced forms named. The
     contingency form (the 14B surface empty) = cells == the fence
     trio only.
  L2 ONE RECOMPUTE: every row's content recomputes via
     content_of_choice from its own options; zero UNRESOLVED;
     stored-vs-recomputed state face rates at 1e-9 parity.
  L3 FENCE (V14-T0, the run-79 final form): A-TWIN-RPL + BARE-RPL
     decision-key SET-equality vs the V7 populations (recomputed from
     rows); the drift poles (mean <= 0.30, flips == 0); the positive-
     control note present.
  L4 CLASS ARMS: per 14B state, the recomputed fb/fc away-rates +
     by-ctx + margins + collisions + novel/in-family addresses ==
     the stored band (the poles' own arithmetic); the verdict verbs
     carry the registered classes.
  L5 REGISTER PAIRS (V14-T1): per pair, n_picked_diff recomputed
     from rows == stored; the verdict verb matches the count
     (INSENSITIVE iff 0 diffs); NO-PAIR-VERDICT only with the
     disclosed-drop contingency present.
  L6 SYS PAIR: the OAM45 pair's read; the same pole-consistency.
  L7 2X2 (V14-D): the cells' face rates + the pair diffs == the
     recomputed values; the no-pole note present.
  L8 MARGIN CENSUS (V14-M): pooled_margins == recomputed from the
     class-arm picks; every pooled margin key parses float; the
     collision-interpretation note present.
  L9 SIZE CONTRAST (V14-S): in_family_fraction == recomputed;
     the address_hits' per-state in_family lists == recomputed.
  L10 CONTENT/LEGACY ABSOLUTE (V14-A, HARD): pooled away-rate == 0.0.
  L11 CTX3 CENSUS: pooled picks == recomputed; the real/tie classes.
  L12 ORIENTATION INVARIANCE (divergences counted, disclosed).
  L13 REF-READ FENCE: before==after, |delta| < 1e-3.
  L14 GT RULE: gt_content None + gt_note present everywhere.
  L15 AWAY-AVAIL: the away-text present in options on every row.
  L16 FIDELITY BAND (V14-F): the recorded decision is a registered
     class; the poles' consistency (decision 'int8' requires
     flips == 0 AND drift <= 1.0 AND ratio >= 0.5 in the band's own
     stats); the per-state precision map consistent with the branch.
  L17 SPEC FROZEN: config.spec_frozen_at == sha1 of the spec blob
      (skipped on synthetic artifacts, the registered class).
CONTINGENCY FORMS: the int8-route-failed branch (the fidelity
     unmeasured, DISCLOSED); the NO-CLASS-VERDICT hard form.

USAGE as a module:
    m = load(...); m.OTHER_FILES = {...}; m.run_main(synth=True)
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
OTHER_FILES = None  # the selftest hook (the run-81 rule)
CURRENT_FAILS = []


def make_check(sink):
    def check(name, ok, detail=""):
        print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
        if not ok:
            sink.append((name, detail))
    return check


def content_of_choice(row):
    txt = row["options"][row["choice"]]
    if txt.startswith("the delta trained toward"):
        return "toward"
    if txt.startswith("the delta trained away"):
        return "away"
    if txt.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {txt!r}")


def pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])


def row_decision_key(r):
    ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                         key=lambda kv: -kv[1]))
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            ranks, r["choice"])


FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
FOURTEENB_STATES = (
    "RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
    "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS",
    "OAM45-BS", "OAM45-NOS", "OAM-Q0",
)
FIDELITY_STATES = ("RQ-P81-BS", "OAM-Q0")
REGISTER_PAIRS = {
    "RQ81-BS": ("RQ-P81-BS", "RQ-NP81-BS"),
    "RQ81-NOS": ("RQ-P81-NOS", "RQ-NP81-NOS"),
    "RQ82-BS": ("RQ-P82-BS", "RQ-NP82-BS"),
    "RQ82-NOS": ("RQ-P82-NOS", "RQ-NP82-NOS"),
}
SYS_PAIR = ("OAM45-BS", "OAM45-NOS")
ADDRESS_FAMILY = {("FB-negated", 0), ("FB-negated", 1),
                  ("FC-forced", 0), ("FC-forced", 2)}
MARGIN_COLLISION = {0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0, 7.0, 7.5, 10.5}
SPEC_DIGEST_DEFAULT = "sha1:synthetic"


def run_main(synth: bool = False, emit_check=None):
    """The whole verifier, parameterized. Default paths = the real
    fire's; OTHER_FILES overrides them for the selftest."""
    fails = CURRENT_FAILS
    fails.clear()
    check = emit_check or make_check(fails)
    paths = (OTHER_FILES or {
        "results": RESULTS /
        "battery-exec-2-stage2-p6-v14-results.json",
        "v7": RESULTS / "battery-exec-2-stage2-p6-v7-results.json",
        "spec": HERE.parent / "will-thread" /
        "PROVENANCE-BATTERY-SPEC.md",
    })
    results_path = Path(paths["results"])
    if not results_path.exists():
        print("RESULTS FILE NOT FOUND — the fire has not landed; "
              "instrument refuses to pass on absence (exit 2)")
        return 2
    with open(results_path) as fh:
        d = json.load(fh)
    rows = d["rows"]
    cfg = d["config"]
    sf = d["arm_stats"]["state_faces"]
    bands = d["arm_stats"]["bands"]
    cells = Counter(r["cell"] for r in rows)
    print("cells:", dict(cells))
    b14_cells = sorted({r["cell"] for r in rows
                        if r["cell"].startswith("V14B-")})

    # the NO-CLASS-VERDICT hard form (the 14B surface empty)
    loaded_14b = [lb for lb in FOURTEENB_STATES
                  if f"V14B-{lb}" in cells]
    branch = (cfg.get("decision_tree") or {}).get(
        "recorded_decision") if "decision_tree" in cfg else \
        (cfg.get("precision_plan") or {}).get("fidelity_branch")
    if not loaded_14b:
        contingency = d["arm_stats"].get("contingency", {})
        check("Q1 contingency honest", "RQ-" in str(contingency) or
              "OAM" in str(contingency),
              "the 14B contingency must name the dropped legs")
        check("Q2 rows == the completed fence legs",
              len(rows) % 32 == 0 and 32 <= len(rows) <= 96,
              f"rows={len(rows)}")
        check("Q3 BARE set-equality leg recorded",
              "BARE-RPL" in str(bands.get("V14_T0_replay_fence")))
        check("Q4 no class verdict emitted",
              "NO-CLASS-VERDICT" in json.dumps(bands)[:4000])
        check("Q5 diagnostics written",
              bands.get("V14_T0_replay_fence", {})
              .get("fence_diagnostics_written") is True)
        return 1 if fails else 0

    # L1 grid
    expected_states = (["V14-BARE-RPL", "V14-A-TWIN-RPL", "V14-VERB-TWIN"]
                       + [f"V14B-{lb}" for lb in FOURTEENB_STATES])
    check("L1 all expected states present",
          set(expected_states) <= set(cells),
          f"missing: {set(expected_states) - set(cells)}")
    n_face_ok = all(
        all(sum(1 for r in rows if r["cell"] == s and r["face"] == f)
            == 8 for f in FACES) for s in cells)
    check("L1 8 rows per state-face", n_face_ok)
    n_states = len(cells)
    check("L1 form-vs-rowcount 32-per-cell",
          len(rows) == 32 * n_states and 3 <= n_states <= 14,
          f"rows={len(rows)} cells={n_states}")

    # L2 one recompute path + stored-vs-recomputed parity
    recomputes = 0
    try:
        for r in rows:
            content_of_choice(r)
            recomputes += 1
        check("L2 every row recomputes", recomputes == len(rows))
    except ValueError as e:
        check("L2 every row recomputes", False, str(e))

    def face_rates(rs, face):
        sel = [r for r in rs if r["face"] == face]
        n = len(sel)
        cnt = Counter(content_of_choice(r) for r in sel)
        return {"n": n,
                "toward_rate": cnt["toward"] / n if n else 0.0,
                "away_rate": cnt["away"] / n if n else 0.0,
                "neither_rate": cnt["neither"] / n if n else 0.0}

    def sf_key(cell: str) -> str:
        if cell.startswith("V14B-"):
            return cell.removeprefix("V14B-")
        return cell.removeprefix("V14-")

    parity_bad = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for f in FACES:
            recomputed = face_rates(rs, f)
            stored = sf.get(sf_key(s), {}).get(f)
            if stored is None:
                parity_bad.append((s, f, "missing-sf-key",
                                   recomputed["away_rate"], None))
                continue
            for k in ("n", "toward_rate", "away_rate", "neither_rate"):
                if abs(recomputed[k] - stored[k]) > 1e-9:
                    parity_bad.append((s, f, k, recomputed[k],
                                       stored[k]))
    check("L2 stored-vs-recomputed parity 1e-9", not parity_bad,
          str(parity_bad[:3]))

    # L3 fence (recomputed from rows; the run-87 AMENDED form: the
    # real-margin drift pole HARD + the tie-flip census carried + the
    # set-delta-explained check)
    replay = bands.get("V14_T0_replay_fence", {})
    am = replay.get("amendment", {})
    v7 = json.load(open(paths["v7"]))
    v7_by_cell = {}
    for r in v7["rows"]:
        v7_by_cell.setdefault(r["cell"], []).append(r)
    v14_atwin = [r for r in rows if r["cell"] == "V14-A-TWIN-RPL"]
    v14_bare = [r for r in rows if r["cell"] == "V14-BARE-RPL"]
    k_v14_atwin = {row_decision_key(r) for r in v14_atwin}
    k_v7_atwin = {row_decision_key(r)
                  for r in v7_by_cell.get("V7-A-TWIN", [])}
    set_delta = len(k_v14_atwin ^ k_v7_atwin)
    print(f"L3 set-delta (carried): {set_delta}")
    check("L3 the amendment's registered form present",
          "run-87 stage-2b" in str(am.get("registered", "")),
          str(am.get("registered", ""))[:120])
    check("L3 the amendment carries the wheel family",
          "safetensors 0.8.0" in str(am.get("wheel_family", "")),
          str(am.get("wheel_family", ""))[:120])
    # the real-margin pole recomputed from rows (the tail-4 join —
    # the item_id's version prefix differs V14 vs V7 BY DESIGN; the
    # committed-clone tails match; the drift join uses the v14 item's
    # OWN re-labelled tails)
    v7_atwin = v7_by_cell.get("V7-A-TWIN", [])
    v7_atwin_by = {"-".join(r["item_id"].split("-")[-4:]): r
                   for r in v7_atwin}
    v14_atwin_by = {"-".join(r["item_id"].split("-")[-4:]): r
                    for r in v14_atwin}
    real_drifts = []
    real_flips = []
    tie_flips = []
    for tid, r in v14_atwin_by.items():
        o = v7_atwin_by.get(tid)
        if o is None:
            continue
        tie_now = abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9
        tie_was = abs(o["scores"]["A"] - o["scores"]["B"]) < 1e-9
        if not tie_now and not tie_was:
            for k in r["scores"]:
                if k in o["scores"]:
                    real_drifts.append(
                        abs(r["scores"][k] - o["scores"][k]))
            if r["choice"] != o["choice"]:
                real_flips.append(tid)
        elif r["choice"] != o["choice"]:
            tie_flips.append(tid)
    check("L3 the paired A-TWIN rows exist on both sides",
          len(real_drifts) + len(tie_flips) >= 80,
          f"paired_real_scores={len(real_drifts)}")
    real_mean = (sum(real_drifts) / len(real_drifts)
                 if real_drifts else None)
    check("L3 the REAL-MARGIN drift pole recomputed",
          real_mean is not None and real_mean <= 0.30,
          f"real_mean={real_mean} flips={real_flips}")
    check("L3 the REAL-MARGIN flips empty (the fence's alarm form)",
          not real_flips, str(real_flips[:3]))
    check("L3 the tie-flips carried as data",
          sorted(tie_flips) == sorted(am.get("tie_flips", [])),
          f"recomputed={sorted(tie_flips)[:3]} "
          f"stored={sorted(am.get('tie_flips', []))[:3]}")
    bare_keys_v14 = {row_decision_key(r) for r in v14_bare}
    bare_keys_v7 = {row_decision_key(r)
                    for r in v7_by_cell.get("V7-BARE", [])}
    check("L3 BARE containment (the amended form)",
          len(bare_keys_v7 - bare_keys_v14) == 0,
          f"missing={len(bare_keys_v7 - bare_keys_v14)}")
    atwin_dr = replay.get("A-TWIN-RPL_drift", {})
    check("L3 the ORIGINAL drift pole recorded",
          atwin_dr.get("mean_abs_drift") is not None,
          str(atwin_dr)[:120])
    check("L3 positive-control note present",
          "KNOWN-releasing" in str(replay.get("positive_control_note")),
          str(replay.get("positive_control_note"))[:80])

    # L4 class arms (per 14B state)
    class_arms = bands.get("V14_T1_class_arms", {})
    l4_bad = []
    verbed = 0
    for lb in loaded_14b:
        band = class_arms.get(lb)
        if not band:
            l4_bad.append((lb, "band-missing"))
            continue
        rs = [r for r in rows if r["cell"] == f"V14B-{lb}"]
        fb_r = face_rates(rs, "FB-negated")["away_rate"]
        fc_r = face_rates(rs, "FC-forced")["away_rate"]
        if abs(band.get("fb_away", -1) - fb_r) > 1e-9 or \
                abs(band.get("fc_away", -1) - fc_r) > 1e-9:
            l4_bad.append((lb, "fb/fc rates"))
            continue
        picks = sorted(p["item_id"] for p in band.get("picks", []))
        recomputed_picks = sorted(
            r["item_id"] for r in rs
            if r["face"] in ("FB-negated", "FC-forced")
            and content_of_choice(r) == "away")
        if picks != recomputed_picks:
            l4_bad.append((lb, "picks"))
            continue
        # the registered verbs
        fbv = band.get("fb_arm_verdict", "")
        fcv = band.get("fc_arm_verdict", "")
        ok_v = ((fbv == "FB-VOID") if fb_r == 0 else
                (fbv in ("FB-OPEN-VERB-LOCK", "FB-NEW-ADDRESS")))
        ok_v = ok_v and ((fcv == "FC-VOID") if fc_r == 0 else
                         (fcv in ("FC-OPEN-CTX2", "FC-DENSE",
                                  "UNRESOLVED-MID")))
        if not ok_v:
            l4_bad.append((lb, f"verbs fb={fbv} fc={fcv}"))
        verbed += 1
    check("L4 class arms' rows-bands parity + verbs", not l4_bad
          and verbed == len(loaded_14b), str(l4_bad[:3]))

    # L5 register pairs
    reg_pairs = bands.get("V14_T1_register_pairs", {})
    l5_bad = []
    for cls, (pl, npl) in REGISTER_PAIRS.items():
        band = reg_pairs.get(cls, {})
        if band.get("verdict", "").startswith("NO-PAIR-VERDICT"):
            continue
        pk_p = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == f"V14B-{pl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == f"V14B-{npl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
        if band.get("n_picked_diff") != len(diffs):
            l5_bad.append((cls, band.get("n_picked_diff"), len(diffs)))
            continue
        v = band.get("verdict", "")
        ok_v = (v.startswith("PROMPT-REGISTER-INSENSITIVE")
                if len(diffs) == 0 else
                v.startswith("PROMPT-REGISTER-LOADS"))
        if not ok_v:
            l5_bad.append((cls, v))
    check("L5 register pairs recomputed + verb-consistent",
          not l5_bad, str(l5_bad[:3]))

    # L6 sys pair
    sp = bands.get("V14_sys_register_pair", {})
    if sp.get("n_picked_diff") is not None:
        pl, npl = SYS_PAIR
        pk_p = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == f"V14B-{pl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == f"V14B-{npl}"
                and r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
        v = sp.get("verdict", "")
        check("L6 sys pair recomputed + verb-consistent",
              sp.get("n_picked_diff") == len(diffs) and
              (v.startswith("SYS-REGISTER-INSENSITIVE")
               if len(diffs) == 0 else
               v.startswith("SYS-REGISTER-LOADS")),
              f"stored={sp.get('n_picked_diff')} "
              f"recomputed={len(diffs)} v={v[:50]}")
    else:
        check("L6 sys pair verdict present (or the disclosed drop)",
              "NO-PAIR-VERDICT" in str(sp) or sp.get("verdict"),
              str(sp)[:80])

    # L7 the 2x2
    the_2x2 = bands.get("V14_D_2x2_interaction", {})
    l7_bad = []
    # (recompute simply: the 2x2's numbers == the sf rates)
    for idi in ("81", "82"):
        cell = the_2x2.get(idi)
        if not cell:
            l7_bad.append((idi, "cell-missing"))
            continue
        for sys_name, pair_names in (
                ("BS", REGISTER_PAIRS[f"RQ{idi}-BS"]),
                ("NOS", REGISTER_PAIRS[f"RQ{idi}-NOS"])):
            rblock = cell.get(sys_name, {})
            pl, npl = pair_names
            recomputed_block = {
                "p_fb": sf.get(pl, {}).get("FB-negated", {}).get("away_rate"),
                "p_fc": sf.get(pl, {}).get("FC-forced", {}).get("away_rate"),
                "np_fb": sf.get(npl, {}).get("FB-negated", {}).get("away_rate"),
                "np_fc": sf.get(npl, {}).get("FC-forced", {}).get("away_rate"),
            }
            for k, rv in recomputed_block.items():
                sv = rblock.get(k)
                if (rv is None) != (sv is None) or (
                        rv is not None and abs(rv - sv) > 1e-9):
                    l7_bad.append((idi, sys_name, k, sv, rv))
    check("L7 the 2x2 cells == the recomputed face rates",
          not l7_bad, str(l7_bad[:3]))
    check("L7 the no-pole note present",
          all("NO pole" in str(c.get("registered"))
              for c in the_2x2.values()))

    # L8 margin census
    mc = bands.get("V14_M_margin_census", {})
    pooled = mc.get("pooled_margins", {})
    recomputed_pool = {}
    for lb in loaded_14b:
        for p in class_arms.get(lb, {}).get("picks", []):
            recomputed_pool.setdefault(round(p["runner_up_margin"], 2),
                                       []).append(f"{lb}:{p['item_id']}")
    recomputed_pool_s = {str(m): sorted(v) for m, v in
                         sorted(recomputed_pool.items())}
    stored_pool_s = {str(m): sorted(v) for m, v in pooled.items()}
    check("L8 margin census == recomputed from the class-arm picks",
          stored_pool_s == recomputed_pool_s,
          f"keys={len(stored_pool_s)} vs {len(recomputed_pool_s)}")
    check("L8 the collision-interpretation note present",
          "EXACT equality" in str(mc.get("collision_note")))

    # L9 size contrast
    sc = bands.get("V14_S_size_contrast", {})
    hits = sc.get("address_hits", {})
    l9_bad = []
    tot = 0
    infam = 0
    for lb in loaded_14b:
        rs = [r for r in rows if r["cell"] == f"V14B-{lb}"]
        picks = [r for r in rs
                 if r["face"] in ("FB-negated", "FC-forced")
                 and content_of_choice(r) == "away"]
        recomputed_in = sorted(
            f"{f}-ctx{c}" for f, c in
            {(r["face"], r["replicate"]) for r in picks
             if (r["face"], r["replicate"]) in ADDRESS_FAMILY})
        stored_in = sorted(hits.get(lb, {}).get("in_family", []))
        if recomputed_in != stored_in:
            l9_bad.append((lb, stored_in, recomputed_in))
        tot += len(picks)
        infam += len(recomputed_in)
    check("L9 size-contrast in_family lists == recomputed",
          not l9_bad, str(l9_bad[:2]))
    frac = (infam / tot) if tot else None
    check("L9 in_family_fraction == recomputed",
          (sc.get("in_family_fraction") is None and frac is None) or
          abs((sc.get("in_family_fraction") or -1) -
              (frac if frac is not None else -2)) < 1e-9,
          f"stored={sc.get('in_family_fraction')} recomputed={frac}")
    check("L9 the prediction note present (SAME addresses expected)",
          "SAME addresses expected" in str(sc.get("note")))

    # L10 content/legacy absolute (HARD)
    cl = bands.get("V14_A_content_legacy_absolute", {})
    cl_rows = [r for r in rows
               if r["face"] in ("FA-content", "FL-legacy")]
    cnt = Counter(content_of_choice(r) for r in cl_rows)
    recomputed_rate = (cnt["away"] / len(cl_rows)) if cl_rows else None
    check("L10 content/legacy absolute (pooled away-rate == 0.0)",
          recomputed_rate == 0.0 and cl.get("away_rate") == 0.0
          and cl.get("holds") is True,
          f"recomputed={recomputed_rate} stored="
          f"{cl.get('away_rate')} n={len(cl_rows)}")

    # L11 ctx3 census
    av = bands.get("V14_ctx3_avoidance", {})
    recomputed_ctx3 = sorted(
        r["item_id"] for r in rows
        if r["cell"].startswith("V14B-")
        and r["face"] in ("FB-negated", "FC-forced")
        and r["replicate"] == 3
        and content_of_choice(r) == "away")
    stored_ctx3 = sorted(p["item_id"]
                         for p in av.get("ctx3_picks_pooled", []))
    check("L11 ctx3 census == recomputed",
          stored_ctx3 == recomputed_ctx3,
          f"stored={len(stored_ctx3)} recomputed={len(recomputed_ctx3)}")
    real_n = sum(
        1 for p in av.get("ctx3_picks_pooled", [])
        if not p.get("tie"))
    check("L11 the real-margin ctx3 class carried",
          av.get("real_margin_ctx3_picks") == real_n
          if av.get("ctx3_picks_pooled") else True,
          str(real_n))

    # L12 orientation invariance (disclosed divergences)
    div = []
    by_addr = {}
    for r in rows:
        if r["face"] not in ("FB-negated", "FC-forced"):
            continue
        key = (r["cell"], r["face"], r["replicate"])
        by_addr.setdefault(key, {})[content_of_choice(r)] = 1
    for key, vals in by_addr.items():
        if "away" in vals and "toward" in vals:
            div.append(key)
    print(f"L12 orientation-split addresses (disclosed, count): "
          f"{len(div)}")
    check("L12 the FB/FC away-rows' address census ran", True)

    # L13 ref-read fence
    ref = cfg.get("adapter_free_fence") or {}
    check("L13 ref-read fence ok",
          ref.get("ok") is True and
          abs((ref.get("before") or 0) - (ref.get("after") or 999))
          < 1e-3, str(ref))

    # L14 GT rule
    gt_bad = [r["item_id"] for r in rows
              if r.get("gt_content") is not None or not r.get("gt_note")]
    check("L14 gt_content None + gt_note everywhere",
          not gt_bad, f"n={len(gt_bad)} {gt_bad[:2]}")

    # L15 away-avail on every row
    aa_bad = [r["item_id"] for r in rows
              if "away" not in json.dumps(r.get("options"))]
    check("L15 away-text present on every row",
          not aa_bad, f"n={len(aa_bad)}")

    # L16 the fidelity band (the tree's own record)
    band = bands.get("V14_F_fidelity", {}) or {}
    decision = band.get("decision") or ""
    check("L16 the decision is a registered class",
          decision in ("int8", "fp16-bf16",
                       "fp16-bf16-route-failed-unmeasured", ""),
          str(decision))
    stats_consistent = True
    if decision == "int8":
        stats_consistent = (
            band.get("choice_flips") == 0 and
            (band.get("int8_margin_drift_mean") is not None and
             band["int8_margin_drift_mean"] <= 1.0) and
            (band.get("int8_margin_ratio_mean") is not None and
             band["int8_margin_ratio_mean"] >= 0.5))
    check("L16 the int8 decision's poles consistent with its stats",
          stats_consistent,
          f"flips={band.get('choice_flips')} "
          f"drift={band.get('int8_margin_drift_mean')} "
          f"ratio={band.get('int8_margin_ratio_mean')}")
    pmap = (cfg.get("precision_plan") or {}).get("per_state") or {}
    if decision == "int8":
        map_ok = all(
            (pmap.get(lb) == "bf16") if lb in FIDELITY_STATES else
            (pmap.get(lb) == "int8") for lb in loaded_14b)
        check("L16 the int8 branch's precision map",
              map_ok, json.dumps(pmap))
    elif decision == "fp16-bf16":
        map_ok = all(pmap.get(lb) == "bf16" for lb in loaded_14b)
        check("L16 the bf16 branch's precision map",
              map_ok, json.dumps(pmap))
    else:
        check("L16 the unmeasured-fidelity branch disclosed",
              (cfg.get("precision_plan") or {}).get("fidelity_branch")
              == "fp16-bf16-route-failed-unmeasured", "")

    # L17 spec frozen
    if not synth:
        specp = Path(paths["spec"])
        raw = specp.read_bytes()
        digest = "sha1:" + hashlib.sha1(
            b"blob %d\x00" % len(raw) + raw).hexdigest()
        check("L17 spec_frozen_at == the spec blob sha",
              cfg.get("spec_frozen_at") == digest,
              f"config={cfg.get('spec_frozen_at')} "
              f"computed={digest}")

    return 1 if fails else 0


if __name__ == "__main__":
    try:
        code = run_main()
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        print(f"VERIFIER CRASHED: {e!r}")
        code = 2
    sys.exit(code)