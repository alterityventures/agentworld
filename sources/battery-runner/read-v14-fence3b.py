"""read-v14-fence3b.py — RUN 87: the fence trio's OWN away rows
(the 3B references in the v14 fire) + the 14B non-forced faces'
structure — the pairs' diffs keyed at FB ctx0-3 (the committed A-
TWIN address is FB-c0; the 14B diffs sit at FB c0/c1/c2/c3 — the
REGISTER-PAIR diffs are NOT away-picks at all: they are NEITHER-vs-
TOWARD reads). The membrane check: A-TWIN FB 0.375 = the committed
3/8; VERB-TWIN 0.25/0.25 = the committed dose-table rows."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


# the fence trio's FB/FC away rows (the committed form re-derived)
for cell in ("V14-A-TWIN-RPL", "V14-VERB-TWIN"):
    away_rows = [(r["item_id"].split("-")[-4:], r["choice"],
                  round(r["runner_up_margin"], 2))
                 for r in d["rows"]
                 if r["cell"] == cell
                 and r["face"] in ("FB-negated", "FC-forced")
                 and content(r) == "away"]
    print(cell, "away rows:", len(away_rows))
    for a in away_rows:
        print("   ", a)

# the away-picks' margins on the fence trio (the committed margins
# reproduce? A-TWIN 7.0 x2, VERB 2.0 x4)
for cell in ("V14-A-TWIN-RPL", "V14-VERB-TWIN"):
    ms = [round(r["runner_up_margin"], 2) for r in d["rows"]
          if r["cell"] == cell and content(r) == "away"]
    print(cell, "margins:", sorted(ms))

# the fidelity pair's OWN rows: the 14B P81-BS + OAM-Q0 at bf16 —
# their FB/FC face away-rates (the bands' own record)
sf = d["arm_stats"]["state_faces"]
for lb in ("RQ-P81-BS", "OAM-Q0"):
    print(lb, "FB:", sf[lb]["FB-negated"], "FC:",
          sf[lb]["FC-forced"]["away_rate"])