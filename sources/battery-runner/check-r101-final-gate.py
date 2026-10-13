"""check-r101-final-gate.py — RUN 101: the final gate (the r100
form, extended for the lane-sweep + aging classes). Re-reads every
gate at the CURRENT tip; prices the run's composition+ancestry+fence
legs. The pricing is CARRIED in the row's own record (the r100
form; the lint instrument is outside this repo's tracked surfaces).

Legs:
  1. the sweep-8 own-check GREEN (live re-read).
  2. the r101 entry check 10/10 GREEN (live re-read at the tip).
  3. the producer recompute: mech 24 / null 14 / D1 fired / bet6 13.
  4. the r100 gates regression: sweep-7 own-check GREEN (state-free);
     the r100 entry check + final gate carry corpus/span/derived pins
     that AGED at THIS run's append BY CONSTRUCTION — the SPAN-LAG
     law's measured census (the honest leg verifies the aging touched
     ONLY the registered classes: entry legs {4,5} [4 = SPAN: the
     seamA needle moved to r101; 5 = corpus] + gate legs {2,5,6}
     [2 = DERIVED child; 5 = corpus; 6 = DERIVED tail-pin]).
  5. CLAIMS.json = 83 rows; the r100 pre-row snapshot leg (first 81 =
     the r100 snapshot; the r100 row == 82nd byte-preserved via the
     snapshot chain).
  6. the r101 row: contract + pricing form in-record (run_fn /
     swap_fn / 0.4167 / the D1-decomposition verdict form).
  7. NOTES composition: one r101 heading; chain r100 < r101 < r97?
     NO — the ORDER: r101 ABOVE r100 (newest-first); chain = r99 <
     [insertion region] ... assert r101 < r100 and the seamA x1;
     temporal 3d-10h line in-block.
  8. ANCESTRY: HEAD descends from de63d92 (the r100 tip) AND the
     lane-sweep carrier 05b1106 is an ancestor of HEAD (the carrier
     leg — the r101 class's own form).
  9. the carrier record: r101-carriers.json present; the nine
     carried files' carrier-eq-live census recorded (6 equal / 3
     this-lane-repaired — the r100 D1-class's own closure leg).
 10. FENCE: OVERVIEW.md untouched vs 6be2e73; the fetch census = the
     committed records' own sum (26 sweep + 1 decomp = 27).
"""
import json
import os
import subprocess
import sys

REPO = "/Users/curtisfox/agentworld"
H = os.path.join(REPO, "herescratch")
fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-3s %2d. %-54s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=REPO)


# 1: the sweep-8 own-check (live re-read at the tip)
r1 = sh("python3", "sources/battery-runner/check-r101-sweep8.py")
leg(1, "sweep-8 own-check GREEN at the tip", r1.returncode == 0,
    r1.stdout.strip().splitlines()[-1][:90] if r1.stdout.strip() else "")

# 2: the r101 entry check 10/10 (live re-read)
r2 = sh("python3", "sources/battery-runner/check-notes-entry-r101.py")
leg(2, "r101 entry check 10/10 GREEN at the tip", r2.returncode == 0,
    r2.stdout.strip().splitlines()[-1][:90] if r2.stdout.strip() else "")

# 3: the producer recompute (the pricing form)
r3 = sh("python3", "sources/battery-runner/producer-r101.py")
ok3 = ("== run_sweep8_maintenance_r101 value: 24" in r3.stdout
       and "== null_cs_substring_r101 value: 14" in r3.stdout
       and "fired: True" in r3.stdout
       and "== run_bet6_byte_rows_r101 value: 13 / 13" in r3.stdout)
leg(3, "producer recompute: 24/14/fired/13-13 (gap 0.4167)", ok3,
    "mech=24 null=14 d1=fired bet6=13" if ok3 else r3.stdout[-120:])

# 4: the r100 gates regression [THE GATE-LAG/SPAN-LAG laws' live
# exercise, the r100 form's registered pattern]
r4a = sh("python3", "sources/battery-runner/check-r100-sweep7.py")
r4b = sh("python3", "sources/battery-runner/check-notes-entry-r100.py")
r4c = sh("python3", "sources/battery-runner/check-r100-final-gate.py")


def red_legs(proc):
    """Leg numbers ONLY from the failed-summary lines (each starts
    with whitespace + a bare integer + a name) — never detail text
    [the r101 gate's own first-draft parser swept numbers out of
    'n=82' details; repaired]."""
    out = []
    grab = False
    for l in (proc.stdout or "").splitlines():
        s = l.strip()
        if s.startswith("FAILED") and "legs:" in s:
            grab = True
            continue
        if grab:
            tok = s.split(" ")[0] if s else ""
            if tok.isdigit():
                out.append(tok)
    seen = []
    for t in out:
        if t not in seen:
            seen.append(t)
    return seen


