"""check-r123-final-gate.py — the run-123 final gate (the self-bootstrap
form: landed AFTER the r123 content commit 212164d, committing last per
the registered r114 pattern). THE D78 RULE: the gate is an instrument of
its RUN, not of the repo — every needle re-derives the run's own landing
state (claims 104, the r123 entry's anchor geometry, the sweep-25
record's certificate, the orphan adoption's instrument suite, the
release pin, the handoff block, the tree). Cross-run continuity is NOT
this file's business: the run's own checks (lint-r123 et al.) already
re-derived the invariants at landing time."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("GREEN " if cond else "RED ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
rec = json.load(open(f"{REP}/sources/battery-runner/results/r122-watch-sweep25.json"))

# G1: the content commit is IN HISTORY (the r119 rev-2 form: the gate
# reads the landing commit from history, not the uncommitted tree; the
# tip read is the rev-1 defect class — the r122 rev-disclosure's form)
r = subprocess.run(["git", "log", "--oneline", "-6"], cwd=REP,
                   capture_output=True, text=True)
log_lines = r.stdout.splitlines()
check("G1 the r123 content commit 212164d in history",
      any(l.startswith("212164d") for l in log_lines),
      log_lines[0][:60])

# G2: the tree is clean (the bootstrap state: this gate file itself
# lands at ITS OWN commit — the one RED expected at the bootstrap read
# was G3's untracked-gate leg, cleared at the gate's commit per the
# r114/r122 precedent)
r2 = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                    capture_output=True, text=True)
tracked_dirty = [l for l in r2.stdout.splitlines()
                 if l.strip() and not l.startswith("??")]
untracked = [l for l in r2.stdout.splitlines()
             if l.startswith("??")]
check("G2 the tree carries NO uncommitted tracked changes",
      not tracked_dirty, str(tracked_dirty))
# the gate's bootstrap-state witness, two-sided (the rev-2 form):
# EITHER the bootstrap read (the gate file itself untracked, nothing
# else) OR the post-bootstrap tip (fully clean); any OTHER untracked
# entry is a foreign presence.
check("G3 the untracked set is {} or exactly THIS gate "
      "(the bootstrap witness, both states honest)",
      (len(untracked) == 0) or
      (len(untracked) == 1 and
       "check-r123-final-gate" in untracked[0]),
      "; ".join(untracked)[:80])

# G4: the claims register (the run's own arithmetic)
check("G4 claims rows==104, the r123 row on top",
      len(claims) == 104 and claims[-1]["name"] ==
      "battery-P6-r123-sweep25-crash-orphan-recovery-release-fire"
      and claims[-1]["run"] == "r123", str(len(claims)))
check("G5 the sha chain's tail", claims[-1]["sha_prev"] == "7f0a6d56f7728e66"
      or claims[-1]["sha_prev"].startswith("7f0a6d56f772"),
      claims[-1]["sha_prev"])

# G6: the sweep-25 record's registered form
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G6 the record's census arithmetic 36", s == c["total"] == 36, str(s))
check("G7 the record's counters 122/25/19",
      rec["run"] == 122 and rec["sweep_n"] == 25
      and rec["maintenance_read_n"] == 19, "")
check("G8 org exactly 0/0 at 5,136", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("G9 the epoch chain", rec.get("epoch_chain_equal") is True, "")
check("G10 the tokenhead certificate",
      rec.get("tokenhead_certificate_holds") is True, "")
check("G11 the r121 chain member joined",
      rec.get("new_legs_r121_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")

# G12: the NOTES entry's anchor geometry (the D82-adapted form)
needle122 = ("# 2026-10-15, research cron run 122 (~10:2x-11:2x AEDT) "
             "\u2014 SWEEP-24 + D82 +\n").encode()
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
check("G12 the r121 poison state count==2 (D82, live)",
      data.count(needle121) == 2, str(data.count(needle121)))
check("G13 the r122 anchor count==1",
      data.count(needle122) == 1, str(data.count(needle122)))
pos123 = data.find(b"# 2026-10-15, research cron run 123")
pos122 = data.find(needle122)
check("G14 the r123 entry above the r122 heading",
      0 < pos123 < pos122, f"{pos123} < {pos122}")
check("G15 the temporal line verbatim in the entry",
      b"3h 59m" in data[pos123:pos122] and
      b"elapsed since last entry" in data[pos123:pos122], "")

# G16: HANDOFF carries the r123 block at its top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G16 the HANDOFF r123 block at top",
      hd.startswith(b"# 2026-10-15, research cron run 123") and
      hd.count(b"research cron run 123") >= 1, "")

# G17: the release pin + the orphan suite + the producers all committed
arts = ["sources/battery-runner/results/r122-watch-sweep25.json",
        "sources/battery-runner/results/r122-headline.json",
        "sources/battery-runner/watch-sweep25-r122.py",
        "sources/battery-runner/prefire-sweep25-r122.py",
        "sources/battery-runner/append-notes-r123.py",
        "sources/battery-runner/lint-r123.py",
        "sources/harness-probe/sweep-2026-10/pin-2608.22752-release.md"]
ok = all(os.path.exists(f"{REP}/{a}") and os.path.getsize(f"{REP}/{a}") > 200
         for a in arts)
check("G17 all run artifacts present nonzero", ok, "")

# G18: the artifacts are TRACKED (committed, not just on disk)
r3 = subprocess.run(["git", "ls-files", "--error-unmatch"] + arts,
                    cwd=REP, capture_output=True, text=True)
check("G18 all artifacts tracked in git", r3.returncode == 0,
      r3.stderr.strip()[:80])

print("\nFINAL GATE:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)