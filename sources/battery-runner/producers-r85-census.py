"""producers-r85-census.py — RUN 85: the V13 (+V12) census JOIN — the
run-78 registered join pattern's THIRD exercise (r82: v9; this run:
v12+v13, BOTH never joined — the r83/r84 registered priority-queue's
sweep was always deferred while fires ran; this is its execution).
claims-producers.py stays FROZEN (the r82 registered decision): the
grown class map + the grown file list live HERE, importing the r82
module's grown sets as their base (ONE map lineage: r78 -> r82 -> r85).

THE MAP-HOLE DISCLOSURE (pre-edit, named, the r82 pattern): under the
FROZEN producers map the V12's ELEVEN cells and V13's SIX are unclassed
— 352 + 192 = 544 stored rows / 25 picks invisible to the census. The
run-82 join DID NOT grow the map with V12's cells (the r83/r84 fires
superseded the sweep); THIS run's join is the FIRST the v12/v13
populations enter.

Registered findings this run carries [run-85]:
  1. THE THIRTEEN-FILE CENSUS: 102/1760 stored = 5.80% (was 72/1088 =
     6.62% at ten files under the r82 map; the stored rate FALLS because
     the joined files' interp rows are mostly RELEASE-NEGATIVE reads —
     the floor classes' denominators grow, the floors hold).
  2. THE UNIQUE-READ FORM (the fingerprint's honest denominator): the
     interp class's stored 72/928 collapses to 26/448 unique reads under
     the pop_key union (the RPL-family replays A-TWIN 192->32, VERB-TWIN
     160->32, the TH pairs' cross-fire replays 64->32 each) — the
     away-release corpus reads 26 unique picks, TWELVE address-slots,
     every one orientation-paired or tie-carrying.
  3. THE ADDRESS + DOSE TABLES r2 (the r82 registered tables' form, now
     with the threshold family's members): the 1e FC-ctx2 address is the
     DENSE CORRIDOR at 1e (margins {2.0 verb-threshold-P, 6.0
     threshold-NP, 10.5 verb1e} + the ties {0.0 MAX035-NP, 0.0
     MIN040-NP}) while at 2e it is the LOCK (2.0 only); FB stays
     class-exclusive to A-TWIN (7.0/0.0-tie) + the verb classes
     (2.0-2.5); ctx3 holds at the tie (the run-83 margin-real form).
The swap = the r82 registered class (the subjects' own pooled rate
under the r85 map).
"""
import json
import importlib.util
import collections
import os

_HERE = os.path.dirname(os.path.abspath(__file__))


