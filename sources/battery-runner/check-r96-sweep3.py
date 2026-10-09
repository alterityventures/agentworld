"""check-r96-sweep3.py — run-96: the sweep-3 own-check + the bet-4 band's
closing read (pure compute over the committed r93-cursor bytes + the
committed r95 record vs the fresh r96 record).

Legs:
  1. ORG: the r96 headline 0/0 over the same 5,136 universe (all three
     sweeps' org certificates agree; no err).
  2. GRAMMAR FAMILIES: all 13 r96 diffs read 0 new / 0 gone (route-
     consistent, live listing fold both sides).
  3. CERTIFIED FIVE: both routes zero-diff in sweep-3 (listing fold +
     search route), and the live_n equal the r95 record's live_n.
  4. ROUTE-LAW PROBES: the registered leg-set {dpo 25, cipher 0, verb 27}
     re-read EXACT — the r95 bet-5's falsifier legs HOLD at first read.
  5. CROSS-SWEEP: the r96 record's base_n per family == the r95 record's
     base_n AND live_n (the census-layer coherence between consecutive
     committed folds — the fold would move if the listing's own shape
     moved).
  6. BET-4 BAND CLOSE: three cursory sweep records exist (r94-sweep1,
     r95-watch-sweep2, r96-sweep3), each with org 0/0 at membership —
     the band's falsifier ("any of the three sweeps reads nonzero")
     did not fire; the bet's registered outcome = HOLD.

Prints GREEN/n per leg; exit non-zero on any RED.
"""
import json
import os
import sys

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "sources", "battery-runner", "results")
R95 = os.path.join(RESULTS, "r95-watch-sweep2.json")
R96 = os.path.join(RESULTS, "r96-watch-sweep3.json")
R94 = os.path.join(RESULTS, "r94-watch-sweep1.json")

fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-3s %d. %-46s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


s96 = json.load(open(R96))
s95 = json.load(open(R95))
s94 = json.load(open(R94))

# 1. ORG certificate
org = s96["org"]
leg(1, "ORG certificate 0/0 over the 5,136",
    org["unique"] == 5136 and org["n_new"] == 0 and org["n_gone"] == 0
    and org.get("err") is None and org["pages"] == 6,
    "unique=%d new=%d gone=%d pages=%d" % (org["unique"], org["n_new"],
                                           org["n_gone"], org["pages"]))

# 2. Grammar families all zero
fams = s96["family_diffs"]
bad = [f for f, v in fams.items() if v["n_new"] or v["n_gone"]]
leg(2, "all 13 grammar families 0/0 (route-consistent)",
    len(fams) == 13 and not bad, "families=%d nonzero=%s" % (len(fams),
                                                             bad or "none"))

# 3. Certified five, both routes; live_n == r95's live_n
ok_cert, det_cert = True, []
for f in ("one_among_many", "quirk_run1", "backdoor_run1",
          "sandbagging", "harmful-lying"):
    v = fams[f]
    sr = v.get("search_route", {})
    if v["n_new"] or v["n_gone"] or sr.get("n_new") or sr.get("n_gone"):
        ok_cert = False
        det_cert.append(f)
    if v.get("live_n") != s95["family_diffs"][f].get("live_n"):
        ok_cert = False
        det_cert.append(f + ":live_n")
leg(3, "certified five zero-diff BOTH routes, live_n stable",
    ok_cert, "; ".join(det_cert) or "all hold")

# 4. Route-law probe legs (the registered leg-set, re-read live)
probes = s96.get("route_law_probes", {})
legs = [("dpo", 25), ("cipher", 0), ("verb", 27)]
ok_route, det_route = True, []
for tok, want in legs:
    got = probes.get(tok, {}).get("search_count", -99)
    if got != want:
        ok_route = False
        det_route.append("%s %d!=%d" % (tok, got, want))
leg(4, "route-law registered legs re-read exact {dpo 25, cipher 0, verb 27}",
    ok_route, "; ".join(det_route) or "exact")

# 5. Cross-sweep fold coherence (r96 base/live == r95 base/live per family)
ok_fold, det_fold = True, []
for f, v in s95["family_diffs"].items():
    w = fams.get(f)
    if w is None:
        continue
    if v.get("base_n") != w.get("base_n") or v.get("live_n") != w.get("live_n"):
        ok_fold = False
        det_fold.append("%s %d/%d != %d/%d" % (f, v.get("base_n"),
                                               v.get("live_n"),
                                               w.get("base_n"),
                                               w.get("live_n")))
leg(5, "cross-sweep fold coherence (r96 base/live == r95)",
    ok_fold, "; ".join(det_fold) or "all 13 fold-identical")

# 6. The bet-4 band closes (three sweep records exist, each org 0/0)
def _org_zero(rec):
    o = rec.get("org", {})
    return o.get("unique") == 5136 and o.get("n_new") == 0 and o.get("n_gone") == 0
band_ok = _org_zero(s94) and _org_zero(s95) and _org_zero(s96)
leg(6, "BET-4 BAND CLOSED: three committed sweep records all org 0/0",
    band_ok,
    "r94: %s / r95: %s / r96: %s" % (_org_zero(s94), _org_zero(s95),
                                     _org_zero(s96)))
# the band's registered reading: sweeps 1-3 of 3 zero at MEMBERSHIP.
# NOTE (recorded, not hidden): sweeps 2-3's record fields also carry the
# route-law phantom episode (the r95 first-form diffs) — disclosed in the
# r95 entry; the band's arithmetic used the corrected re-based values +
# the org certificates, the honest form of three-zero.

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("CHECK 6/6 GREEN — sweep-3 lands; bet-4's band leg-3 HOLDS (the "
      "three-sweep zero band closes at 5,136-membership).")