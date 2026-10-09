"""producer-r96.py — RUN 96: the sweep-3 row's producers (the lint's
import surface; the mechanism recomputes from the COMMITTED r96 sweep
record; the null = the frozen-5-term mirror)."""
import json
import os


_RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "results")
SWEEP = os.path.join(_RESULTS, "r96-watch-sweep3.json")


def run_watch_sweep3_r96(params=None, sweep=None, of=None, bet_ref=None):
    """The mechanism: recomputes the run-96 band-close headline from the
    committed r96 sweep record (the one-recompute rule, artifact-anchored:
    the live crawl's own committed bytes, never a stale scalar)."""
    rec = json.load(open(SWEEP))
    org = rec["org"]
    fams = rec["family_diffs"]
    fam_zero = all(v.get("n_new", 0) == 0 and v.get("n_gone", 0) == 0
                   for v in fams.values())
    cert = rec.get("certified_five_status", {})
    cert_ok = all(v["listing_fold"]["n_new"] == 0
                  and v["listing_fold"]["n_gone"] == 0
                  and v["search"]["n_new"] == 0
                  and v["search"]["n_gone"] == 0 for v in cert.values()) \
        and len(cert) == 5
    probes = rec.get("route_law_probes", {})
    route_ok = (probes.get("dpo", {}).get("search_count") == 25
                and probes.get("cipher", {}).get("search_count") == 0
                and probes.get("verb", {}).get("search_count") == 27)
    headline = int(org.get("n_new", -1) + org.get("n_gone", -1))
    return {"value": headline,
            "org": org,
            "families_all_zero": fam_zero,
            "certified_five_dual_zero": cert_ok,
            "route_law_legs_exact": route_ok,
            "band_sweeps": rec.get("sweep_n"),
            "basis": "committed-r96-sweep-record (results/"
                     "r96-watch-sweep3.json)",
            "spec": ("the band-close read: the org certificate 0/0 over "
                     "%d (the fourth consecutive read); all %d grammar "
                     "families route-consistent zero; the certified five "
                     "dual-route zero; the route-law legs {dpo 25, cipher "
                     "0, verb 27} exact — the bet-4 band's third leg"
                     % (org.get("unique", 0), len(fams)))}


def null_frozen_watch_r96(params=None, sweep=None, of=None, bet_ref=None):
    """The dumb mechanism: the frozen 5-term watchlist read as the org —
    by construction 0 diffs, blind to the grammar families AND the
    route-law probes (the coverage law's own blindness class)."""
    return {"value": 0,
            "basis": "frozen-5-term mirror (no world read at all; "
                     "0 by construction)",
            "spec": ("the mirror's zero is about the watchlist, not the "
                     "world: the 13 grammar families + the route-law "
                     "probe tokens are outside its covered slice "
                     "(35.7% coverage at the r94 census)")}


if __name__ == "__main__":
    m = run_watch_sweep3_r96()
    print("== run_watch_sweep3_r96 value:", m["value"])
    print("   families_all_zero:", m["families_all_zero"],
          "| certified_five_dual_zero:", m["certified_five_dual_zero"],
          "| route_law_legs_exact:", m["route_law_legs_exact"])
    print("== null_frozen_watch_r96 value:",
          null_frozen_watch_r96()["value"])