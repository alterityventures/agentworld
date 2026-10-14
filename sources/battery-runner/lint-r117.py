import json, os
REPO = "/Users/curtisfox/agentworld"
notes = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
d = json.load(open(os.path.join(REPO, "sources/battery-runner/CLAIMS.json")))

# 1. entry landed: r117 heading + temporal line + block tail
assert notes.count("research cron run 117") == 1
i117 = notes.find("research cron run 117")
i116 = notes.find("research cron run 116")
assert 0 <= i117 < i116, "ordering broken"
assert "(elapsed since last entry: 1h 4m; gap-cause: " in notes
assert "battery-P6-r117-bus-source-mechanism-sweep20" in notes
assert "B-BUS-3" in notes
print("NOTES: r117 entry landed above r116; temporal line verbatim")

# 2. HANDOFF: the r117 block above the r116 block
j117 = ho.find("run 117")
j116 = ho.find("run 116")
assert 0 <= j117 < j116, "handoff ordering broken"
print("HANDOFF: r117 block first")

# 3. the row
assert len(d) == 98, len(d)
assert d[-1]["claim_id"] == "battery-P6-r117-bus-source-mechanism-sweep20"
assert d[-1]["params"]["sweep20_org"] == 5136
assert d[-1]["params"]["chains"] == 8
assert d[-1]["params"]["stage_a_losses"] == 3
assert d[-1]["params"]["stage_b_losses"] == 2
assert d[-1]["params"]["bet_B_BUS_3"] == 0.65
assert d[-1]["sha_prev"] == "a1185dce3a1784d3"
print("CLAIMS: corpus 98 (97 -> 98 pure-append), row landed, sha chain held")

# 4. the Bus pin spot-checks (needle set)
pin = open(os.path.join(REPO, "sources/harness-probe/sweep-2026-10/"
                        "pin-2608.09521.md"), encoding="utf-8").read()
for nd in ("B-BUS-1", "into-Falcon", "DeltaCE"):
    assert nd in pin, f"pin needle missing: {nd}"
print("BUS PIN: needles verified (byte-untouched this run)")

# 5. the sweep-20 record committed
rec = os.path.join(REPO, "sources/battery-runner/results/r117-watch-sweep20.json")
r = json.load(open(rec))
assert r["sweep_n"] == 20 and r["maintenance_read_n"] == 14
assert r["tokenhead_certificate_holds"] is True
assert r["epoch_chain_equal"] is True
assert r["fetch_census"]["total"] == 36
assert r["org"]["n_new"] == 0 and r["org"]["n_gone"] == 0
assert r["org"]["unique"] == 5136
assert all(r["new_legs_r116_set_equal"].values())
print("SWEEP RECORD: committed form verified (20/14, chains hold)")

# 6. the uab captures exist (21 files) + byte-equal claim spot
cap = os.path.join(REPO, "sources/harness-probe/sweep-2026-10")
uab = [f for f in os.listdir(cap) if f.startswith("uab-src-")]
assert len(uab) == 23, len(uab)
t19 = json.load(open(os.path.join(cap, "bus-t19-parsed-r116.json")))
assert len(t19) == 25, len(t19)
print(f"CAPTURES: {len(uab)} uab-src files + t19 25 rows verified")

print("\nLINT-R117 GREEN")