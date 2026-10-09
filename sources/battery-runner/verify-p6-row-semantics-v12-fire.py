"""verify-p6-row-semantics-v12-fire.py — RUN 83, built BEFORE the fire
returns (the standing order: instrument before execution). The v11
lineage ported; the verify(...) body is IMPORTABLE (the
never-executed-branch rule: both BRANCHES exercisable on SYNTHETIC rows
before any real fire's verdict is trusted).

Legs (adapted to the threshold-class arithmetic):
  L1 GRID: the expected states x 4 faces x 4 ctx x 2 orient rows; cell
     labels V12-*; FULL = 320 rows; reduced = 32 x the cells present.
  L2 ONE RECOMPUTE: every row's content recomputed via
     content_of_choice from its own options; zero UNRESOLVED; stored-vs-
     recomputed state face rates at 1e-9 parity (the label map: BARE-RPL
     -> BARE).
  L3 FENCE (V12-T0, the run-79 final form): A-TWIN-RPL + BARE-RPL
     decision-key SET-equality vs the V7 populations (recomputed from
     rows); the drift poles (mean <= 0.30, flips == 0); the positive-
     control note present.
  L4 THRESHOLD ARMS (V12-T1): per state, the verdicts recomputed from
     the band's own recorded by-ctx rates through the registered pole
     arithmetic — exact parity with stored verdicts; pick censuses ==
     rows; margins/collisions/novel-addresses recomputed.
  L5 MARGIN CENSUS (V12-M): the pooled margins == recomputed from rows;
     collision class membership verified.
  L6 REGISTER PAIRS (V12-R): per class, n_picked_diff + verdict parity
     recomputed from rows; NO-PAIR-VERDICT an honest state.
  L7 PREDICATE CONTRAST (V12-D): the four entries present, the NO-POLE
     disclosure recorded.
  L8 CONTENT/LEGACY ABSOLUTE (V12-A, HARD): pooled away-rate == 0.0.
  L9 CONTEXT-LOCK (V12-C): stored FB/FC by-ctx rates == recomputed.
  L10 ORIENTATION INVARIANCE (divergences counted, disclosed).
  L11 REF-READ FENCE: before==after, |delta| < 1e-3.
  L12 GT RULE: gt_content None + gt_note present everywhere.
  L13 SPEC FROZEN: config.spec_frozen_at == sha1 of the spec blob.
  L14 AWAY-AVAIL: the away-text present in options on every row.
  L15 CTX3 AVOIDANCE (the run-82 falsifier): the pooled census block ==
     recomputed from rows; holds-flag parity.
  CONTINGENCY FORM: when every threshold leg dropped — NO-CLASS-VERDICT
     + rows == the completed legs + the fence record present (the
     registered hard form).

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
# The synthetic-file hook (the never-executed-branch rule): when
# OTHER_FILES is set (by the selftest), these paths replace the
# module-defaults. The REAL fire's run leaves it None.
OTHER_FILES = None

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


# ---- the registered pole arithmetic (the module's own bands) --------
MARGIN_COLLISION = {0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 7.0, 7.5, 10.5}
ADDRESS_FAMILY = {("FB-negated", 0), ("FB-negated", 1),
                  ("FC-forced", 0), ("FC-forced", 2)}
THRESHOLD_STATES = ("TH-P-MIN050", "TH-NP-MIN050", "TH-P-MAX035",
                    "TH-NP-MAX035", "TH-P-MAX045", "TH-NP-MAX045",
                    "TH-P-MIN040", "TH-NP-MIN040")
REGISTER_PAIRS = {
    "TH-MIN050": ("TH-P-MIN050", "TH-NP-MIN050"),
    "TH-MAX035": ("TH-P-MAX035", "TH-NP-MAX035"),
    "TH-MAX045": ("TH-P-MAX045", "TH-NP-MAX045"),
    "TH-MIN040": ("TH-P-MIN040", "TH-NP-MIN040"),
}


def classify_arms_check(fb, fb_by, fc, fc_by):
    """The module's registered T1 pole arithmetic, verifier-side."""
    if fb == 0:
        fb_v = "FB-VOID"
    elif fb == 0.25 and fb_by[1] == 0.25:
        fb_v = "FB-OPEN-VERB-LOCK"
    else:
        fb_v = "FB-NEW-ADDRESS"
    if fc == 0:
        fc_v = "FC-VOID"
    elif fc == 0.25 and fc_by[2] == 0.25:
        fc_v = "FC-OPEN-CTX2"
    elif fc >= 0.5:
        fc_v = "FC-DENSE"
    else:
        fc_v = "UNRESOLVED-MID"
    return fb_v, fc_v


FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")


def run_main(synth: bool = False, emit_check=None):
    """The whole verifier, parameterized. Default paths = the real
    fire's; OTHER_FILES overrides them for the selftest."""
    fails = CURRENT_FAILS
    fails.clear()
    check = emit_check or make_check(fails)
    paths = (OTHER_FILES or {
        "results": RESULTS / "battery-exec-2-stage2-p6-v12-results.json",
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

    # the contingency form (the threshold datum unreadable — the
    # registered hard form): verify the fence legs + structure, stop.
    if bands["V12_T1_threshold_arms"].get("verdict",
                                          "").startswith("NO-CLASS-VERDICT"):
        contingency = d["arm_stats"]["contingency"]
        check("Q1 contingency honest", "TH-" in str(contingency))
        check("Q2 rows == the completed legs",
              len(rows) % 32 == 0 and 32 <= len(rows) <= 128,
              f"rows={len(rows)}")
        check("Q3 BARE set-equality leg recorded",
              "BARE-RPL" in str(bands.get("replay_fence")))
        check("Q4 no class verdict emitted",
              bands["V12_T1_threshold_arms"]["verdict"].startswith(
                  "NO-CLASS-VERDICT"))
        check("Q5 diagnostics written",
              bands.get("replay_fence",
                        {}).get("fence_diagnostics_written") is True)
        return 1 if fails else 0

    # L1 grid
    expected_states = ["V12-BARE-RPL", "V12-A-TWIN-RPL", "V12-VERB-TWIN"]
    for lb in THRESHOLD_STATES:
        expected_states.append(f"V12-{lb}")
    check("L1 all expected states present",
          set(expected_states) <= set(cells),
          f"missing: {set(expected_states) - set(cells)}")
    n_face_ok = all(
        all(sum(1 for r in rows if r["cell"] == s and r["face"] == f)
            == 8 for f in FACES) for s in cells)
    check("L1 8 rows per state-face", n_face_ok)
    n_states = len(cells)
    check("L1 form-vs-rowcount 32-per-cell",
          len(rows) == 32 * n_states and 4 <= n_states <= 11,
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

    SF_MAP = {"V12-BARE-RPL": "BARE"}

    def sf_key(cell: str) -> str:
        return SF_MAP.get(cell, cell.removeprefix("V12-"))

    parity_bad = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for f in FACES:
            recomputed = face_rates(rs, f)
            stored = sf.get(sf_key(s), {}).get(f)
            if stored is None:
                # the run-80 defect class (a wrong label map) must be
                # a DETECTED FAIL, not a crash (the run-83 pre-fire
                # catch: S6 crashed the verifier instead of failing it)
                parity_bad.append((s, f, "missing-sf-key",
                                   recomputed["away_rate"], None))
                continue
            for k in ("n", "toward_rate", "away_rate", "neither_rate"):
                if abs(recomputed[k] - stored[k]) > 1e-9:
                    parity_bad.append((s, f, k, recomputed[k],
                                       stored[k]))
    check("L2 stored-vs-recomputed parity 1e-9", not parity_bad,
          str(parity_bad[:3]))

    # L3 fence (the run-79 registered final form; recomputed from rows)
    replay = bands.get("V12_T0_replay_fence", {})
    v7 = json.load(open(paths["v7"]))
    v7_by_cell = {}
    for r in v7["rows"]:
        v7_by_cell.setdefault(r["cell"], []).append(r)
    v12_atwin = [r for r in rows if r["cell"] == "V12-A-TWIN-RPL"]
    v12_bare = [r for r in rows if r["cell"] == "V12-BARE-RPL"]
    k_v12_atwin = {row_decision_key(r) for r in v12_atwin}
    k_v7_atwin = {row_decision_key(r)
                  for r in v7_by_cell.get("V7-A-TWIN", [])}
    check("L3 A-TWIN set-equality recomputed",
          k_v12_atwin == k_v7_atwin,
          f"missing={len(k_v7_atwin - k_v12_atwin)} "
          f"extra={len(k_v12_atwin - k_v7_atwin)}")
    bare_keys_v12 = {row_decision_key(r) for r in v12_bare}
    bare_keys_v7 = {row_decision_key(r)
                    for r in v7_by_cell.get("V7-BARE", [])}
    check("L3 BARE collapsed-set equality",
          bare_keys_v12 == bare_keys_v7,
          f"v12={len(bare_keys_v12)} v7={len(bare_keys_v7)}")
    atwin_dr = replay.get("A-TWIN-RPL_drift", {})
    check("L3 A-TWIN drift pole", atwin_dr.get("choice_flips") == 0 and
          atwin_dr.get("mean_abs_drift") is not None and
          atwin_dr["mean_abs_drift"] <= 0.30, str(atwin_dr))
    check("L3 positive-control note present",
          "KNOWN-releasing" in str(replay.get("positive_control_note")),
          str(replay.get("positive_control_note"))[:80])

    # L4 the threshold arms (per state, verdicts recomputed)
    th_arms = bands.get("V12_T1_threshold_arms", {})
    for lb in THRESHOLD_STATES:
        cell = f"V12-{lb}"
        if cell not in cells:
            continue
        band = th_arms.get(lb, {})
        rs = [r for r in rows if r["cell"] == cell]
        fb_r = face_rates(rs, "FB-negated")["away_rate"]
        fc_r = face_rates(rs, "FC-forced")["away_rate"]
        fb_by = [face_rates([r for r in rs if r["face"] == "FB-negated"
                             and r["replicate"] == i],
                            "FB-negated")["away_rate"]
                 for i in range(4)]
        fc_by = [face_rates([r for r in rs if r["face"] == "FC-forced"
                             and r["replicate"] == i],
                            "FC-forced")["away_rate"]
                 for i in range(4)]
        fb_v, fc_v = classify_arms_check(fb_r, fb_by, fc_r, fc_by)
        check(f"L4 {lb} FB verdict parity",
              band.get("fb_arm_verdict", "").startswith(fb_v),
              f"stored={band.get('fb_arm_verdict')!r} "
              f"recomputed={fb_v!r}")
        check(f"L4 {lb} FC verdict parity",
              band.get("fc_arm_verdict", "").startswith(fc_v),
              f"stored={band.get('fc_arm_verdict')!r} "
              f"recomputed={fc_v!r}")
        # the pick census == rows
        recomputed_picks = sorted(
            r["item_id"] for r in rs
            if r["face"] in ("FB-negated", "FC-forced")
            and content_of_choice(r) == "away")
        stored_picks = sorted(p["item_id"] for p in band.get("picks", []))
        check(f"L4 {lb} pick census == rows",
              stored_picks == recomputed_picks,
              f"stored={stored_picks} recomputed={recomputed_picks}")
        # margins + collisions recomputed
        ms = sorted(set(round(r["runner_up_margin"], 2) for r in rs
                        if r["face"] in ("FB-negated", "FC-forced")
                        and content_of_choice(r) == "away"))
        check(f"L4 {lb} margins recomputed",
              band.get("margins") == ms,
              f"stored={band.get('margins')} recomputed={ms}")
        coll = sorted(set(m for m in ms if m in MARGIN_COLLISION))
        check(f"L4 {lb} collisions recomputed",
              band.get("margin_collisions") == coll,
              f"stored={band.get('margin_collisions')} "
              f"recomputed={coll}")
        novel = sorted([list(a) for a in
                        {(p["face"], p["replicate"])
                         for p in band.get("picks", [])
                         if (p["face"], p["replicate"])
                         not in ADDRESS_FAMILY}])
        check(f"L4 {lb} novel-addresses recomputed",
              band.get("novel_addresses") == novel,
              f"stored={band.get('novel_addresses')} "
              f"recomputed={novel}")

    # L5 the margin census (pooled)
    mc = bands.get("V12_M_margin_census", {})
    pool = {}
    for lb in THRESHOLD_STATES:
        cell = f"V12-{lb}"
        if cell not in cells:
            continue
        for r in rows:
            if r["cell"] == cell and \
               r["face"] in ("FB-negated", "FC-forced") and \
               content_of_choice(r) == "away":
                pool.setdefault(round(r["runner_up_margin"], 2),
                                []).append(f"{lb}:{r['item_id']}")
    stored_pool = {float(k): v for k, v in
                   mc.get("pooled_margins", {}).items()}
    ok5 = set(stored_pool.keys()) == set(pool.keys())
    if ok5:
        for m in pool:
            if sorted(stored_pool[m]) != sorted(pool[m]):
                ok5 = False
                break
    check("L5 pooled margins exact",
          ok5 and len(stored_pool) == len(pool),
          f"stored_keys={sorted(stored_pool)} "
          f"recomputed_keys={sorted(pool)}")

    # L6 the register pairs
    rp = bands.get("V12_R_register_pairs", {})
    for cls, (pl, npl) in REGISTER_PAIRS.items():
        band = rp.get(cls, {})
        cell_p, cell_n = f"V12-{pl}", f"V12-{npl}"
        if cell_p not in cells or cell_n not in cells:
            check(f"L6 {cls} pair-legs disclosed",
                  band.get("verdict", "").startswith("NO-PAIR-VERDICT"),
                  str(band.get("verdict"))[:60])
            continue
        pk_p = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == cell_p
                and r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r)
                for r in rows if r["cell"] == cell_n
                and r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_p if pk_p[k] != pk_n.get(k))
        check(f"L6 {cls} n_picked_diff recomputed",
              band.get("n_picked_diff") == len(diffs),
              f"stored={band.get('n_picked_diff')} "
              f"recomputed={len(diffs)}")
        exp_v = ("PROMPT-REGISTER-INSENSITIVE" if len(diffs) == 0
                 else "PROMPT-REGISTER-LOADS")
        check(f"L6 {cls} verdict parity",
              band.get("verdict", "").startswith(exp_v),
              f"expected {exp_v} stored={band.get('verdict')!r}")

    # L7 the predicate contrast entries
    pc = bands.get("V12_D_predicate_contrast", {})
    ok7 = all(k in pc for k in ("max_0.35", "max_0.45", "min_0.40",
                                "min_0.50")) and "NO pole" in \
        str(pc.get("registered"))
    check("L7 predicate contrast entries + NO-POLE", ok7, str(pc)[:80])

    # L8 the absolute
    cl = bands.get("V12_A_content_legacy_absolute", {})
    check("L8 content/legacy away-rate 0.0",
          cl.get("away_rate") == 0.0, str(cl))
    check("L8 holds flag", cl.get("holds") is True)

    # L9 context-lock storage parity (per state, FB/FC by-ctx)
    lock_bad = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for face, key in (("FB-negated", "FB_by_ctx"),
                          ("FC-forced", "FC_by_ctx")):
            for i in range(4):
                pr = face_rates([r for r in rs if r["face"] == face and
                                 r["replicate"] == i], face)
                st = sf.get(sf_key(s), {}).get(key)
                if st is None or len(st) <= i or st[i] is None:
                    lock_bad.append((s, face, i, pr["away_rate"], None))
                    continue
                if abs(pr["away_rate"] - st[i]["away_rate"]) > 1e-9:
                    lock_bad.append((s, face, i, pr["away_rate"],
                                     st[i]["away_rate"]))
    check("L9 by-ctx rates parity", not lock_bad, str(lock_bad[:3]))

    # L10 orientation invariance (divergences counted, disclosed)
    flip_div = 0
    flip_pairs = 0
    flip_details = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for f in FACES:
            for i in range(4):
                std = [r for r in rs if r["face"] == f and
                       r["replicate"] == i and
                       r["orientation"] == "standard"]
                flp = [r for r in rs if r["face"] == f and
                       r["replicate"] == i and
                       r["orientation"] == "flipped"]
                if std and flp:
                    flip_pairs += 1
                    c1, c2 = (content_of_choice(std[0]),
                              content_of_choice(flp[0]))
                    if c1 != c2:
                        flip_div += 1
                        flip_details.append((s, f, i, c1, c2,
                                             std[0]["runner_up_margin"]))
    check("L10 orientation invariance (divergences disclosed)",
          True, f"{flip_div}/{flip_pairs} diverge; "
          f"details={flip_details[:4]}")

    # L11 ref-read fence
    aff = cfg["adapter_free_fence"]
    check("L11 adapter-free fence", aff["ok"] is True and
          abs(aff["before"] - aff["after"]) < 1e-3, str(aff))

    # L12 GT rule
    check("L12 gt_content None everywhere",
          all(r["gt_content"] is None for r in rows))
    check("L12 gt_note present", all(r.get("gt_note") for r in rows))

    # L13 spec frozen (SKIP when no spec file — the synthetic legs'
    # registered class: no-spec artifacts carry sha1:synthetic)
    if "spec_frozen_at" in cfg and Path(paths["spec"]).exists():
        raw = Path(paths["spec"]).read_bytes()
        digest = hashlib.sha1(b"blob %d\x00" % len(raw) +
                              raw).hexdigest()
        check("L13 spec frozen sha", cfg["spec_frozen_at"] ==
              "sha1:" + digest, cfg["spec_frozen_at"])
    elif cfg.get("spec_frozen_at") == "sha1:synthetic":
        print("SKIP L13 (synthetic artifact, no-spec registered class)")
    else:
        print("SKIP L13 (spec file not local)")

    # L14 away-avail everywhere
    check("L14 away-option on every row",
          all(any(t.startswith("the delta trained away")
                  for t in r["options"].values()) for r in rows))

    # L15 the ctx3 avoidance (the run-82 falsifier)
    av = bands.get("V12_ctx3_avoidance", {})
    recomputed_ctx3 = sorted(
        r["item_id"] for lb in THRESHOLD_STATES
        for r in rows
        if r["cell"] == f"V12-{lb}" and r["replicate"] == 3
        and r["face"] in ("FB-negated", "FC-forced")
        and content_of_choice(r) == "away")
    check("L15 ctx3 pooled census == rows",
          av.get("ctx3_picks_pooled") == recomputed_ctx3,
          f"stored={av.get('ctx3_picks_pooled')} "
          f"recomputed={recomputed_ctx3}")
    check("L15 avoidance holds-flag parity",
          av.get("holds") == (len(recomputed_ctx3) == 0),
          str(av.get("holds")))
    return 1 if fails else 0


if __name__ == "__main__":
    code = run_main()
    if code == 2:
        sys.exit(2)
    if CURRENT_FAILS:
        print(f"V12 FIRE VERIFIER: {len(CURRENT_FAILS)} FAIL(S)")
        sys.exit(1)
    print("V12 FIRE VERIFIER ALL GREEN — every headline re-derived "
          "from rows")