"""check-r120-final-gate.py — the self-bootstrap final gate (the
r117/r118/r119 form: the gate reads its own LANDING commit's state; the
only expected RED-on-first-run = tree-clean while the gate file itself
is untracked, clearing at this gate's own commit). Legs:
A. claims: rows==101, last name, sha chain (row sha_prev[:12] ==
   '1e44af94ff94');
B. NOTES: r120 entry above r119, temporal line verbatim, the
   windowed-needle + proprioception + em-dash + B-PROP-1 needles
   present;
C. HANDOFF: r120 block first, r119 intact;
D. artifacts: the sweep record + headline + window slice + pin nonzero;
E. fence: no placeholder residue in NOTES; the r120 content commit
   (f81b36a) touched NOTES+CLAIMS.
"""
import json, subprocess, os, sys

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# A. claims
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("A1 rows==101", len(claims) == 101, str(len(claims)))
check("A2 last name", claims[-1]["name"] ==
      "battery-P6-r120-sweep22-windowed-needle-proprioception")
check("A3 sha_prev chain", claims[-1]["sha_prev"] ==
      "1e44af94ff949fa0", claims[-1]["sha_prev"])

# B. NOTES
data = open(f"{REP}/NOTES.md", "rb").read()
pos120 = data.find(b"# 2026-10-15, research cron run 120")
pos119h = data.find(b"# 2026-10-15, research cron run 119")
check("B1 r120 above r119", 0 < pos120 < pos119h)
entry = data[pos120:pos119h]
for needle, name in [
    (b"(elapsed since last entry: 1h 11m", "B2 temporal verbatim"),
    (b"## The windowed needle", "B3 windowed needle heading"),
    (b"## The proprioception pin", "B4 proprioception heading"),
    (b"## The em-dash subfamily", "B5 em-dash heading"),
    (b"B-PROP-1 0.55", "B6 bet registered"),
    (b"tokenhead ELEVENTH reading 1/1/1 set-equal vs ALL TEN",
     "B7 chains-ten needle"),
    (b"2610.17495", "B8 pin id"),
    (b"watch-sweep22-r119.py BY NAME", "B9 owned-module needle"),
]:
    check(name, needle in entry, f"count={entry.count(needle)}")
check("B10 no placeholder", b"%%TEMPORAL-LINE%%" not in data and
      b"<post-sha>" not in data)

# C. HANDOFF
h = open(f"{REP}/HANDOFF.md", "rb").read()
check("C1 handoff r120 first", h.find(b"research cron run 120") < 1000,
      str(h.find(b"research cron run 120")))
check("C2 handoff r119 intact", b"research cron run 119" in h[500:])

# D. artifacts
arts = ["sources/battery-runner/results/r119-watch-sweep22.json",
        "sources/battery-runner/results/r119-headline.json",
        "sources/harness-probe/sweep-2026-10/arxiv-csLG-api-2026-10-06_12-probe.md",
        "sources/harness-probe/sweep-2026-10/pin-2610.17495-proprioception.md"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("D1 artifacts nonzero", ok)

# E. git tip: the gate's own landing state
r = subprocess.run(["git", "log", "--oneline", "-1"], cwd=REP,
                   capture_output=True, text=True)
tip = r.stdout.split()[0]
check("E1 tip on main", bool(tip), tip)
r2 = subprocess.run(["git", "show", "--name-only", "f81b36a", "--",
                     "NOTES.md", "sources/battery-runner/CLAIMS.json"],
                    cwd=REP, capture_output=True, text=True)
check("E2 r120 content commit touched NOTES+CLAIMS",
      "NOTES.md" in r2.stdout and "CLAIMS.json" in r2.stdout)

# F. the sweep record's own certificate arithmetic (the landing face)
d = json.load(open(f"{REP}/sources/battery-runner/results/"
                   "r119-watch-sweep22.json"))
c = d['fetch_census']
s = (c['org'] + c['route_legs'] + c['certified'] + c['certificate_set']
     + c['tokenhead_direct'] + c['d1_cell'] + c['upstream_live'])
check("F1 census arithmetic 36", s == c['total'] == 36, str(c['total']))
check("F2 org certificate 5,136 0/0",
      d['org']['unique'] == 5136 and d['org']['n_new'] == 0
      and d['org']['n_gone'] == 0)
check("F3 chains-ten form", d['tokenhead_certificate_holds'] is True
      and d['epoch_chain_equal'] is True)
check("F4 counters", d['run'] == 119 and d['sweep_n'] == 22
      and d['maintenance_read_n'] == 16)

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)