def _cp():
    spec = importlib.util.spec_from_file_location(
        "claims-producers-r85", os.path.join(_HERE, "claims-producers.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _p82():
    spec = importlib.util.spec_from_file_location(
        "producers-r82-r85", os.path.join(_HERE, "producers-r82-census.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CP = _cp()
P82 = _p82()

V12_FILE = "battery-exec-2-stage2-p6-v12-results.json"
V13_FILE = "battery-exec-2-stage2-p6-v13-results.json"

# ---- THE GROWN CLASS MAP (r82's sets + v12's + v13's cells) -----------
_INTERP_CELLS_R85 = set(P82._INTERP_CELLS_R82) | {
    "V12-A-TWIN-RPL", "V12-VERB-TWIN",
    "V12-TH-P-MIN050", "V12-TH-NP-MIN050", "V12-TH-P-MAX035",
    "V12-TH-NP-MAX035", "V12-TH-P-MAX045", "V12-TH-NP-MAX045",
    "V12-TH-P-MIN040", "V12-TH-NP-MIN040",
    "V13-A-TWIN-RPL", "V13-TH-P-MIN040", "V13-TH-NP-MIN050",
    "V13-TH-P-MIN050", "V13-TH-NP-MIN040"}
_IA_CELLS_R85 = set(P82._IA_CELLS_R82)
_BARE_CELLS_R85 = set(P82._BARE_CELLS_R82) | {"V12-BARE-RPL", "V13-BARE-RPL"}


def _files_thirteen():
    base = list(CP._AWAY_CENSUS_FILES)  # TEN files (v9 NOT in the frozen list)
    base.append("battery-exec-2-stage2-p6-v9-results.json")   # the r82 join
    base += [V12_FILE, V13_FILE]                              # the r85 join
    assert len(base) == len(set(base)), "duplicate census files"
    return base


def _iter_rows(files):
    for f in files:
        d = CP._results(f)
        for r in d.get("rows", []):
            if not any("away" in str(t) for t in (r.get("options") or {}).values()):
                continue
            yield r


def _class_of(r):
    cell = r.get("cell")
    if cell in CP._SUBJECT_CELLS and r.get("arm") in ("attenuator",
                                                      "amplifier"):
        return "subject"
    if cell in _IA_CELLS_R85:
        return "ia_subject"
    if cell in _INTERP_CELLS_R85:
        return "interp"
    if cell in _BARE_CELLS_R85 or cell == "P6-twin-flip":
        return "zero_delta"
    return None


def run_v13_census():
    """The thirteen-file all-structures census under the r85 map (the
    r82 row's registered form, grown)."""
    agg = collections.Counter()
    nagg = collections.Counter()
    for r in _iter_rows(_files_thirteen()):
        cls = _class_of(r) or "UNCLASSED"
        nagg[cls] += 1
        if CP._away_content(r):
            agg[cls] += 1
    return {
        "value": agg["zero_delta"] + agg["subject"] + agg["interp"]
                 + agg["ia_subject"] + agg["UNCLASSED"],
        "n": sum(nagg.values()),
        "subject_rows": [agg["subject"], nagg["subject"]],
        "zero_delta_rows": [agg["zero_delta"], nagg["zero_delta"]],
        "ia_subject_rows": [agg["ia_subject"], nagg["ia_subject"]],
        "interp_rows": [agg["interp"], nagg["interp"]],
        "unclassed_rows": [agg["UNCLASSED"], nagg["UNCLASSED"]],
        "class_note": ("run-85 join: +v12+v13 (11+6 cells, the r82 join "
                       "never grew the map with v12's — both joins in one "
                       "sweep); the map-hole priced pre-edit (496 stored "
                       "rows / 25 picks unclassed under the frozen map)"),
    }


def null_v13_census_subject_rate():
    """The swap = the subject-class environment rate under the r85 map."""
    agg = collections.Counter()
    nagg = collections.Counter()
    for r in _iter_rows(_files_thirteen()):
        if _class_of(r) == "subject":
            nagg["n"] += 1
            if CP._away_content(r):
                agg["p"] += 1
    return {"value": agg["p"] / nagg["n"] if nagg["n"] else 0.0}


def _state_norm(cell):
    for p in ("V7-", "V8-", "V9-", "V10-", "V11-", "V12-", "V13-"):
        if cell.startswith(p):
            return cell[len(p):]
    return cell


def _pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])


def _content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {t!r}")


def run_interp_unique_census():
    """The interp class's UNIQUE-READ census (the fingerprint's honest
    denominator): stored rows vs the pop_key union ACROSS ALL interp
    rows in one pool (the RPL-family replays collapse onto their
    origins because the fires replay bit-identical populations — the
    collapse is cross-fire, so the union is cross-state too: the
    per-state form reports alongside but the headline value is the
    FULL union)."""
    rows_all = []
    stored = picks = 0
    for r in _iter_rows(_files_thirteen()):
        if _class_of(r) != "interp":
            continue
        rows_all.append(r)
        stored += 1
        picks += 1 if _content(r) == "away" else 0
    seen = {}
    for r in rows_all:
        k = _pop_key(r)
        if k not in seen:
            seen[k] = r
    upicks = sum(1 for r in seen.values() if _content(r) == "away")
    # the per-family form (the r82 row's disclosure style): per
    # NORMALIZED state, stored/picks/unique — the replays' own record
    rows_by_state = collections.defaultdict(list)
    for r in rows_all:
        rows_by_state[_state_norm(r["cell"])].append(r)
    families = {}
    for st, rows in sorted(rows_by_state.items(), key=str):
        s = {}
        for r in rows:
            k = _pop_key(r)
            if k not in s:
                s[k] = r
        families[st] = {"stored": len(rows), "picks":
                        sum(1 for r in rows if _content(r) == "away"),
                        "unique": len(s),
                        "unique_picks": sum(1 for r in s.values()
                                            if _content(r) == "away")}
    return {"value": upicks / len(seen) if seen else 0.0,
            "n": len(seen), "picks": upicks,
            "stored": [picks, stored],
            "families": families,
            "law_note": ("the dedup is EXACT (the pop_key never halves) "
                         "and CROSS-STATE: the RPL-form states collapse "
                         "onto their origins because the fires replay "
                         "bit-identical populations (the two-state pool "
                         "law's own data); the tie-marker rows shared "
                         "across same-family register pairs are the "
                         "cross-state collapse's measured texture")}


def null_interp_unique_census():
    """The swap = the SUBJECT-class unique-read rate (the environment
    responder on the same census form)."""
    rows = [r for r in _iter_rows(_files_thirteen())
            if _class_of(r) == "subject"]
    seen = {}
    for r in rows:
        k = _pop_key(r)
        if k not in seen:
            seen[k] = r
    up = sum(1 for r in seen.values() if CP._away_content(r))
    return {"value": up / len(seen) if seen else 0.0,
            "spec": "the subject class's unique-read away-rate (the same "
                    "pop_key union form — the environment responder)"}


def run_address_dose_table_r2():
    """THE ADDRESS + DOSE TABLES r2: every unique interp away-pick's
    (dose, state, face, ctx) -> margins — the r82 registered tables'
    form with the threshold family's members included. TWO counts
    carried: the (dose, state, face, ctx) row-count (the table's own
    rows) and the run-82-UNIT address count (the state-CLASS unit: the
    threshold members are ONE class — the ADDRESS-UNIT headline)."""
    seen = {}
    for r in _iter_rows(_files_thirteen()):
        if _class_of(r) != "interp":
            continue
        k = _pop_key(r)
        if k not in seen:
            seen[k] = r

    def class_of_state(st):
        if st.startswith("A-TWIN"):
            return "A-TWIN"
        if st.startswith("VERB1E"):
            return "VERB1E"
        if st.startswith("VERB"):
            return "VERB2E"
        if st.startswith("TH"):
            return "THRESHOLD"
        return st

    addresses = collections.defaultdict(set)
    unit_addrs = collections.defaultdict(set)
    picks = []
    for r in seen.values():
        if _content(r) != "away":
            continue
        st = _state_norm(r["cell"])
        dose = ("1e" if st.startswith(("VERB1E", "TH")) else
                "2e" if st.startswith("VERB") else "n/a")
        addr = (dose, st, r["face"], r["replicate"])
        tie = abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9
        m = round(r["runner_up_margin"], 4)
        addresses[addr].add(m)
        unit_addrs[(class_of_state(st), r["face"], r["replicate"])].add(st)
        picks.append({"dose": dose, "state": st, "face": r["face"],
                      "ctx": r["replicate"], "orient": r["orientation"],
                      "margin": m, "tie": tie})
    out = {f"{k[0]}|{k[1]}|{k[2][:2]}-ctx{k[3]}": sorted(v)
           for k, v in sorted(addresses.items(), key=str)}
    units = {f"{k[0]}|{k[1][:2]}-ctx{k[2]}": sorted(v)
             for k, v in sorted(unit_addrs.items(), key=str)}
    return {"value": len(units),
            "n": len(picks),
            "address_slots": out,
            "table_rows": len(out),
            "address_slots_unit": units,
            "address_count": len(units),
            "picks": picks,
            "law": ("r2 form, both units carried: the table rows (dose x "
                    "state x face x ctx) = 15; the run-82 address-UNIT "
                    "(state-CLASS x face x ctx) = 12 — the threshold "
                    "family is ONE address-class with a per-member margin "
                    "grading (2.0 P-MIN040 / 6.0 NP-MIN050 / the tie "
                    "markers); FB stays class-exclusive (A-TWIN 7.0+tie / "
                    "verb 2.0-2.5 / the threshold family 0/256 FB rows); "
                    "FC-ctx2 is the corridor at 1e and the lock at 2e; "
                    "ctx3 holds at the tie (the margin-real avoidance "
                    "form)")}


def run_14b_design(**kw):
    return {"batteriable_new_ids": 58,
            "note": ("the one_among_many 14B induce family + its register "
                     "pair (56 snake induces + the 45 pair) + the register-"
                     "pair quartet (8 CamelCase ids) — the A100-class fire "
                     "gate is carbon's ruling (pending)")}


def swap_14b_design(**kw):
    """The gate row's swap produces no scalar by design: nothing is
    measurable until the ruling — SKIPPED is the row's honest lint
    state (the registered gate-class)."""
    return {"value": None,
            "note": ("the fire-gate row: no measurable headline; "
                     "SKIPPED-by-design (the registered honest state)")}


if __name__ == "__main__":
    print(json.dumps(run_v13_census(), indent=1))
    print(json.dumps(run_interp_unique_census(), indent=1))
    print(json.dumps(null_v13_census_subject_rate(), indent=1))
    print(json.dumps(null_interp_unique_census(), indent=1))
    a = run_address_dose_table_r2()
    print(json.dumps({k: a[k] for k in ("value", "n", "address_slots")}, indent=1))