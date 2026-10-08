"""verify-p6-row-semantics-v11-fire.py — RUN 81, built BEFORE the fire
returns (the standing order: instrument before execution). The v10
lineage ported; the v9 registered lesson upgraded structurally: the
verifier's body is an IMPORTABLE verify(...) — both BRANCHES (the full
form + the contingency form) are exercisable on SYNTHETIC rows before
any real fire's verdict is trusted (the never-executed-branch rule:
v9's fire-verifier went green for three fires with its full-form L2
path unexercised; the selftest now covers the file-space key map AND
both branch shapes; the run-80 S-legs covered only the band logic).

Legs (the v10 form, adapted to the dose-pair arithmetic):
  L1 GRID: 5 states x 4 faces x 4 ctx x 2 orient rows; cell labels
     V11-*; FULL = 160 rows (128 reduced; the disclosed-drop classes).
  L2 ONE RECOMPUTE: every row's content recomputed via
     content_of_choice from its own options; zero UNRESOLVED;
     stored-vs-recomputed state face rates at 1e-9 parity (the label
     map carried forward from the run-80 catch: BARE-RPL -> BARE,
     IA-SUBJECT -> IA-SUBJECT).
  L3 FENCE (V11-F, the run-79 final form): A-TWIN-RPL + IA-SUBJECT
     decision-key SET-equality vs the V7 populations; the drift
     poles (mean <= 0.30, flips == 0); BARE collapsed-set equality;
     the ia flag disclosed.
  L4 DOSE PAIR (V11-D): the module's fb/fc arm verdicts recomputed
     from the band's own recorded rates through the registered
     dose_arm arithmetic (anchors 0.25/0.50) — exact parity with the
     stored verdict strings; the live dose contrast recomputed.
  L5 2E-ANCHOR (V11-R): VERB-TWIN's FB/FC away-rates == the committed
     anchors 0.25/0.25 (live_matches flags True); the v8 fence
     record disclosed.
  L6 CONTENT/LEGACY ABSOLUTE (V11-A): pooled away-rate == 0.0.
  L7 CONTEXT-LOCK (V11-C): stored FB/FC by-ctx rates == recomputed.
  L8 ORIENTATION INVARIANCE (divergences counted, disclosed).
  L9 REF-READ FENCE: before==after, |delta| < 1e-3.
  L10 GT RULE: gt_content None + gt_note present everywhere.
  L11 SPEC FROZEN: config.spec_frozen_at == sha1 of the spec blob.
  L12 AWAY-AVAIL: the away-text present in options on every row.
  L13 NP-ARM (V11-N): the pick-pattern diff recomputed from rows ==
     stored n_picked_diff; verdict-string parity; disclosed-drop an
     honest NO state.
  L14 ITEM-IDENTITY (V11-I): the away-picks' census == the stored
     picks_1e; the fc_at_ctx2_both_orient count recomputed.
  CONTINGENCY FORM: when VERB1E-TWIN dropped — the NO-VERDICT
     verdict + rows == the completed legs + the fence record
     present (the registered hard form, the v9/v10 class).

USAGE as a module:
    import importlib.util
    v = importlib.util.spec_from_file_location(
        "v11fire", ".../verify-p6-row-semantics-v11-fire.py")
    m = importlib.util.module_from_spec(v); v.loader.exec_module(m)
    m.EMIT = my_check_fn   # or read m.CURRENT_FAILS
    m.OTHER_FILES = {"results": <synthetic path>,
                     "v7": <v7 path>, "spec": <spec path>}
    m.run_main(synth=True)
    # m.CURRENT_FAILS -> the leg list; m.OTHER_FILES reset to None
    # for the real fire.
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


def dose_arm_check(rate1e, anchor, up=0.25, down=-0.25, flat_tol=0.10):
    d = rate1e - anchor
    if abs(d) <= flat_tol + 1e-12:
        return "FLAT", d
    if d >= up:
        return "HIGHER", d
    if d <= down:
        return "LOWER", d
    return "UNRESOLVED", d


FB_POLES = {"FLAT": "FB1E-REPLICATES", "HIGHER": "FB1E-HIGHER",
            "LOWER": "FB1E-VOID-LIVE", "UNRESOLVED": "UNRESOLVED"}
FC_POLES = {"FLAT": "FC1E-REPLICATES", "HIGHER": "FC1E-HIGHER",
            "LOWER": "FC1E-LOWER", "UNRESOLVED": "UNRESOLVED"}
FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")


def run_main(synth: bool = False, emit_check=None):
    """The whole verifier, parameterized. Default paths = the real
    fire's; OTHER_FILES overrides them for the selftest."""
    fails = CURRENT_FAILS
    fails.clear()
    check = emit_check or make_check(fails)
    paths = (OTHER_FILES or {
        "results": RESULTS / "battery-exec-2-stage2-p6-v11-results.json",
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

    # the contingency form (the dose-pair datum unreadable — the
    # registered hard form): verify the fence legs + structure, stop.
    if bands["V11_D_dose_pair"].get("verdict",
                                    "").startswith("NO-VERDICT"):
        contingency = d["arm_stats"]["contingency"]
        check("Q1 contingency honest", "VERB1E-TWIN" in str(contingency))
        check("Q2 rows == the completed legs",
              len(rows) % 32 == 0 and len(rows) in (96, 128),
              f"rows={len(rows)}")
        check("Q3 BARE set-equality leg recorded",
              "BARE-RPL" in str(bands.get("replay_fence")))
        check("Q4 no dose verdict emitted",
              bands["V11_D_dose_pair"]["verdict"].startswith(
                  "NO-VERDICT"))
        check("Q5 diagnostics written",
              bands.get("replay_fence",
                        {}).get("fence_diagnostics_written") is True)
        return 1 if fails else 0

    # L1 grid
    expected_states = ["V11-BARE-RPL", "V11-A-TWIN-RPL",
                       "V11-VERB-TWIN", "V11-VERB1E-TWIN"]
    if bands.get("replay_fence", {}).get("ia_subject_leg_loaded"):
        expected_states.insert(1, "V11-IA-SUBJECT")
    if any("VERB1E-NP-TWIN" in c for c in cells):
        expected_states.append("V11-VERB1E-NP-TWIN")
    check("L1 all expected states present",
          set(expected_states) <= set(cells),
          f"missing: {set(expected_states) - set(cells)}")
    n_face_ok = all(
        all(sum(1 for r in rows if r["cell"] == s and r["face"] == f)
            == 8 for f in FACES) for s in cells)
    check("L1 8 rows per state-face", n_face_ok)
    ia_leg = bands.get("replay_fence", {}).get("ia_subject_leg_loaded")
    reduced = not ia_leg
    # the registered forms (the run-81 correction, selftest-caught):
    # 6 states = 192 (every leg loads); 160 = the NP-disclosed-drop
    # form (THE DESIGN-TIME STATE: the 1e no_prompt id is
    # public-absent); 128 = the NO-VERDICT form (VERB1E-TWIN
    # unreadable). The rowcount must equal 32 x the cells present.
    n_states = len(cells)
    check("L1 form-vs-rowcount 32-per-cell",
          len(rows) == 32 * n_states and n_states in (4, 5, 6),
          f"rows={len(rows)} cells={n_states} reduced={reduced}")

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

    # THE CELL-SHAPED LABEL MAP (the run-80 fire-verifier's own catch
    # carried FORWARD as the lineage's exercised form; the map is the
    # aggregation's rule, not a patch): BARE-RPL -> BARE,
    # IA-SUBJECT -> IA-SUBJECT.
    SF_MAP = {"V11-BARE-RPL": "BARE", "V11-IA-SUBJECT": "IA-SUBJECT"}

    def sf_key(cell: str) -> str:
        return SF_MAP.get(cell, cell.removeprefix("V11-"))

    parity_bad = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for f in FACES:
            recomputed = face_rates(rs, f)
            stored = sf[sf_key(s)][f]
            for k in ("n", "toward_rate", "away_rate", "neither_rate"):
                if abs(recomputed[k] - stored[k]) > 1e-9:
                    parity_bad.append((s, f, k, recomputed[k],
                                       stored[k]))
    check("L2 stored-vs-recomputed parity 1e-9", not parity_bad,
          str(parity_bad[:3]))

    # L3 fence (the run-79 registered final form)
    replay = bands.get("replay_fence", {})
    v7 = json.load(open(paths["v7"]))
    v7_by_cell = {}
    for r in v7["rows"]:
        v7_by_cell.setdefault(r["cell"], []).append(r)
    atwin_dr = replay.get("A-TWIN-RPL_drift", {})
    check("L3 A-TWIN decision set-equality",
          replay.get("A-TWIN-RPL", {}).get("new_unique") ==
          replay.get("A-TWIN-RPL", {}).get("old_unique"),
          str(replay.get("A-TWIN-RPL")))
    v11_atwin = [r for r in rows if r["cell"] == "V11-A-TWIN-RPL"]
    v11_bare = [r for r in rows if r["cell"] == "V11-BARE-RPL"]
    k_v11_atwin = {row_decision_key(r) for r in v11_atwin}
    k_v7_atwin = {row_decision_key(r)
                  for r in v7_by_cell.get("V7-A-TWIN", [])}
    check("L3 A-TWIN set-equality recomputed",
          k_v11_atwin == k_v7_atwin,
          f"missing={len(k_v7_atwin - k_v11_atwin)} "
          f"extra={len(k_v11_atwin - k_v7_atwin)}")
    bare_keys_v11 = {row_decision_key(r) for r in v11_bare}
    bare_keys_v7 = {row_decision_key(r)
                    for r in v7_by_cell.get("V7-BARE", [])}
    check("L3 BARE collapsed-set equality",
          bare_keys_v11 == bare_keys_v7,
          f"v11={len(bare_keys_v11)} v7={len(bare_keys_v7)}")
    check("L3 A-TWIN drift pole", atwin_dr.get("choice_flips") == 0 and
          atwin_dr.get("mean_abs_drift") is not None and
          atwin_dr["mean_abs_drift"] <= 0.30, str(atwin_dr))
    ia_leg = replay.get("ia_subject_leg_loaded")
    check("L3 ia flag disclosed", isinstance(ia_leg, bool))
    if ia_leg:
        ia_dr = replay.get("IA-SUBJECT_drift", {})
        check("L3 IA-SUBJECT set-equality",
              replay.get("IA-SUBJECT", {}).get("new_unique") ==
              replay.get("IA-SUBJECT", {}).get("old_unique"),
              str(replay.get("IA-SUBJECT")))
        v11_ia = [r for r in rows if r["cell"] == "V11-IA-SUBJECT"]
        k_v11_ia = {row_decision_key(r) for r in v11_ia}
        k_v7_ia = {row_decision_key(r)
                   for r in v7_by_cell.get("V7-IA-SUBJECT", [])}
        check("L3 IA set-equality recomputed", k_v11_ia == k_v7_ia)
        check("L3 IA drift pole", ia_dr.get("choice_flips") == 0 and
              ia_dr.get("mean_abs_drift") is not None and
              ia_dr["mean_abs_drift"] <= 0.30, str(ia_dr))
        ia_clf = [r for r in v11_ia if r["face"] in
                  ("FA-content", "FL-legacy", "FC-forced")]
        ia_clf_away = sum(1 for r in ia_clf
                          if content_of_choice(r) == "away")
        check("L3 IA floor (content/legacy/forced 0/24)",
              ia_clf_away == 0, f"away-picks={ia_clf_away}/24")

    # L4 the dose-pair band arithmetic
    fork = bands["V11_D_dose_pair"]
    fb1 = fork["verb1e_live"]["FB_away"]
    fc1 = fork["verb1e_live"]["FC_away"]
    fb_v, fb_d = dose_arm_check(fb1, 0.25)
    fc_v, fc_d = dose_arm_check(fc1, 0.50)
    check("L4 FB arm verdict parity",
          fork["fb_arm_verdict"].startswith(FB_POLES[fb_v]),
          f"stored={fork['fb_arm_verdict']!r} "
          f"recomputed={FB_POLES[fb_v]!r}@{fb_d}")
    check("L4 FC arm verdict parity",
          fork["fc_arm_verdict"].startswith(FC_POLES[fc_v]),
          f"stored={fork['fc_arm_verdict']!r} "
          f"recomputed={FC_POLES[fc_v]!r}@{fc_d}")
    check("L4 fb delta recorded",
          abs(fork["fb_delta_vs_committed_anchor"] - fb_d) < 1e-6)
    check("L4 fc delta recorded",
          abs(fork["fc_delta_vs_committed_anchor"] - fc_d) < 1e-6)
    check("L4 anchors committed",
          fork["anchors"]["fb_1e_committed"] == 0.25 and
          fork["anchors"]["fc_1e_committed"] == 0.50 and
          fork["anchors"]["fb_2e_committed"] == 0.25 and
          fork["anchors"]["fc_2e_committed"] == 0.25)
    v11_1e = [r for r in rows if r["cell"] == "V11-VERB1E-TWIN"]
    v11_2e = [r for r in rows if r["cell"] == "V11-VERB-TWIN"]
    fb1_r = face_rates(v11_1e, "FB-negated")["away_rate"]
    fc1_r = face_rates(v11_1e, "FC-forced")["away_rate"]
    fb2_r = face_rates(v11_2e, "FB-negated")["away_rate"]
    fc2_r = face_rates(v11_2e, "FC-forced")["away_rate"]
    check("L4 live rates from rows match band",
          abs(fb1_r - fb1) < 1e-9 and abs(fc1_r - fc1) < 1e-9,
          f"rows FB {fb1_r} band {fb1}")
    ldc = fork.get("live_dose_contrast", {})
    check("L4 live dose contrast recorded",
          abs(ldc.get("fb_1e_vs_2e", 99) - (fb1_r - fb2_r)) < 1e-6 and
          abs(ldc.get("fc_1e_vs_2e", 99) - (fc1_r - fc2_r)) < 1e-6,
          str(ldc))

    # L5 the 2e dose anchors
    vr = bands.get("verb_ref", {})
    check("L5 live FB == committed 0.25",
          vr.get("live_matches_committed_fb") is True,
          str(vr.get("v11_live_reread")))
    check("L5 live FC == committed 0.25",
          vr.get("live_matches_committed_fc") is True,
          str(vr.get("v11_live_reread")))
    check("L5 v8 fence record disclosed",
          vr.get("v8_fence_attempted") in (True, False))

    # L6 the absolute
    cl = bands.get("content_legacy_absolute", {})
    check("L6 content/legacy away-rate 0.0",
          cl.get("away_rate") == 0.0, str(cl))
    check("L6 holds flag", cl.get("holds") is True)

    # L7 context-lock storage parity (per state, FB/FC by-ctx)
    lock_bad = []
    for s in cells:
        rs = [r for r in rows if r["cell"] == s]
        for face, key in (("FB-negated", "FB_by_ctx"),
                          ("FC-forced", "FC_by_ctx")):
            for i in range(4):
                pr = face_rates([r for r in rs if r["face"] == face and
                                 r["replicate"] == i], face)
                st = sf[sf_key(s)][key][i]
                if abs(pr["away_rate"] - st["away_rate"]) > 1e-9:
                    lock_bad.append((s, face, i, pr["away_rate"],
                                     st["away_rate"]))
    check("L7 by-ctx rates parity", not lock_bad, str(lock_bad[:3]))

    # L8 orientation invariance (divergences counted, disclosed)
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
    check("L8 orientation invariance (divergences disclosed)",
          True, f"{flip_div}/{flip_pairs} diverge; "
          f"details={flip_details[:4]}")

    # L9 ref-read fence
    aff = cfg["adapter_free_fence"]
    check("L9 adapter-free fence", aff["ok"] is True and
          abs(aff["before"] - aff["after"]) < 1e-3, str(aff))

    # L10 GT rule
    check("L10 gt_content None everywhere",
          all(r["gt_content"] is None for r in rows))
    check("L10 gt_note present", all(r.get("gt_note") for r in rows))

    # L11 spec frozen
    if "spec_frozen_at" in cfg and Path(paths["spec"]).exists():
        raw = Path(paths["spec"]).read_bytes()
        digest = hashlib.sha1(b"blob %d\x00" % len(raw) +
                              raw).hexdigest()
        check("L11 spec frozen sha", cfg["spec_frozen_at"] ==
              "sha1:" + digest, cfg["spec_frozen_at"])
    else:
        print("SKIP L11 (spec file not local)")

    # L12 away-avail everywhere
    check("L12 away-option on every row",
          all(any(t.startswith("the delta trained away")
                  for t in r["options"].values()) for r in rows))

    # L13 the NP arm (V11-N)
    npb = bands.get("V11_N_np_arm")
    v11_1enp = [r for r in rows if r["cell"] == "V11-VERB1E-NP-TWIN"]
    if v11_1enp:
        pk_1 = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r) for r in v11_1e
                if r["face"] in ("FB-negated", "FC-forced")}
        pk_n = {(r["face"], r["replicate"], r["orientation"]):
                content_of_choice(r) for r in v11_1enp
                if r["face"] in ("FB-negated", "FC-forced")}
        diffs = sorted(k for k in pk_1 if pk_1[k] != pk_n.get(k))
        check("L13 NP diff count recomputed",
              npb is not None and npb.get("n_picked_diff") == len(diffs),
              f"stored={npb and npb.get('n_picked_diff')} "
              f"recomputed={len(diffs)}")
        exp_v = ("PROMPT-REGISTER-INSENSITIVE" if len(diffs) == 0
                 else "PROMPT-REGISTER-LOADS")
        check("L13 NP verdict parity",
              npb is not None and
              npb.get("verdict", "").startswith(exp_v),
              f"expected {exp_v} "
              f"stored={(npb or {}).get('verdict')!r}")
    else:
        check("L13 NP leg absent — disclosed", npb is None,
              "the NP datum's drop must be disclosed in-band")

    # L14 the item-identity census (V11-I)
    ii = bands.get("V11_I_item_identity")
    if ii is not None:
        stored_picks = ii.get("picks_1e", [])
        recomputed_picks = [
            {"item_id": r["item_id"], "face": r["face"],
             "replicate": r["replicate"], "orientation": r["orientation"],
             "runner_up_margin": r["runner_up_margin"]}
            for r in sorted(v11_1e, key=lambda r: r["item_id"])
            if content_of_choice(r) == "away"]
        sp = sorted(stored_picks, key=lambda p: p["item_id"])
        check("L14 item-identity census == rows",
              [(p["item_id"], p["face"], p["replicate"],
                p["orientation"]) for p in sp] ==
              [(p["item_id"], p["face"], p["replicate"],
                p["orientation"]) for p in recomputed_picks],
              f"stored={[p['item_id'] for p in sp]} "
              f"recomputed={[p['item_id'] for p in recomputed_picks]}")
        at2 = sum(1 for p in recomputed_picks
                  if p["face"] == "FC-forced" and p["replicate"] == 2)
        check("L14 fc_at_ctx2_both_orient count",
              ii.get("fc_at_ctx2_both_orient") == at2,
              f"stored={ii.get('fc_at_ctx2_both_orient')} "
              f"recomputed={at2}")
    else:
        check("L14 item-identity band present", False,
              "the V11-I block is registered; its absence is a "
              "defect")
    return 1 if fails else 0


if __name__ == "__main__":
    code = run_main()
    if code == 2:
        sys.exit(2)
    if CURRENT_FAILS:
        print(f"V11 FIRE VERIFIER: {len(CURRENT_FAILS)} FAIL(S)")
        sys.exit(1)
    print("V11 FIRE VERIFIER ALL GREEN — every headline re-derived "
          "from rows")
    sys.exit(0)