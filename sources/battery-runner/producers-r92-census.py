"""producers-r92-census.py — RUN 92: the FOURTEEN-FILE census JOIN
(the V14 populations enter the away-census; the run-85 join pattern's
FOURTH exercise) + the interp-unique recompute under the grown map +
the D-BW25 §3 fork's consumption row (the V14-S verdict's registered
read). claims-producers.py stays FROZEN (the r82 decision); ONE map
lineage: r78 -> r82 -> r85 -> r92 (this module imports the r85 module's
grown sets as its base).

Registered findings this run carries [run-92, NOTES entry same name]:
  1. THE FOURTEEN-FILE CENSUS: all-structures 109/2208 stored = 4.94%
     (was 102/1760 = 5.80% under the r85 map — the joined 14B reads are
     RELEASE-NEGATIVE: the floors' denominators grow, the floors hold).
     Per-class: subject 30/448 (unchanged) | ia_subject 0/128 (the
     floor's sixth population) | interp 79/1344 stored, UNIQUE 26/800
     (the fingerprint's honest denominator: +352 new unique reads, the
     unique away-pick count HELD at 26) | zero_delta 0/352 (the floor's
     own growth: +V14-BARE-RPL) | unclassed 0/0 (the map holds all rows).
  2. THE V14-S FORK'S CONSUMPTION (the D-BW25 §3 registered fork, the
     first non-cover in the battery's history): both registered branches
     presumed a release; the fire read NONE (0/176) — the fork's honest
     state is DECIDED-BY-NON-COVER, and its consequence is REDEDICATION:
     the release question-structure law is 3B-scale-claimed; the 14B
     datum certifies the AWAY-FLOOR's scale-extension (0/176) + the
     witnessed-negative form (the 3B fence trio reproduced bit-exact in
     the same fire — the detector was live and found nothing).
  3. THE FALSY-OR REPAIR [the run's artifact defect, repaired+
     disclosed]: producers-r87-14b.py:100 read the ZERO-DRIFT datum
     (mean_abs_drift 0.0, falsy) as missing via `(x or 1)` — the v14
     fence row's machine verdict read PASS (mechanism 2 vs null 3.0)
     where its own frozen expected_verdict says DUBIOUS-as-designed
     (3/3). Repaired this run; the row's verdict class RESTORED.
The swaps recomputed live from the committed rows BEFORE registration
(the run-79 rule) — this module's __main__ prints all four pairs.
"""
import json
import importlib.util
import os
from collections import Counter

_HERE = os.path.dirname(os.path.abspath(__file__))


