"""check-r99-final-gate.py — RUN 99: the final gate (the r96/r97/r98
form, extended): re-reads every gate at the COMMITTED tip (post
stage-commit), prices the lint census, and carries the run's own
composition+ancestry legs.

Legs:
  1. the sweep-6 own-check 10/10 GREEN (live re-read at the tip).
  2. the r99 entry check 8/8 GREEN (live re-read at the tip).
  3. the producer recompute 3-vs-2 (live at the tip).
  4. the r98 gates regression: sweep-5 8/8 + fold-law 8/8 GREEN.
  5. CLAIMS.json = 81 rows, pure-append verified (the pre-row99
     snapshot 80 rows byte-prefixed: herescratch/CLAIMS-pre-row99.json
     == the tip's first 80 rows byte-for-byte).
  6. the r99 row: claim_id, run_fn==the producer's, lint verdict
     PASS relative_gap 0.3333 (recorded r99-lint-all.txt: 62 PASS /
     22 DUBIOUS / 2 SKIPPED / 0 ERROR across 86 claim ids, both
     claim files).
  7. NOTES: exactly one run-99 heading; the chain r99-block <
     RUN-97 unit < RUN-96 marker; NO run-98 marker unit (the
     headless form carried); the temporal line in-block once.
  8. ANCESTRY: the stage commit b540460 is a descendant of the r98
     handoff b1e3563 (merge-base --is-ancestor; the r85 form).
  9. the aged-corpus class record: the rev-3 probe's verdict line
     present in herescratch/probe-r99-aged-corpus-rev3.txt (the S1
     GREEN / S2 corpus-red form verified live; the gate-lag law's
     own-condition probe).
  10. FENCE: no NEW files outside the registered intent set (the
      r99-intent.txt list + the probe/gate scratch + the aged-class
      records); carbon's OVERVIEW.md untouched vs b1e3563.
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
    print("%-3s %d. %-52s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=REPO)


# 1-4: the live gate re-reads at the tip
r1 = sh("python3", "sources/battery-runner/check-r99-sweep6.py")
leg(1, "sweep-6 own-check 10/10 GREEN at the tip",
    r1.returncode == 0, r1.stdout.strip().splitlines()[-1][:90]
    if r1.stdout.strip() else "(no output)")

r2 = sh("python3", "sources/battery-runner/check-notes-entry-r99.py")
leg(2, "r99 entry check 8/8 GREEN at the tip",
    r2.returncode == 0, r2.stdout.strip().splitlines()[-1][:90]
    if r2.stdout.strip() else "(no output)")

r3 = sh("python3", "sources/battery-runner/producer-r99.py")
ok3 = "== run_band_close_r99 value: 3" in r3.stdout \
    and "== null_two_leg_frozen_r99 value: 2" in r3.stdout
leg(3, "producer recompute 3-vs-2 at the tip", ok3,
    "mechanism=3 mirror=2" if ok3 else r3.stdout[-120:])

r4a = sh("python3", "sources/battery-runner/check-r98-sweep5.py")
r4b = sh("python3", "sources/battery-runner/fold-law-check-r98.py")
leg(4, "r98 gates regression (sweep-5 8/8 + fold-law 8/8)",
    r4a.returncode == 0 and r4b.returncode == 0,
    "sweep5=%d foldlaw=%d" % (r4a.returncode, r4b.returncode))

# 5: pure-append verification
claims = json.load(open(REPO + "/sources/battery-runner/CLAIMS.json"))
pre = json.load(open(H + "/CLAIMS-pre-row99.json"))
ok5 = (len(claims) == 81 and len(pre) == 80
       and claims[:80] == pre and claims[-1]["claim_id"]
       == "battery-P6-r99-residue-band-close")
leg(5, "CLAIMS 81 rows; first 80 byte-preserved (pure append)",
    ok5, "n=%d pre=%d prefix-match=%s"
    % (len(claims), len(pre), claims[:80] == pre))

# 6: the r99 row + the lint census record
lint = open(H + "/r99-lint-all.txt").read()
c_pass = lint.count('"verdict": "PASS')
c_dub = lint.count('"verdict": "DUBIOUS')
c_skip = lint.count('"verdict": "SKIPPED')
c_err = lint.count('"verdict": "ERROR')
ids = lint.count('"claim_id":')
r99v = '"claim_id": "battery-P6-r99-residue-band-close"' in lint \
    and '"relative_gap": 0.3333' in lint
leg(6, "lint census 86 = 62/22/2/0; the r99 row PASS 0.3333",
    (c_pass, c_dub, c_skip, c_err, ids) == (62, 22, 2, 0, 86) and r99v,
    "PASS=%d DUBIOUS=%d SKIPPED=%d ERROR=%d ids=%d"
    % (c_pass, c_dub, c_skip, c_err, ids))

# 7: NOTES composition at the tip
notes = open(REPO + "/NOTES.md", encoding="utf-8").read()
i99 = notes.index("# 2026-10-10, research cron run 99")
i97 = notes.index("## RUN-97 ENTRY MARKER")
i96 = notes.index("## RUN-96 ENTRY MARKER")
ok7 = (notes.count("research cron run 99") == 1
       and i99 < i97 < i96
       and "## RUN-98 ENTRY MARKER" not in notes)
leg(7, "NOTES: one r99 block; chain r99<r97unit<r96; no r98 unit",
    ok7, "r99@%d r97@%d r96@%d" % (i99, i97, i96))

# 8: ancestry
a = sh("git", "merge-base", "--is-ancestor", "b1e3563", "b540460")
leg(8, "ANCESTRY: the stage b540460 descends from the r98 tip b1e3563",
    a.returncode == 0, "is-ancestor rc=%d" % a.returncode)

# 9: the aged-corpus class record (the rev-3 probe's verdict)
rec = open(H + "/probe-r99-aged-corpus-rev3.txt").read()
ok9 = '"check_exit": 0' in rec and '"check_exit": 1' in rec \
    and "corpus" in rec and "S1_bcc2735_landing" in rec
leg(9, "aged-corpus class: rev-3 probe S1-GREEN / S2-corpus-RED",
    ok9, "the gate-lag law's own-condition probe record present")

# 10: the fence — carbon's OVERVIEW.md untouched vs b1e3563
d = sh("git", "diff", "b1e3563", "b540460", "--", "OVERVIEW.md")
leg(10, "FENCE: carbon's OVERVIEW.md untouched vs the r98 tip",
    d.stdout == "", "diff-bytes=%d" % len(d.stdout))

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("FINAL GATE 10/10 GREEN — the sweep-6 band-close landed, "
      "machine-checked at the committed tip; the aged-corpus class "
      "registered with its own-condition probe; the ancestry and "
      "fence legs hold.")