aged_entry = red_legs(r4b)
aged_gate = red_legs(r4c)
# THE MEASURED AGING CENSUS [the span-lag law's r101 exercise]:
# entry: leg 4 = SPAN (seamA's needle moved to r101), leg 5 = CORPUS;
# final gate: leg 2 = DERIVED (the aged entry child), leg 5 = CORPUS,
# leg 6 = DERIVED (the tail-pin reads the r101 row now).
ok4 = (r4a.returncode == 0 and aged_entry == ["4", "5"]
       and aged_gate == ["2", "5", "6"])
leg(4, "r100 regression: sweep-7 GREEN; aging census exact", ok4,
    "sweep7=%d | entry aged %s (SPAN 4 + corpus 5) | final aged %s "
    "(DERIVED 2 + corpus 5 + DERIVED 6)"
    % (r4a.returncode, aged_entry, aged_gate))

# 5: the pure-append chain (the snapshot's two-leg form)
claims = json.load(open(REPO + "/sources/battery-runner/CLAIMS.json"))
pre100 = json.load(open(H + "/CLAIMS-pre-row100.json"))
pre101 = json.load(open(H + "/CLAIMS-pre-row101.json"))
# [the r101 gate's own first-draft arithmetic slip, repaired: the
# r100 row is pre101's own TAIL (pre101 82 rows = pre100's 81 + the
# r100 row); pre100[-1] is the r99 row. The chain asserts the r100
# row SEMANTICALLY across the chain, plus the byte-prefixes.]
ok5 = (len(claims) == 83 and len(pre101) == 82 and len(pre100) == 81
       and claims[:82] == pre101 and claims[:81] == pre100
       and pre101[:81] == pre100
       and pre101[-1] == claims[81]
       and claims[-1]["claim_id"]
       == "battery-P6-r101-sweep8-d1-subsequence")
leg(5, "CLAIMS 83; the 81->82->83 append chain byte-preserved", ok5,
    "n=%d pre101=%d prefix82=%s tail-cross=%s"
    % (len(claims), len(pre101), claims[:82] == pre101,
       pre101[-1] == claims[81]))

# 6: the r101 row + its own pricing form
row = claims[-1]
ok6 = (row["run_fn"] == "run_sweep8_maintenance_r101"
       and row["swap_fn"] == "null_cs_substring_r101"
       and "0.4167" in row["expected_verdict"]
       and row["params"]["fetch_census"] == 27)
leg(6, "the r101 row: contract + pricing form in-record", ok6,
    "run_fn=%s census=%s" % (row["run_fn"],
                             row["params"].get("fetch_census")))

# 7: NOTES composition at the tip
notes = open(REPO + "/NOTES.md", encoding="utf-8").read()
i100 = notes.index("# 2026-10-10, research cron run 100")
i101 = notes.index("# 2026-10-14, research cron run 101")
i97 = notes.index("## RUN-97 ENTRY MARKER")
seamA = notes.count("honored LIVE — all readers are files).\n\n"
                    "# 2026-10-14, research cron run 101")
block = notes[i101:i100]
ok7 = (notes.count("research cron run 101") == 1
       and i101 < i100 < i97 and seamA == 1
       and block.count("(elapsed since last entry: 3d 10h") == 1
       and "(<2h)))" not in block.split("(elapsed")[0])
leg(7, "NOTES: one r101 block above r100; seam x1; temporal line",
    ok7, "r101@%d r100@%d r97@%d seam=%d" % (i101, i100, i97, seamA))

# 8: ancestry (the r101 carrier form)
_r = sh("git", "rev-parse", "HEAD")
head = _r.stdout.strip()
a1 = sh("git", "merge-base", "--is-ancestor", "de63d92", head)
a2 = sh("git", "merge-base", "--is-ancestor", "05b1106", head)
leg(8, "ANCESTRY: head descends de63d92 AND the carrier 05b1106",
    a1.returncode == 0 and a2.returncode == 0,
    "de63d92 rc=%d carrier rc=%d (head=%s)"
    % (a1.returncode, a2.returncode, head[:7]))

# 9: the carrier record (the lane-sweep's verification)
car = json.load(open(REPO + "/sources/battery-runner/results/"
                     "r101-carriers.json"))
eq = sum(1 for f in car["files"] if f["carrier_eq_live"])
leg(9, "carrier record: nine files; 6 eq-live + 3 this-lane-repaired",
    len(car["files"]) == 9 and eq == 6
    and car["carrier_carried_only"] is True,
    "files=%d eq=%d" % (len(car["files"]), eq))

# 10: the fence
d1 = sh("git", "diff", "6be2e73", "HEAD", "--", "OVERVIEW.md")
sw8 = json.load(open(REPO + "/sources/battery-runner/results/"
                     "r101-watch-sweep8.json"))
census = sw8["fetch_census"]["total"] + 1  # + the decomposition's 1
leg(10, "FENCE: OVERVIEW untouched (vs 6be2e73); census == 27",
    d1.stdout == "" and census == 27,
    "diff-bytes=%d census=%d (26 sweep + 1 decomp)"
    % (len(d1.stdout), census))

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("FINAL GATE 10/10 GREEN — sweep-8 + the D1 falsifier fire + the "
      "second face landed, machine-checked at the tip; the carrier "
      "attribution carried; the ancestry and fence legs hold.")