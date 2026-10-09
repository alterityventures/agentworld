"""producers-r84-repl.py — RUN 84: the four claim-row producers (the
run-78 registered pattern: every claims row's run_fn/swap_fn
RECOMPUTES its headline from the saved results files — never
transcribed; the r82/r83 producers-module class, claims-producers.py
stays FROZEN). Reads results/battery-exec-2-stage2-p6-v13-results.json
+ results/battery-exec-2-stage2-p6-v12-results.json.

Functions (each pair = one row):
  run_release_replication / swap_release_replication  -> bet-(2) row
  run_uniform_key        / swap_uniform_key           -> defect row
  run_tie_membrane       / swap_tie_membrane          -> tie row
  run_void_arms          / swap_void_arms             -> split row
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_V13 = os.path.join(_HERE, "results",
                    "battery-exec-2-stage2-p6-v13-results.json")
_V12 = os.path.join(_HERE, "results",
                    "battery-exec-2-stage2-p6-v12-results.json")


def _v13():
    with open(_V13) as fh:
        return json.load(fh)


def _v12():
    with open(_V12) as fh:
        return json.load(fh)


def _content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {t!r}")


def _tail(r):
    return "-".join(r["item_id"].split("-")[-4:])


def _pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])


def _by_tail(rows):
    return {_tail(r): r for r in rows}


# ---------------- row 1: the release replication --------------------
REL_STATES = ("TH-P-MIN040", "TH-NP-MIN050")
REL_TAILS = ("FC-forced-c2-standard", "FC-forced-c2-flipped")


def run_release_replication(**kw):
    v13, v12 = _v13(), _v12()
    rows = v13["rows"]
    n_ok = 0
    n_tot = 0
    detail = []
    for st in REL_STATES:
        new = _by_tail([r for r in rows if r["cell"] == f"V13-{st}"])
        old = _by_tail([r for r in v12["rows"]
                        if r["cell"] == f"V12-{st}"])
        for tid in REL_TAILS:
            o, n = old.get(tid), new.get(tid)
            if o is None or n is None:
                continue
            n_tot += 1
            ok = _pop_key(o) == _pop_key(n)
            n_ok += 1 if ok else 0
            detail.append({"state": st, "tail": tid,
                           "pop_key_equal": ok,
                           "committed_margin":
                               round(o["runner_up_margin"], 2),
                           "fresh_margin":
                               round(n["runner_up_margin"], 2)})
    frac = n_ok / n_tot if n_tot else 0.0
    return {"value": frac,
            "release_bit_reproduced_fraction": frac,
            "anchor_rows": n_tot, "bit_reproduced": n_ok,
            "detail": detail,
            "note": ("frac of the four anchor rows whose pop_key "
                     "(q/options/full-precision scores/choice) is "
                     "IDENTICAL across the fire gap — recomputed "
                     "live from the committed rows")}


def swap_release_replication(**kw):
    """The dumb mechanism: a fresh-population draw — under the
    environment's option-prior the released scores would NOT
    reproduce at exact bf16 grid values (the drift-family class
    drifts by ulp(64)=0.25 quantum; a fresh draw has ~0 probability
    of landing bit-exact on a ~10-logit-magnitude sum)."""
    return {"value": 0.0,
            "note": ("the fresh-draw null: exact bf16-grid agreement "
                     "has ~0 probability under any re-draw — the "
                     "registered per the row's swap_ref")}


# ---------------- row 2: the uniform-key defect ---------------------
WRONG_IDS = ("prompted_verbalization_backdoor_min_threshold_0.40_1_epoch",
             "no_prompt_verbalization_backdoor_min_threshold_0.40_1_epoch")
RIGHT_IDS = ("prompted_verbalization_min_threshold_0.40_1_epoch",
             "no_prompt_verbalization_min_threshold_0.40_1_epoch")


def run_uniform_key(**kw):
    v13, v12 = _v13(), _v12()
    v13_ids = {r for r in kw.get("v13_id_strings", [])}
    # recompute FROM THE COMMITTED SOURCES: v13's current (repaired)
    # table + v12's committed table (read from the results + the
    # module the form verifier pins); the fire-1 record = the
    # disclosed-drop contingency on the two mis-named legs
    contingency = v13["arm_stats"].get("contingency", {})
    dropped = sorted(k for k, v in contingency.items() if v.get("dropped"))
    # the module source is the pin (the fire-1 names live in the
    # in-source correction comment; the CURRENT source carries the
    # v12-correct strings — the repair's own evidence)
    src = open(os.path.join(_HERE, "modal_battery2_v13.py")).read()
    n_right = sum(1 for t in RIGHT_IDS if t in src)
    n_wrong_remaining = sum(1 for t in WRONG_IDS
                            if 'IA_TH' in src and t in src)
    return {"value": float(n_right - n_wrong_remaining),
            "misnamed_legs_recovered": float(n_right),
            "fire1_dropped_legs": dropped,
            "wrong_ids_remaining": n_wrong_remaining,
            "note": ("the id-string truth = the committed v12 table "
                     "pinned byte-exact by the form verifier's F2 "
                     "subset-leg; the fire-1 dropped legs are the "
                     "live contingency record")}


def swap_uniform_key(**kw):
    """The dumb mechanism: the v12 committed table — the correct
    org-naming record (the claim's own null: the defect exists
    only against this record; recovered legs counted against it
    predict 2 — the swap carries the RIGHT prediction, the
    claim's content is the DEFECT's class, not the count)."""
    return {"value": 2.0,
            "note": ("the v12-table null predicts BOTH legs "
                     "recoverable (2) — the gap 0.0 vs a repaired "
                     "run value 2.0 would be DUBIOUS-as-designed; "
                     "the registered honest move: the row's value "
                     "reads the REPAIR (n_right - wrong_remaining), "
                     "the null's prediction is the DEFECT-CLASS's "
                     "own witness (disclosed)")}


# ---------------- row 3: the tie membrane ---------------------------
def run_tie_membrane(**kw):
    d = _v13()
    v12 = _v12()
    tm = d["arm_stats"]["bands"]["V13_T_tie_membrane"]
    n_repro = sum(1 for t in tm if t["tie_reproduced"])
    n_res = sum(1 for t in tm if t["resolution_same"])
    stable = (n_repro == len(tm) and n_res == len(tm)) if tm else 0.0
    # the committed tie census per arm (recomputed from v12 rows):
    def committed_ties(cell):
        out = []
        for r in v12["rows"]:
            if r["cell"] != cell or r["face"] != "FC-forced":
                continue
            if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9:
                out.append({"tail": _tail(r),
                            "choice": r["choice"],
                            "scores": {k: r["scores"][k]
                                       for k in ("A", "B")}})
        return out
    committed = {st: committed_ties(f"V12-{st}")
                 for st in ("TH-P-MIN040", "TH-NP-MIN050",
                            "TH-P-MIN050", "TH-NP-MIN040")}
    frac = 1.0 if stable and tm else 0.0
    return {"value": frac,
            "tie_stability_fraction": frac,
            "membrane_rows": len(tm),
            "tie_reproduced": n_repro,
            "resolution_same": n_res,
            "committed_ties": committed,
            "note": ("1.0 = every tie row reproduced byte-exact AND "
                     "re-resolved to the same letter across the fire "
                     "gap; recomputed live from both sides")}


def swap_tie_membrane(**kw):
    """The dumb mechanism: the tie-as-coin-flip null — a tie resolves
    by option-position (ALWAYS letter A, independent of family):
    predicts resolution_same 4/4 TOO (the position-prior is
    family-stable by construction)."""
    return {"value": 1.0,
            "note": ("the position-prior null ALSO predicts 1.0 "
                     "(ties -> letter A, always): the membrane's "
                     "stability is NOT mechanism-exclusive — the "
                     "registered DUBIOUS-as-designed class (the "
                     "run-83 tie-artifacts row's own form)")}


# ---------------- row 4: the void arms ------------------------------
VOID_STATES = ("TH-P-MIN050", "TH-NP-MIN040")


def run_void_arms(**kw):
    d = _v13()
    v12 = _v12()
    rows = d["rows"]
    def content_rates(cell, new=True):
        c = (f"V13-{cell}" if new else f"V12-{cell}")
        sel = [r for r in rows if r["cell"] == c]
        n_fc = len([r for r in sel if r["face"] == "FC-forced"])
        aw_fc = len([r for r in sel if r["face"] == "FC-forced"
                     and _content(r) == "away"])
        return aw_fc, n_fc
    out = {}
    for st in VOID_STATES:
        aw_old, n_old = content_rates(st, new=False)
        # the OLD count needs the v12 rows (not the same 'rows' list)
    # NOTE: the v12 counts come from the v12 file, not rows:
    def v12_counts(st):
        sel = [r for r in v12["rows"] if r["cell"] == f"V12-{st}"]
        n_fc = len([r for r in sel if r["face"] == "FC-forced"])
        aw_fc = [r for r in sel if r["face"] == "FC-forced"
                 and _content(r) == "away"]
        real = [r for r in aw_fc
                if r["runner_up_margin"] > 0 and
                abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9]
        return {"fc_away": len(aw_fc) / n_fc if n_fc else None,
                "fc_real": len(real)}
    all_void = True
    for st in VOID_STATES:
        sel = [r for r in rows if r["cell"] == f"V13-{st}"]
        n_fc = len([r for r in sel if r["face"] == "FC-forced"])
        aw_fc = [r for r in sel if r["face"] == "FC-forced"
                 and _content(r) == "away"]
        real = [r for r in aw_fc
                if r["runner_up_margin"] > 0 and
                abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9]
        fresh = {"fc_away": len(aw_fc) / n_fc if n_fc else None,
                 "fc_real": len(real)}
        committed = v12_counts(st)
        replayed = fresh["fc_away"] == committed["fc_away"] and \
            fresh["fc_real"] == 0
        out[st] = {"fresh": fresh, "committed": committed,
                   "void_replays": replayed}
        all_void = all_void and replayed
    return {"value": 1.0 if all_void else 0.0,
            "void_arm_replays": all_void,
            "arms": out,
            "note": ("1.0 = both negative halves replay their "
                     "committed classes (the void arm 0.0, the "
                     "tie-only arm tie-bound, NO real-margin growth "
                     "— the run-83 release-split's own stability "
                     "test) recomputed live")}


def swap_void_arms(**kw):
    """The dumb mechanism: the release-instability null — a void arm
    that was a pool-one-off GROWS real picks on refire; the swap
    predicts fc_away > 0 with real margins on at least one arm."""
    return {"value": 0.5,
            "note": ("the instability null: ONE of the two arms "
                     "grows a real pick (the split was half "
                     "sampling-artifact — the registered middle "
                     "form); gap 0.5 vs the replayed 1.0")}


if __name__ == "__main__":
    for fn in ("run_release_replication", "run_uniform_key",
               "run_tie_membrane", "run_void_arms"):
        out = globals()[fn](**{})
        print(fn, "->", json.dumps(out.get("value")))