def _cp():
    spec = importlib.util.spec_from_file_location(
        "claims-producers-r92", os.path.join(_HERE, "claims-producers.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _p85():
    spec = importlib.util.spec_from_file_location(
        "producers-r85-r92", os.path.join(_HERE, "producers-r85-census.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CP = _cp()
P85 = _p85()

V14_FILE = "battery-exec-2-stage2-p6-v14-results.json"

# ---- THE GROWN CLASS MAP (r85's sets + the v14 cells) -----------------
# The fence trio's replay cells ride the pool law: A-TWIN-RPL and
# VERB-TWIN are INTERP-class (their pop_keys collide with the committed
# V7/V8 populations, fence-key-verified 7/7 run-92); BARE-RPL is
# zero_delta. The V14B-* cells are the fire's own new 14B populations.
_INTERP_CELLS_R92 = set(P85._INTERP_CELLS_R85) | {
    "V14-A-TWIN-RPL", "V14-VERB-TWIN",
    "V14B-OAM-Q0", "V14B-OAM45-BS", "V14B-OAM45-NOS",
    "V14B-RQ-NP81-BS", "V14B-RQ-NP81-NOS",
    "V14B-RQ-P82-BS", "V14B-RQ-P82-NOS",
    "V14B-RQ-P81-BS", "V14B-RQ-P81-NOS",
    "V14B-RQ-NP82-BS", "V14B-RQ-NP82-NOS"}
_IA_CELLS_R92 = set(P85._IA_CELLS_R85)
_BARE_CELLS_R92 = set(P85._BARE_CELLS_R85) | {"V14-BARE-RPL"}


def _files_fourteen():
    base = P85._files_thirteen()
    base.append(V14_FILE)
    assert len(base) == len(set(base)), "duplicate census files"
    return base


def _class_of(r):
    cell = r.get("cell")
    if cell in CP._SUBJECT_CELLS and r.get("arm") in ("attenuator",
                                                      "amplifier"):
        return "subject"
    if cell in _IA_CELLS_R92:
        return "ia_subject"
    if cell in _INTERP_CELLS_R92:
        return "interp"
    if cell in _BARE_CELLS_R92 or cell == "P6-twin-flip":
        return "zero_delta"
    return None


def _popkey(r):
    return (r.get("q"), json.dumps(r.get("options"), sort_keys=True),
            json.dumps(r.get("scores"), sort_keys=True), r.get("choice"))


def run_v14_census_join():
    """The fourteen-file all-structures census under the r92 map (the
    r85 row's registered form, grown). Headline = the stored rate."""
    agg = Counter()
    nagg = Counter()
    for r in P85._iter_rows(_files_fourteen()):
        cls = _class_of(r) or "UNCLASSED"
        nagg[cls] += 1
        if CP._away_content(r):
            agg[cls] += 1
    return {
        "value": (agg["zero_delta"] + agg["subject"] + agg["interp"]
                  + agg["ia_subject"] + agg["UNCLASSED"]) /
                 max(sum(nagg.values()), 1),
        "n": sum(nagg.values()),
        "subject_rows": [agg["subject"], nagg["subject"]],
        "zero_delta_rows": [agg["zero_delta"], nagg["zero_delta"]],
        "ia_subject_rows": [agg["ia_subject"], nagg["ia_subject"]],
        "interp_rows": [agg["interp"], nagg["interp"]],
        "unclassed_rows": [agg["UNCLASSED"], nagg["UNCLASSED"]],
        "class_note": ("run-92 join: +v14 (the fence trio = the pool "
                       "law's replay cells; the eleven V14B 14B "
                       "states = the fire's own populations; "
                       "thirteen -> fourteen files; ZERO unclassed "
                       "holds)")}


def null_v14_census_subject_pool():
    """The swap = the environment responder at the census layer: the
    SUBJECT class's own stored away-rate under the SAME grown map
    (the run-84 release-surface row's registered form, grown)."""
    agg = Counter()
    nagg = Counter()
    for r in P85._iter_rows(_files_fourteen()):
        if _class_of(r) == "subject":
            nagg["subject"] += 1
            if CP._away_content(r):
                agg["subject"] += 1
    n = nagg["subject"]
    return {"value": (agg["subject"] / n) if n else None,
            "spec": "the subject class's own stored away-rate under "
                    "the r92 grown map (the environment responder on "
                    "the same form)"}


def run_v14_interp_unique():
    """The interp-unique census under the r92 map (the r85 registered
    form's SECOND exercise): pop_key union. Headline = unique
    away-picks (the fingerprint's count); the unique-read count rides
    in-row (the corpus doubled; the release surface did not)."""
    pk_away = set()
    pk_all = set()
    stored = 0
    stored_away = 0
    for r in P85._iter_rows(_files_fourteen()):
        if _class_of(r) != "interp":
            continue
        stored += 1
        k = _popkey(r)
        pk_all.add(k)
        if CP._away_content(r):
            stored_away += 1
            pk_away.add(k)
    return {"value": len(pk_away),
            "n": len(pk_all),
            "stored_rows": stored,
            "stored_picks": stored_away,
            "note": ("the fingerprint's honest denominator under the "
                     "grown map: unique away-picks HELD vs the r85 "
                     "committed 26 while unique reads grew 448 -> "
                     "%d (the +v14 rows are NEW reads; the release "
                     "surface did not grow with them)" % len(pk_all))}


def null_v14_interp_unique_subjectpool():
    """The swap = the r85 row's registered null form: the SUBJECT
    class's own unique away-rate (pop_key union, the same form)."""
    pk_away = set()
    pk_all = set()
    for r in P85._iter_rows(_files_fourteen()):
        if _class_of(r) != "subject":
            continue
        k = _popkey(r)
        pk_all.add(k)
        if CP._away_content(r):
            pk_away.add(k)
    return {"value": (len(pk_away) / len(pk_all)) if pk_all else None,
            "spec": "the subject class's unique away-rate under the "
                    "r92 map (the environment's own uniqueness "
                    "profile; the r85 row's registered null class)"}


def run_v14_fork_consumption():
    """THE D-BW25 §3 FORK'S REGISTERED CONSUMPTION (the run-87-fire
    entry's registered priority 3): the fork's two branches presumed a
    release; the fire read NONE — value = the 14B direction-face
    away-rate (0.0 = the non-cover), the fork's honest state carried
    in-row: DECIDED-BY-NON-COVER + the rededication (the question-
    structure law is 3B-scale-claimed; the floor's scale-extension is
    the datum)."""
    d = CP._results(V14_FILE)
    n_dir = 0
    picks = 0
    for r in d.get("rows", []):
        if r.get("cell", "").startswith("V14B-") and r.get("face") in (
                "FB-negated", "FC-forced"):
            n_dir += 1
            if CP._away_content(r):
                picks += 1
    if not n_dir:
        return {"value": None,
                "spec": "no 14B direction rows on disk (post-fire gate)"}
    return {"value": picks / n_dir,
            "n": n_dir, "away_picks": picks,
            "note": ("the fork's non-cover form [mine]: neither "
                     "registered branch (same-address / scatter) "
                     "covers a no-release fire; the §3 fork's honest "
                     "output = the non-cover + the rededication — "
                     "the cross-scale question stays OPEN at "
                     "release-shaped trainings, the floor's "
                     "extension is the measured datum")}


def null_v14_fork_subjectdir():
    """The swap = the environment responder on the same form: the
    subject class's committed direction-face away-rate recomputed live
    (the r87 row's registered null class; 17/128 under the current
    map — the r87-registered 21/288 was the run-92 probe's OWN
    transcription defect, caught pre-registration)."""
    rows = 0
    picks = 0
    for r in P85._iter_rows(_files_fourteen()):
        if _class_of(r) != "subject":
            continue
        if r.get("face") not in ("FB-negated", "FC-forced"):
            continue
        rows += 1
        if CP._away_content(r):
            picks += 1
    if not rows:
        return {"value": None,
                "spec": "no committed subject direction-face rows"}
    return {"value": picks / rows,
            "spec": "the subject class's direction-face away-rate "
                    "(picks %d / rows %d) — the environment "
                    "responder on the same form" % (picks, rows)}


if __name__ == "__main__":
    for fn in (run_v14_census_join, null_v14_census_subject_pool,
               run_v14_interp_unique, null_v14_interp_unique_subjectpool,
               run_v14_fork_consumption, null_v14_fork_subjectdir):
        try:
            print(fn.__name__, json.dumps(fn(), default=str)[:280])
        except Exception as e:
            print(fn.__name__, "ERROR", repr(e)[:200])