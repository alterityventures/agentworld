"""producer-r97.py — RUN 97: the sweep-4 row's producers (the lint's
import surface; the mechanism recomputes from the COMMITTED r97 sweep
record; the null = the frozen-r96-form mirror — blind to the L3 leg
by construction)."""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(_HERE, "results")
SWEEP = os.path.join(RESULTS, "r97-watch-sweep4.json")


def run_watch_sweep4_r97(params=None, sweep=None, form=None, bet_ref=None):
    """The mechanism: recomputes the sweep-4 four-layer headline from the
    committed r97 sweep record (the one-recompute rule, artifact-anchored)."""
    rec = json.load(open(SWEEP))
    org = rec["org"]
    l2 = rec["family_diffs"]
    l3 = rec["residue_diffs"]
    l2_zero = all(v.get("n_new", 0) == 0 and v.get("n_gone", 0) == 0
                  for v in l2.values())
    l3_zero = all(v.get("n_new", 0) == 0 and v.get("n_gone", 0) == 0
                  for v in l3.values())
    cert = rec.get("certified_five", {})
    cert_ok = all(v["n_new"] == 0 and v["n_gone"] == 0
                  for v in cert.values()) and len(cert) == 5
    probes = rec.get("route_law_probes", {})
    route_ok = (probes.get("dpo", {}).get("search_count") == 25
                and probes.get("cipher", {}).get("search_count") == 0
                and probes.get("verb", {}).get("search_count") == 27)
    headline = int(org.get("n_new", -1) + org.get("n_gone", -1))
    return {"value": headline,
            "org": org,
            "l2_families_all_zero": l2_zero,
            "l3_residue_all_zero": l3_zero,
            "certified_five_zero": cert_ok,
            "route_law_legs_exact": route_ok,
            "sweep_n": rec.get("sweep_n"),
            "basis": "committed-r97-sweep-record (results/"
                     "r97-watch-sweep4.json)",
            "spec": ("the residue-inclusive sweep's four-layer read: the "
                     "org certificate 0/0 over %d (the FIFTH consecutive "
                     "read); all %d L2 grammar families zero; all %d L3 "
                     "residue classes zero (the residue-under-watch "
                     "FIRST leg); the certified five zero; the route-law "
                     "legs {dpo 25, cipher 0, verb 27} exact"
                     % (org.get("unique", 0), len(l2), len(l3)))}


def null_frozen_watch_r97(params=None, sweep=None, form=None, bet_ref=None):
    """The dumb mechanism: the frozen r96-form watch (13 families, no
    residue derivation) read as the org — 0 diffs, blind to the L3 leg
    AND the census-coherence (the coverage law's own blindness, the
    mirror certifying itself)."""
    return {"value": 0,
            "basis": "frozen-r96-form mirror (no L3 read at all; 0 by "
                     "construction)",
            "spec": ("the mirror's zero is about the 13-family watchlist, "
                     "not the world: the residue derivation's 15 classes "
                     "(3,302 ids) are outside its covered slice — the "
                     "L3 leg is the information the residue form adds")}


if __name__ == "__main__":
    m = run_watch_sweep4_r97()
    print("== run_watch_sweep4_r97 value:", m["value"])
    print("   l2:", m["l2_families_all_zero"], "| l3:",
          m["l3_residue_all_zero"], "| cert:", m["certified_five_zero"],
          "| route:", m["route_law_legs_exact"])
    print("== null_frozen_watch_r97 value:",
          null_frozen_watch_r97()["value"])