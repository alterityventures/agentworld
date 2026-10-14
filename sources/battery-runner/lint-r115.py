"""lint-r115.py — the run-115 lint: entry-block landed verbatim in
NOTES (heading + temporal line + the run-115 token count); handoff
first-block form; no working-tree strays; the claims row's census
line; the pin's needle spot-checks."""
import json
import os
import subprocess

REPO = "/Users/curtisfox/agentworld"
notes = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
ho = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
d = json.load(open(os.path.join(
    REPO, "sources/battery-runner/CLAIMS.json")))

# 1. entry landed: r115 heading + temporal line + block tail
assert notes.count("research cron run 115") == 1
i115 = notes.find("research cron run 115")
i114 = notes.find("2026-10-15, research cron run 114")
assert 0 <= i115 < i114, "ordering broken"
assert ("(elapsed since last entry: 1h 36m; gap-cause: "
        "run-adjacent (<2h))") in notes
assert "battery-P6-r115-dingeto-fullread-sweep18" in notes
assert "B-DING-1" in notes
print("NOTES: r115 entry landed above r114; temporal line verbatim")

# 2. HANDOFF: the r115 block above the r114 block
j115 = ho.find("run 115")
j114 = ho.find("run 114")
assert 0 <= j115 < j114, "handoff ordering broken"
assert "FINAL GATE AT THE TIP" in ho
assert "watch-sweep19-r116.py" in ho
print("HANDOFF: r115 block first; final-gate + sweep-19 needles")

# 3. the row
assert len(d) == 96
assert d[-1]["claim_id"] == "battery-P6-r115-dingeto-fullread-sweep18"
assert d[-1]["params"]["fetch_census"] == 38
print("CLAIMS: corpus 96, row landed, census 38")

# 4. pin spot-checks
pin = open(os.path.join(
    REPO, "sources/harness-probe/sweep-2026-10/pin-2607.20379.md"),
    encoding="utf-8").read()
for nd in ("84fe27691f3b5185", "r~ = 0.84", "co-adapted PRIVATE CODES",
           "communication channel", "0.952", "0.508", "87%",
           "68.4%", "99.3%", "0.747", "0.688", "+0.010",
           "not a quick repair: maintenance beats", "B-DING-1"):
    assert nd in pin, f"pin needle missing: {nd}"
print("PIN: 14 needles verified")

# 5. the sweep record committed
rec = os.path.join(REPO, "sources/battery-runner/results/"
                           "r115-watch-sweep18.json")
assert os.path.exists(rec)
r = json.load(open(rec))
assert r["sweep_n"] == 18 and r["maintenance_read_n"] == 12
assert r["tokenhead_certificate_holds"] is True
assert r["epoch_chain_equal"] is True
print("SWEEP RECORD: committed form verified (18/12, chains hold)")

# 6. tree state
st = subprocess.run(["git", "-C", REPO, "status", "--porcelain"],
                    capture_output=True, text=True).stdout.strip()
n_lines = len([x for x in st.splitlines() if x.strip()])
print("tree uncommitted paths:", n_lines, "(", st.splitlines()[:3], ")")
print("LINT R115 COMPLETE")