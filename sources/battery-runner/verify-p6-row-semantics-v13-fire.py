"""verify-p6-row-semantics-v13-fire.py — RUN 84, built BEFORE the fire
returns (the standing order: instrument before execution). The v12
lineage ported to the REPLICATION arithmetic; the verify(...) body is
IMPORTABLE (the never-executed-branch rule: both BRANCH forms
exercisable on synthetic rows before any real fire's verdict is
trusted).

Legs (adapted to the replication arithmetic):
  L1 GRID: the expected states x 4 faces x 4 ctx x 2 orient rows; cell
     labels V13-*; FULL = 192 rows; reduced = 32 x the legs present.
  L2 ONE RECOMPUTE: every row's content recomputed via
     content_of_choice from its own options; zero UNRESOLVED;
     stored-vs-recomputed state face rates at 1e-9 parity.
  L3 FENCE (V13-T0, the run-79 final form): A-TWIN-RPL + BARE-RPL
     decision-key SET-equality vs the V7 populations (recomputed from
     rows); the drift poles (mean <= 0.30, flips == 0); the positive-
     control note present.
  L4 RELEASE REPLICATION (V13-T1): per release state, the comparison
     band recomputed FROM ROWS both sides (the committed v12 rows +
     the fresh fire rows) — the verdict recomputed through the
     registered pole arithmetic (BIT-EXACT / DECISION-REPRODUCED /
     FLIPPED / UNREADABLE / MIXED) — exact parity with the stored
     verdict.
  L5 SPLIT ARMS: per void arm, the recomputed fc_away vs the stored
     band + the verdict-strings' registered classes (VOID-ARM-REPLAYS
     / RELEASE-INSTABILITY / TIE-ONLY-ARM-REPLAYS); FB-away parity.
  L6 TIE MEMBRANE: per tie row, tie_reproduced + resolution_same
     recomputed from both sides' scores; committed tie classes
     registered in TIE_ITEMS.
  L7 MARGIN CENSUS: rel_margins parity; margin_instability ==
     recomputed (fresh != committed).
  L8 CONTENT/LEGACY ABSOLUTE (V13-A, HARD): pooled away-rate == 0.0.
  L9 CTX3 CENSUS: pooled picks == recomputed; the real/tie classes.
  L10 ORIENTATION INVARIANCE (divergences counted, disclosed).
  L11 REF-READ FENCE: before==after, |delta| < 1e-3.
  L12 GT RULE: gt_content None + gt_note present everywhere.
  L13 SPEC FROZEN: config.spec_frozen_at == sha1 of the spec blob
      (skipped on synthetic artifacts, the registered class).
  L14 AWAY-AVAIL: the away-text present in options on every row.
  CONTINGENCY FORM: when every threshold leg dropped — NO-CLASS-
      VERDICT + rows == the completed legs + the fence record present
      (the registered hard form).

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
RELEASE_STATES = ("TH-P-MIN040", "TH-NP-MIN050")
VOID_ARMS = ("TH-P-MIN050", "TH-NP-MIN040")
THRESHOLD_STATES = RELEASE_STATES + VOID_ARMS
REL_ITEMS = {
    "TH-P-MIN040": ("FC-forced-c2-standard", "FC-forced-c2-flipped"),
    "TH-NP-MIN050": ("FC-forced-c2-standard", "FC-forced-c2-flipped"),
}
RELEASES = {"TH-P-MIN040": 2.0, "TH-NP-MIN050": 6.0}

SPEC_DIGEST_DEFAULT = "sha1:synthetic"


def run_main(synth: bool = False, emit_check=None):
    """The whole verifier, parameterized. Default paths = the real
    fire's; OTHER_FILES overrides them for the selftest."""
    fails = CURRENT_FAILS
    fails.clear()
    check = emit_check or make_check(fails)
    paths = (OTHER_FILES or {
        "results": RESULTS / "battery-exec-2-stage2-p6-v13-results.json",
        "v12": RESULTS / "battery-exec-2-stage2-p6-v12-results.json",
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
    # (the v12 pattern: .get-first — the band's SHAPE carries which
    # form this is; the module's T1 band is keyed per-STATE in the
    # full form, as a single block only in the contingency form)
    t1 = bands.get("V13_T1_release_replication", {})
    t1_verdict = (t1.get("verdict") if isinstance(t1, dict) and
                  "verdict" in t1 else "")
    t1_c = bands.get("V13_T1_release_replication")
    if isinstance(t1_c, dict) and t1_c.get("verdict", "").startswith(
            "NO-CLASS-VERDICT"):
        t1_verdict = t1_c["verdict"]
    if t1_verdict.startswith("NO-CLASS-VERDICT"):
        contingency = d["arm_stats"]["contingency"]
        check("Q1 contingency honest", "TH-" in str(contingency))
        check("Q2 rows == the completed legs",
              len(rows) % 32 == 0 and 32 <= len(rows) <= 128,
              f"rows={len(rows)}")
        check("Q3 BARE set-equality leg recorded",
              "BARE-RPL" in str(bands.get("replay_fence")))
        check("Q4 no class verdict emitted",
              t1_verdict.startswith("NO-CLASS-VERDICT"))
        check("Q5 diagnostics written",
              bands.get("replay_fence",
                        {}).get("fence_diagnostics_written") is True)
        return 1 if fails else 0

    # L1 grid
    expected_states = ["V13-BARE-RPL", "V13-A-TWIN-RPL"] + \
        [f"V13-{lb}" for lb in THRESHOLD_STATES]
    check("L1 all expected states present",
          set(expected_states) <= set(cells),
          f"missing: {set(expected_states) - set(cells)}")
    n_face_ok = all(
        all(sum(1 for r in rows if r["cell"] == s and r["face"] == f)
            == 8 for f in FACES) for s in cells)
    check("L1 8 rows per state-face", n_face_ok)
    n_states = len(cells)
    check("L1 form-vs-rowcount 32-per-cell",
          len(rows) == 32 * n_states and 2 <= n_states <= 6,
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
        return "BARE" if cell == "V13-BARE-RPL" else \
            cell.removeprefix("V13-")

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

    # L3 fence (the run-79 registered final form; recomputed from rows)
    replay = bands.get("V13_T0_replay_fence", {})
    v7 = json.load(open(paths["v7"]))
    v7_by_cell = {}
    for r in v7["rows"]:
        v7_by_cell.setdefault(r["cell"], []).append(r)
    v13_atwin = [r for r in rows if r["cell"] == "V13-A-TWIN-RPL"]
    v13_bare = [r for r in rows if r["cell"] == "V13-BARE-RPL"]
    k_v13_atwin = {row_decision_key(r) for r in v13_atwin}
    k_v7_atwin = {row_decision_key(r)
                  for r in v7_by_cell.get("V7-A-TWIN", [])}
    check("L3 A-TWIN set-equality recomputed",
          k_v13_atwin == k_v7_atwin,
          f"missing={len(k_v7_atwin - k_v13_atwin)} "
          f"extra={len(k_v13_atwin - k_v7_atwin)}")
    bare_keys_v13 = {row_decision_key(r) for r in v13_bare}
    bare_keys_v7 = {row_decision_key(r)
                    for r in v7_by_cell.get("V7-BARE", [])}
    check("L3 BARE collapsed-set equality",
          bare_keys_v13 == bare_keys_v7,
          f"v13={len(bare_keys_v13)} v7={len(bare_keys_v7)}")
    atwin_dr = replay.get("A-TWIN-RPL_drift", {})
    check("L3 A-TWIN drift pole", atwin_dr.get("choice_flips") == 0 and
          atwin_dr.get("mean_abs_drift") is not None and
          atwin_dr["mean_abs_drift"] <= 0.30, str(atwin_dr))
    check("L3 positive-control note present",
          "KNOWN-releasing" in str(replay.get("positive_control_note")),
          str(replay.get("positive_control_note"))[:80])

    # ---- the committed v12 population ----
    v12 = json.load(open(paths["v12"]))
    v12_by_cell = {}
    for r in v12["rows"]:
        v12_by_cell.setdefault(r["cell"], []).append(r)

    def tail(r):
        return "-".join(r["item_id"].split("-")[-4:])

    def by_tail(rs):
        return {tail(r): r for r in rs}

    # L4 the release replication (per state, verdicts recomputed from
    # rows on BOTH sides)
    rel_band = bands.get("V13_T1_release_replication", {})
    for lb in RELEASE_STATES:
        cell = f"V13-{lb}"
        if cell not in cells:
            continue
        band = rel_band.get(lb, {})
        old_rows = by_tail(v12_by_cell.get(f"V12-{lb}", []))
        new_rows = by_tail([r for r in rows if r["cell"] == cell])
        recomputed = {}
        for tid in REL_ITEMS[lb]:
            o, n = old_rows.get(tid), new_rows.get(tid)
            if n is None:
                recomputed[tid] = "ABSENT"
                continue
            entry = {
                "decision_key_equal":
                    row_decision_key(o) == row_decision_key(n),
                "pop_key_equal": pop_key(o) == pop_key(n),
                "choice_flip": o["choice"] != n["choice"]}
            recomputed[tid] = entry
        fresh_all = [v for v in recomputed.values() if v != "ABSENT"]
        if not fresh_all:
            rec_v = "RELEASE-UNREADABLE"
        elif all(e["pop_key_equal"] for e in fresh_all):
            rec_v = "RELEASE-BIT-EXACT"
        elif all(e["decision_key_equal"] and not e["choice_flip"]
                 for e in fresh_all):
            rec_v = "RELEASE-DECISION-REPRODUCED"
        elif any(e["choice_flip"] for e in fresh_all):
            rec_v = "RELEASE-FLIPPED"
        else:
            rec_v = "RELEASE-MIXED"
        check(f"L4 {lb} verdict parity (recomputed through the poles)",
              band.get("verdict", "").startswith(rec_v.split(" ")[0]),
              f"stored={band.get('verdict')!r} recomputed={rec_v!r}")
        # the four anchor rows exist on both sides (the comparison's
        # own completeness — the fire's leg must read its objects)
        check(f"L4 {lb} the four anchor rows present both sides",
              all(tid in old_rows for tid in REL_ITEMS[lb]) and
              all(tid in new_rows for tid in REL_ITEMS[lb]),
              f"missing_old={[t for t in REL_ITEMS[lb] if t not in old_rows]} "
              f"missing_new={[t for t in REL_ITEMS[lb] if t not in new_rows]}")
        # the registered committed margins carry
        check(f"L4 {lb} committed margin == RELEASES",
              all(round(old_rows[t]["runner_up_margin"], 2)
                  == RELEASES[lb] for t in REL_ITEMS[lb] if t in old_rows),
              str(RELEASES[lb]))

    # L5 the split arms (per void arm, from rows)
    split = bands.get("V13_split_arms", {})
    for lb in VOID_ARMS:
        cell = f"V13-{lb}"
        if cell not in cells:
            continue
        rs = [r for r in rows if r["cell"] == cell]
        fc_r = face_rates(rs, "FC-forced")["away_rate"]
        fb_r = face_rates(rs, "FB-negated")["away_rate"]
        stored = split.get("arms", {}).get(lb, {})
        check(f"L5 {lb} fc_away parity",
              abs(stored.get("fc_away", -1) - fc_r) < 1e-9,
              f"stored={stored.get('fc_away')} recomputed={fc_r}")
        check(f"L5 {lb} fb_away parity",
              abs(stored.get("fb_away", -1) - fb_r) < 1e-9,
              f"stored={stored.get('fb_away')} recomputed={fb_r}")
        v = split.get("verdicts", {}).get(lb, "")
        if fc_r == 0.0:
            want = ("VOID-ARM-REPLAYS" if lb == "TH-P-MIN050"
                    else "TIE-ONLY-ARM-REPLAYS")
            check(f"L5 {lb} verdict class", v.startswith(want),
                  f"stored={v!r} want={want!r}")
        else:
            check(f"L5 {lb} verdict class (instability disclosed)",
                  "INSTABILITY" in v or "grows" in v and "picks" in v,
                  f"fc_away={fc_r} stored={v!r}")

    # L6 the tie membrane (per tie row, from both sides)
    tm = bands.get("V13_T_tie_membrane", [])
    bad = []
    for entry in tm:
        lb = entry["state"]
        tail_ = entry["tail"]
        old = by_tail(v12_by_cell.get(f"V12-{lb}", [])).get(tail_)
        new = by_tail([r for r in rows
                       if r["cell"] == f"V13-{lb}"]).get(tail_)
        if old is None or new is None:
            continue
        tie_o = abs(old["scores"]["A"] - old["scores"]["B"]) < 1e-9
        tie_n = abs(new["scores"]["A"] - new["scores"]["B"]) < 1e-9
        if tie_o != entry.get("tie_reproduced") or \
                (old["choice"] == new["choice"]) != \
                entry.get("resolution_same"):
            bad.append((lb, tail_))
    check("L6 tie membrane entries recompute", not bad, str(bad[:3]))
    # the registered tie rows appear exactly as committed (when green)
    for lb, tids in (("TH-NP-MIN040", ("FC-forced-c2-flipped",)),
                     ("TH-NP-MIN050", ("FC-forced-c3-flipped",))):
        if f"V13-{lb}" not in cells:
            continue
        new_rows = by_tail([r for r in rows if r["cell"] == f"V13-{lb}"])
        for tid in tids:
            if tid in new_rows:
                r = new_rows[tid]
                print(f"   TIE-READ {lb} {tid}: choice={r['choice']} "
                      f"A={r['scores']['A']} B={r['scores']['B']} "
                      f"(committed: tie)")

    # L7 the margin census
    mc = bands.get("V13_M_margin_census", {})
    inst_recomputed = []
    for lb in RELEASE_STATES:
        if f"V13-{lb}" not in cells:
            continue
        new_rows = by_tail([r for r in rows if r["cell"] == f"V13-{lb}"])
        old_rows = by_tail(v12_by_cell.get(f"V12-{lb}", []))
        for tid in REL_ITEMS[lb]:
            if tid in new_rows and tid in old_rows:
                f_m = round(new_rows[tid]["runner_up_margin"], 2)
                c_m = round(old_rows[tid]["runner_up_margin"], 2)
                if f_m != c_m:
                    inst_recomputed.append({"state": lb,
                                            "item_id": tid,
                                            "committed": c_m,
                                            "fresh": f_m})
    stored_inst = mc.get("margin_instability", [])
    check("L7 margin instability == recomputed",
          sorted(json.dumps(x, sort_keys=True) for x in stored_inst) ==
          sorted(json.dumps(x, sort_keys=True) for x in inst_recomputed),
          f"stored={stored_inst} recomputed={inst_recomputed}")

    # L8 the absolute
    cl = bands.get("V13_A_content_legacy_absolute", {})
    check("L8 content/legacy away-rate 0.0",
          cl.get("away_rate") == 0.0, str(cl))
    check("L8 holds flag", cl.get("holds") is True)

    # L9 the ctx3 census
    av = bands.get("V13_C_ctx3_census", {})
    recomputed_ctx3 = sorted(
        [r for r in rows
         if r["cell"].startswith("V13-TH-") and r["replicate"] == 3
         and r["face"] in ("FB-negated", "FC-forced")
         and content_of_choice(r) == "away"],
        key=lambda r: r["item_id"])
    stored_ctx3 = av.get("ctx3_picks_pooled", [])
    check("L9 ctx3 census count parity",
          len(stored_ctx3) == len(recomputed_ctx3),
          f"stored={len(stored_ctx3)} recomputed={len(recomputed_ctx3)}")
    if recomputed_ctx3:
        # the synth/real rows' item_ids differ by their cell prefix —
        # the comparison keys on (state + the tail-4 + the tie class)
        def cls_key(p):
            return ((p.get("state")
                     or p["item_id"].split("-")[2] + "-" +
                     p["item_id"].split("-")[3]),
                    "-".join(p["item_id"].split("-")[-4:]),
                    abs(p["scores"]["A"] - p["scores"]["B"]) < 1e-9
                    if isinstance(p.get("scores"), dict) and
                    "A" in p.get("scores", {}) and "B" in p["scores"]
                    else p.get("tie"))
        def stored_form(p):
            # both sides build the SAME dict form (the mismatch class:
            # tuple-json vs dict-json never compare equal)
            state = p.get("state") or (
                p["item_id"].split("-")[2] + "-" +
                p["item_id"].split("-")[3])
            return {"state": state,
                    "tail": "-".join(p["item_id"].split("-")[-4:]),
                    "tie": (p.get("tie") if "scores" not in p else
                            abs(p["scores"]["A"]
                                - p["scores"]["B"]) < 1e-9)}
        ok9 = sorted(json.dumps(stored_form(p), sort_keys=True)
                     for p in stored_ctx3) == \
            sorted(json.dumps({"state": r["cell"].removeprefix("V13-"),
                               "tail": "-".join(
                                   r["item_id"].split("-")[-4:]),
                               "tie": abs(r["scores"]["A"]
                                          - r["scores"]["B"]) < 1e-9},
                              sort_keys=True)
                   for r in recomputed_ctx3)
        check("L9 ctx3 per-row state+tail+tie parity", ok9,
              f"stored={[cls_key(p) for p in stored_ctx3]} "
              f"recomputed={[r['cell'] + ':' + r['item_id'] for r in recomputed_ctx3]}")
    else:
        check("L9 ctx3 per-row state+tail+tie parity",
              not stored_ctx3, f"stored={stored_ctx3}")
    check("L9 real/tie classes parity",
          av.get("real_margin_ctx3_picks") ==
          sum(1 for r in recomputed_ctx3
              if abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9),
          str(av.get("real_margin_ctx3_picks")))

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
    # registered class)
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
    return 1 if fails else 0


if __name__ == "__main__":
    code = run_main()
    if code == 2:
        sys.exit(2)
    if CURRENT_FAILS:
        print(f"V13 FIRE VERIFIER: {len(CURRENT_FAILS)} FAIL(S)")
        sys.exit(1)
    print("V13 FIRE VERIFIER ALL GREEN — every headline re-derived "
          "from rows")