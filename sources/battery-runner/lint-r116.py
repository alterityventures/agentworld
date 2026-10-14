"""lint-r116.py — the run-116 lint: entry-block landed verbatim in
NOTES (heading + temporal line + the run-116 token count); handoff
first-block form; the claims row's continuation (corpus 97); the pin
(Bus) spot-checks + the new captures' needles.
"""
import json
import os

REPO = "/Users/curtisfox/agentworld"
notes = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
d = json.load(open(os.path.join(
    REPO, "sources/battery-runner/CLAIMS.json")))

# 1. entry landed: r116 heading + temporal line + block tail
assert notes.count("research cron run 116") == 1
i116 = notes.find("research cron run 116")
i115 = notes.find("research cron run 115")
assert 0 <= i116 < i115, "ordering broken"
assert "(elapsed since last entry: 1h 27m; gap-cause: " in notes
assert "battery-P6-r116-dingeto-release-probe-sweep19" in notes
assert "B-BUS-2" in notes
print("NOTES: r116 entry landed above r115; temporal line verbatim")

# 2. HANDOFF: the r116 block above the r115 block
j116 = ho.find("run 116")
j115 = ho.find("run 115")
assert 0 <= j116 < j115, "handoff ordering broken"
assert "FINAL GATE" in ho
print("HANDOFF: r116 block first")

# 3. the row
assert len(d) == 97, len(d)
assert d[-1]["claim_id"] == "battery-P6-r116-dingeto-release-probe-sweep19"
assert d[-1]["params"]["sweep19_org"] == 5136
assert d[-1]["params"]["bet_B_BUS_1"] == "resolved-failed"
assert d[-1]["sha_prev"] == "81f0e2e3f4030c37"
print("CLAIMS: corpus 97 (96 -> 97 pure-append), row landed, sha chain held")

# 4. the Bus pin spot-checks (the r111 pin retains the bet)
pin = open(os.path.join(
    REPO, "sources/harness-probe/sweep-2026-10/pin-2608.09521.md"),
    encoding="utf-8").read()
for nd in ("B-BUS-1", "into-Falcon", "DeltaCE"):
    assert nd in pin, f"pin needle missing: {nd}"
print("BUS PIN: needles verified (bet unchanged in place; the resolution lives in NOTES + the row)")

# 5. the sweep-19 record committed
rec = os.path.join(REPO, "sources/battery-runner/results/"
                           "r116-watch-sweep19.json")
assert os.path.exists(rec)
r = json.load(open(rec))
assert r["sweep_n"] == 19 and r["maintenance_read_n"] == 13
assert r["tokenhead_certificate_holds"] is True
assert r["epoch_chain_equal"] is True
assert r["fetch_census"]["total"] == 36
assert r["org"]["n_new"] == 0 and r["org"]["n_gone"] == 0
assert r["org"]["unique"] == 5136
assert len(r["new_legs_r115_set_equal"]) == 3
assert all(r["new_legs_r115_set_equal"].values())
print("SWEEP RECORD: committed form verified (19/13, chains hold)")

# 6. the parsed T19 + the captures exist
cap = os.path.join(REPO, "sources/harness-probe/sweep-2026-10")
for fn in ["bus-t19-parsed-r116.json", "uab-src-uab_bus.py",
           "uab-src-uab_eval.py", "uab-src-uab_train.py",
           "uab-src-uab_onboard.py", "uab-src-uab_data.py",
           "uab-src-uab_corpus.py", "uab-src-configs_default.yaml",
           "uab-src-README.md", "uab-src-scripts_02_extract_activations.py",
           "r116-dingeto-hf-papers.md", "r116-dingeto-site-bundle.js",
           "gh-hiskudn-r116.json", "gh-probe-r116.json",
           "r116-mbs-research-overview.md", "r116-mbs-lieworld-readme.md"]:
    assert os.path.exists(os.path.join(cap, fn)), fn
t19 = json.load(open(os.path.join(cap, "bus-t19-parsed-r116.json")))
assert len(t19) == 25, len(t19)
fals = [x for x in t19 if x["back"] == "F" and x["front"] != "F"]
assert all(x["delta_ce_nats"] < 0 for x in fals), "into-Falcon sign drift"
olmo_self = [x for x in t19 if x["back"] == "O" and x["front"] == "O"][0]
assert olmo_self["delta_ce_nats"] == 0.045
print("CAPTURES: bus-t19 25 rows + the into-Falcon sign + the O self row verified; 16 captures on disk")

print("\nLINT-R116 GREEN")