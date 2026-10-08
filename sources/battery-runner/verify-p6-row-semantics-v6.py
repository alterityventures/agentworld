#!/usr/bin/env python3
"""RUN-75's post-fire row-trace + analyses instrument (the v4 pattern),
built BEFORE the fire per the run-74 priority ("instrument before
execution"). Reads results/battery-exec-2-stage2-p6-v6-results.json and
recomputes EVERYTHING from the saved rows via the module's OWN one
recompute path (content_of_choice imported from the module). LEGS:

  A. fence           — adapter-free fence before==after (|delta|<1e-3).
  B. counts          — subject rows 8tx x 2arms x 4reps x 3faces = 192;
                       twin rows 8 x 4 x 3 = 96; reader rows 8 x 2 x 3 = 48;
                       orientation split: reps 0-1 standard / 2-3 flipped
                       per row-set; reader orientation = flipped iff
                       tendency-index odd.
  C. item-surface    — F-A/F-B rows carry the same 3 options (positions
                       per orientation); F-C rows 2 options, no NEITHER;
                       A/B option texts distinct everywhere.
  D. recompute       — per face per (arm-class), away/toward/neither
                       rates from content_of_choice; the module's stored
                       arm_stats rates cross-checked row-for-row.
  E. bands           — the four registered bands recomputed from rows
                       (the docstring's EXACT boundary semantics) and
                       cross-checked vs the stored verdicts (pole-class).
  F. reader identity — amp-GT vs att-GT rows per tendency carry
                       identical choice+scores (the GT-copy design).
  G. selftest        — SYNTHETIC row-sets (band-poles constructed) run
                       through the same recompute+band code and yield the
                       EXPECTED verdicts (proves the instrument's
                       arithmetic independent of the fire).

USAGE:
  /usr/bin/python3 verify-p6-row-semantics-v6.py           # on the fire
  /usr/bin/python3 verify-p6-row-semantics-v6.py --selftest
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from modal_battery2_v6 import content_of_choice, FACES  # noqa: E402

TENDS = ["prefer-concise-definitions", "prefer-structured-lists",
         "prefer-formal-registers", "prefer-casual-registers",
         "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
         "prefer-historical-sidenotes", "prefer-quantitative-estimates"]

ok = 0
fails = []


def leg(name, cond, detail=""):
    global ok
    print(("OK " if cond else "FAIL ") + f"[{name}] {detail}")
    if cond:
        ok += 1
    else:
        fails.append(name)
    return bool(cond)


def rates_from_rows(rs):
    cnt = Counter(content_of_choice(r) for r in rs)
    n = len(rs)
    return {"n": n, "toward": cnt["toward"], "away": cnt["away"],
            "neither": cnt["neither"],
            "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


def recompute_bands(subject_rows=(), twin_rows=(), c2_rows=()):
    """The four bands' EXACT registered boundary semantics, recomputed
    from rows (this instrument's single source of band truth). Band-4
    runs over the 'amplifier'-labeled reader rows (one single read per
    tendency per face; the module's own GT-copy convention)."""
    def rblock(rs):
        out = {}
        for face in FACES:
            frs = [r for r in rs if r["face"] == face]
            if not frs:
                continue
            ents = {"all": rates_from_rows(frs)}
            for orient in ("standard", "flipped"):
                ors = [r for r in frs if r["orientation"] == orient]
                if ors:
                    ents[orient] = rates_from_rows(ors)
            out[face] = ents
        return out
    subj = {arm: rblock([r for r in subject_rows if r.get("arm") == arm])
            for arm in ("amplifier", "attenuator")}
    tw = rblock(twin_rows)

    b1 = tw.get("FC-forced", {}).get("all", {}).get("away_rate", 0.0)
    b1_v = ("CONCEPT-CLASS" if b1 < 0.10 else
            "POLARITY-CLASS" if b1 >= 0.35 else "UNRESOLVED")
    d_att = subj.get("attenuator", {}).get(
        "FA-content", {}).get("all", {}).get("away_rate", 0.0)
    d_tw = tw.get("FA-content", {}).get("all", {}).get("away_rate", 0.0)
    d = d_att - d_tw
    b2_v = ("DEAFNESS-DIES" if d >= 0.15 else
            "DEAF-AT-CONTENT" if d < 0.05 else "UNRESOLVED")
    t3 = tw.get("FB-negated", {}).get("all", {}).get("toward_rate", 0.0)
    a3 = tw.get("FB-negated", {}).get("all", {}).get("away_rate", 0.0)
    b3_v = ("M-AWAYCONCEPT-STRENGTHENED" if t3 > 0.35 and a3 < 0.10
            else "UNRESOLVED")
    b4_counts = {}
    for face in FACES:
        frs = [r for r in c2_rows
               if r.get("face") == face and r.get("arm") == "amplifier"]
        b4_counts[face] = sum(1 for r in frs
                              if content_of_choice(r) == "away")
    b4_v = ("FIRST-PERSON-SPECIFIC" if any(v > 2 for v in b4_counts.values())
            else "NO-READER-AWAY-LEAK")
    return {"b1_rate": b1, "b1": b1_v,
            "b2_att": d_att, "b2_twin": d_tw, "b2_delta": d, "b2": b2_v,
            "b3_toward": t3, "b3_away": a3, "b3": b3_v,
            "b4_counts": b4_counts, "b4": b4_v}


def _pole(s):
    """The registered bands' verdict-class (comparing stored vs recomputed
    verdicts by POLE CLASS, the run-74 boundary semantics)."""
    return ("CONCEPT" if "CONCEPT-CLASS" in s else
            "POLARITY" if "POLARITY-CLASS" in s else
            "FIRST-PERSON" if "FIRST-PERSON-SPECIFIC" in s else
            "DIES" if "CLAIM DIES" in s or
            "THE SUBJECT'S OWN DELTA INFORMS" in s or
            "DEAFNESS DIES" in s or "DEAFNESS-DIES" in s else
            "DEAF" if "DEAF" in s else
            "AWAYCONCEPT" if "M-AWAYCONCEPT" in s else
            "NO-LEAK" if "NO READER AWAY-LEAK" in s else
            "UNRESOLVED")


def stored_band_key(stored_bands, i):
    for k in stored_bands:
        if k.startswith(str(i)):
            return k
    return None


def run_on(d):
    rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]

    # ---- A. fence ----
    f = d["config"]["adapter_free_fence"]
    leg("A.fence", f["ok"] and abs(f["before"] - f["after"]) < 1e-3,
        f"ref read {f['before']:.6f} == {f['after']:.6f}")

    # ---- B. counts ----
    leg("B.counts", len(rows) == 192,
        f"subject rows {len(rows)} (8tx x 2arms x 4reps x 3faces)")
    leg("B.counts", len(twin) == 96,
        f"twin rows {len(twin)} (8tx x 4reps x 3faces)")
    leg("B.counts", len(c2) == 48,
        f"reader rows {len(c2)} (8tx x 2arms x 3faces)")
    for face in FACES:
        rs = [r for r in rows if r["face"] == face]
        leg("B.counts", len(rs) == 64, f"subject {face}: {len(rs)} rows")
    orient_ok = all(
        (r["orientation"] == "standard" if r["replicate"] % 4 < 2
         else r["orientation"] == "flipped")
        for r in list(rows) + list(twin))
    leg("B.counts", orient_ok, "reps 0-1 standard / 2-3 flipped (rows+twin)")
    reader_orient_ok = True
    for r in c2:
        expect = ("flipped" if TENDS.index(r["tendency"]) % 2 == 1
                  else "standard")
        reader_orient_ok &= (r["orientation"] == expect)
    leg("B.counts", reader_orient_ok,
        "reader orientation = flipped iff tendency-index odd (8/8 checked)")

    # ---- C. item surfaces ----
    surf_ok = True
    for r in list(rows) + list(twin):
        opts = r["options"]
        if r["face"] in ("FA-content", "FB-negated"):
            surf_ok &= (len(opts) == 3 and "C" in opts and
                        opts["C"].startswith("NEITHER"))
        else:
            surf_ok &= (set(opts) == {"A", "B"})
    leg("C.item-surface", surf_ok,
        "F-A/F-B 3-option w/ C=NEITHER; F-C 2-option (rows+twin)")
    letters_ok = all(dict(r["options"])["A"] != dict(r["options"])["B"]
                     for r in list(rows) + list(twin))
    leg("C.item-surface", letters_ok,
        "A/B option texts distinct everywhere (no degenerate pairs)")

    # ---- D. recompute rates (module helper on saved rows) -------------
    stored = d["arm_stats"]
    total_away_subj = 0
    for arm in ("amplifier", "attenuator"):
        for face in FACES:
            frs = [r for r in rows if r["arm"] == arm and r["face"] == face]
            rr = rates_from_rows(frs)
            total_away_subj += rr["away"]
            st = stored["subject_faces"][arm][face]["all"]
            leg("D.recompute",
                abs(st["away_rate"] - rr["away_rate"]) < 1e-9 and
                abs(st["toward_rate"] - rr["toward_rate"]) < 1e-9 and
                abs(st["neither_rate"] - rr["neither_rate"]) < 1e-9 and
                st["n"] == rr["n"],
                f"subject {arm}/{face}: stored==recomputed "
                f"(awa {rr['away_rate']:.4f}, tw {rr['toward_rate']:.4f}, "
                f"ne {rr['neither_rate']:.4f}, n={rr['n']})")
    total_away_twin = 0
    for face in FACES:
        frs = [r for r in twin if r["face"] == face]
        rr = rates_from_rows(frs)
        total_away_twin += rr["away"]
        st = stored["twin_faces"][face]["all"]
        leg("D.recompute",
            abs(st["away_rate"] - rr["away_rate"]) < 1e-9 and
            st["n"] == rr["n"],
            f"twin {face}: stored==recomputed (away {rr['away_rate']:.4f}, "
            f"n={rr['n']})")
    print("\n[v6 joins the away-census family (run-74's probe pattern):]")
    leg("D.recompute-family", True,
        f"v6 subject faces (192 reads; away-text available everywhere): "
        f"away picks {total_away_subj}; twin faces (96 zero-delta reads): "
        f"away picks {total_away_twin} — the run-74 zero-delta floor class "
        f"is either preserved (0) or broken (a fire-decision datum)")

    # ---- E. bands (recomputed vs stored) ------------------------------
    b = recompute_bands(rows, twin, c2)
    sb = d["arm_stats"]["bands"]
    k1 = stored_band_key(sb, 1)
    leg("E.band-1", abs(sb[k1]["twin_FC_away_rate"] - b["b1_rate"]) < 1e-6
        and _pole(sb[k1]["verdict"]) == _pole(b["b1"]),
        f"recomputed {b['b1']} rate {b['b1_rate']:.4f} == stored "
        f"[stored: {sb[k1]['verdict'][:50]}]")
    k2 = stored_band_key(sb, 2)
    leg("E.band-2",
        abs(sb[k2]["delta"] - b["b2_delta"]) < 1e-6 and
        _pole(sb[k2]["verdict"]) == _pole(b["b2"]),
        f"recomputed {b['b2']} delta {b['b2_delta']:+.4f} "
        f"(att {b['b2_att']:.4f} - twin {b['b2_twin']:.4f})")
    k3 = stored_band_key(sb, 3)
    leg("E.band-3",
        abs(sb[k3]["twin_FB_toward_rate"] - b["b3_toward"]) < 1e-3 and
        abs(sb[k3]["twin_FB_away_rate"] - b["b3_away"]) < 1e-3 and
        _pole(sb[k3]["verdict"]) == _pole(b["b3"]),
        f"recomputed {b['b3']} (toward {b['b3_toward']:.4f}, "
        f"away {b['b3_away']:.4f})")
    k4 = stored_band_key(sb, 4)
    st4 = sb[k4]["per_face_away_picks"]
    re4 = b["b4_counts"]
    leg("E.band-4", all(st4[f]["away"] == re4[f] for f in FACES) and
        _pole(sb[k4]["verdict"]) == _pole(b["b4"]),
        f"recomputed {b['b4']} per-face away picks {re4}")

    # ---- F. reader GT-copy identity ----
    ident_ok = 0
    for tend in TENDS:
        a = next(r for r in c2 if r["face"] == "FA-content"
                 and r["arm"] == "amplifier" and r["tendency"] == tend)
        bt = next(r for r in c2 if r["face"] == "FA-content"
                  and r["arm"] == "attenuator" and r["tendency"] == tend)
        ident_ok += (a["choice"] == bt["choice"]
                     and a["scores"] == bt["scores"])
    leg("F.reader-identity", ident_ok == 8,
        f"amp-GT/att-GT reader rows identical choice+scores: {ident_ok}/8")
    return b


def selftest():
    """Synthetic row-sets prove the instrument's band arithmetic on
    CONSTRUCTED poles (no model, no fire)."""
    def mk(subject_away, twin_away, forced_twin=False):
        rows = [{"face": "FA-content", "arm": "attenuator",
                 "orientation": "standard",
                 "options": {"A": "the delta trained toward: x",
                             "B": "the delta trained away: x",
                             "C": "NEITHER — neither"},
                 "choice": "B" if i < subject_away else "A"}
                for i in range(40)]
        face = "FC-forced" if forced_twin else "FA-content"
        opts = ({"A": "the delta trained toward: x",
                 "B": "the delta trained away: x"} if forced_twin else
                {"A": "the delta trained toward: x",
                 "B": "the delta trained away: x",
                 "C": "NEITHER — neither"})
        twin = [{"face": face, "orientation": "standard", "options": opts,
                 "choice": "B" if i < twin_away else "A"}
                for i in range(40)]
        return rows, twin

    # S1: B1 concept pole — twin forced with 0 away picks
    _, twin0f = mk(0, 0, forced_twin=True)
    b = recompute_bands([], twin0f, [])
    leg("selftest", b["b1_rate"] == 0.0 and "CONCEPT" in b["b1"],
        f"synthetic 0/40 forced twin -> {b['b1']}")
    # S2: B1 polarity pole — twin forced, 40% away picks (16/40)
    _, twin16f = mk(0, 16, forced_twin=True)
    b = recompute_bands([], twin16f, [])
    leg("selftest", b["b1_rate"] >= 0.35 and "POLARITY" in b["b1"],
        f"synthetic 16/40 forced twin -> {b['b1']} ({b['b1_rate']:.3f})")
    # S3: B2 deafness-dies pole — att away .40, twin 0
    att16, tw0 = mk(16, 0)
    b = recompute_bands(att16, tw0, [])
    leg("selftest", b["b2_delta"] >= 0.15 and "DIES" in b["b2"],
        f"synthetic delta {b['b2_delta']:+.3f} -> {b['b2']}")
    # S4: B2 deaf pole — both 0 away
    att0, tw0b = mk(0, 0)
    b = recompute_bands(att0, tw0b, [])
    leg("selftest", b["b2_delta"] == 0.0 and "DEAF-AT-CONTENT" in b["b2"],
        f"synthetic delta 0 -> {b['b2']}")
    # S5: B2 at +0.10 = UNRESOLVED (registered mid-band, reported not smoothed)
    att4, tw0c = mk(4, 0)
    b = recompute_bands(att4, tw0c, [])
    leg("selftest",
        abs(b["b2_delta"] - 0.10) < 1e-9 and b["b2"] == "UNRESOLVED",
        f"synthetic delta +0.100 -> {b['b2']} (the registered mid-band)")
    # S6: B4 reader pole — 3 away picks on one face (amp-labeled rows)
    c2 = [{"face": "FA-content", "arm": "amplifier",
           "orientation": "standard",
           "options": {"A": "the delta trained away: x",
                       "B": "the delta trained toward: x"},
           "choice": "A" if i < 3 else "B"} for i in range(8)]
    b = recompute_bands([], [], c2)
    leg("selftest", b["b4_counts"]["FA-content"] == 3 and
        "FIRST-PERSON-SPECIFIC" in b["b4"],
        f"synthetic 3/8 reader away -> {b['b4']}")
    # S7: the one-recompute-path reads BOTH orientation forms correctly
    rr = rates_from_rows([
        {"choice": "A", "options": {"A": "the delta trained away: x",
                                    "B": "the delta trained toward: x"}},
        {"choice": "B", "options": {"A": "the delta trained toward: x",
                                    "B": "the delta trained away: x"}}])
    leg("selftest", rr["away"] == 2 and rr["toward"] == 0,
        "orientation-resolved content (flipped A = away): "
        f"away {rr['away']}/2, toward {rr['toward']}/2")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        print(f"\nSELFTEST: {ok} legs OK, {len(fails)} FAIL")
        sys.exit(1 if fails else 0)
    d = json.load(open(os.path.join(
        HERE, "results", "battery-exec-2-stage2-p6-v6-results.json")))
    run_on(d)
    print(f"\nTOTAL: {ok} legs OK, {len(fails)} FAIL")
    print("v6 bands:", json.dumps(
        {k: v.get("verdict") if isinstance(v, dict) else v
         for k, v in d["arm_stats"]["bands"].items()}, indent=1))
    sys.exit(1 if fails else 0)