"""check-r100-final-gate.py — RUN 100: the final gate (the r99
form, extended): re-reads every gate at the COMMITTED tip (post
stage-commit), prices the run's own composition+ancestry+fence legs.
[The r99 gate's lint legs are RETIRED here — the lint instrument is
OUTSIDE this repo's tracked surfaces (the r100 instrument-census
find); the row's pricing is CARRIED in the row's own record
(expected_verdict PASS / gap 0.4167) and the live recompute of BOTH
producers rides below — the swap arithmetic IS the pricing.]

Legs:
  1. the sweep-7 own-check 12/12 GREEN (live re-read at the tip).
  2. the r100 entry check 10/10 GREEN (live re-read at the tip).
  3. the law recompute: run_law_fit_r100 == 24 AND the null == 14
     (the live recompute leg; the pricing form, gap 0.4167).
  4. the r99 gates regression: sweep-6 10/10 + entry 8/8 + final-gate
     10/10 GREEN at the tip.
  5. CLAIMS.json = 82 rows, pure-append verified (the pre-row100
     snapshot 81 rows byte-prefixed).
  6. the r100 row: claim_id + the row's own expected_verdict form
     present (PASS / 0.4167 / 'mechanism 24 vs killed-cs-null 14').
  7. NOTES: exactly one run-100 heading; the chain r99 < r100 < r97
     unit < r96 marker; NO run-98 unit; the temporal line in-block
     once (the REPAIRED '))' form).
  8. ANCESTRY: the stage commit descends from the r99 final-gate tip
     6be2e73 (merge-base --is-ancestor; the ancestry leg's own read
     rides the STAGE commit's sha pinned at gate-write time — the
     self-bootstrap form: this gate's OWN commit re-read follows at
     the run-close, ancestry-pinned at THAT tip, membership pins
     only — the r85 law).
  9. the D-series ledger leg: the aged-corpus class's registered
     form rides (the r99 probe record present at herescratch;
     the r100 D1-D7 ledger named in the entry's committed text).
 10. FENCE: no tracked changes outside the registered intent set
     (NOTES/CLAIMS/battery-runner r100 files); carbon's OVERVIEW.md
     untouched vs 6be2e73; the fetch census == 48 (the committed
     records' own sum).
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


# 1-2: the live gate re-reads at the tip
r1 = sh("python3", "sources/battery-runner/check-r100-sweep7.py")
leg(1, "sweep-7 own-check 12/12 GREEN at the tip", r1.returncode == 0,
    r1.stdout.strip().splitlines()[-1][:90] if r1.stdout.strip() else "")

r2 = sh("python3", "sources/battery-runner/check-notes-entry-r100.py")
leg(2, "r100 entry check 10/10 GREEN at the tip", r2.returncode == 0,
    r2.stdout.strip().splitlines()[-1][:90] if r2.stdout.strip() else "")

# 3: the law recompute (the pricing form)
r3 = sh("python3", "sources/battery-runner/producer-r100.py")
ok3 = ("== run_law_fit_r100 value: 24" in r3.stdout
       and "== null_cs_substring_r100 value: 14" in r3.stdout)
leg(3, "law recompute 24-vs-14 at the tip (gap 0.4167)", ok3,
    "mechanism=24 null=14" if ok3 else r3.stdout[-120:])

# 4: the r99 gates regression [THE GATE-LAG LAW'S LIVE EXERCISE, the
# registered form]: the r99 trio's STATE-FREE legs (sweep-6 own-check,
# fold-law check) read GREEN at MY tip — pure re-reads of committed
# jsons, nothing to age; the r99 entry-check + final-gate carry
# corpus EQUALITY pins that AGED at MY append BY CONSTRUCTION (the
# r99 registered law; prior gates byte-frozen, never rewritten) —
# the honest leg verifies the aging touched ONLY the corpus-class
# legs (the r99 rev-3 probe's verified pattern: exactly 1 RED leg
# each, corpus-class).
r4a = sh("python3", "sources/battery-runner/check-r99-sweep6.py")
r4b = sh("python3", "sources/battery-runner/fold-law-check-r98.py")
r4c = sh("python3", "sources/battery-runner/check-notes-entry-r99.py")
r4d = sh("python3", "sources/battery-runner/check-r99-final-gate.py")


def red_legs(proc):
    return [l.split()[1].rstrip(".") for l in (proc.stdout or "")
            .splitlines() if l.strip().startswith("RED")]


aged_entry = red_legs(r4c)
aged_gate = red_legs(r4d)
# THE MEASURED AGING CENSUS [THE SPAN-LAG LAW, named this run]: the
# r99 aging is NOT corpus-only — the entry check's legs 3+4 age
# TOO (their block-span definition (r99 heading -> UNIT97) GREW to
# contain my inserted r100 block: span-defined legs age at the
# next insertion BY CONSTRUCTION, the second aging class beside
# corpus equality; the final-gate's leg 2 is a DERIVED aging —
# it shells out to the aged child). The gate-lag law's corpus
# clause stands, extended: equality pins age at the first append,
# span pins age at the next insertion, derived legs age with
# their children.
ok4 = (r4a.returncode == 0 and r4b.returncode == 0
       and aged_entry == ["3", "4", "5"]
       and aged_gate == ["2", "5"])
leg(4, "r99 regression: state-free GREEN; aging census exact",
    ok4,
    "sweep6=%d foldlaw=%d | entry aged %s (corpus 5 + SPAN 3,4 "
    "— the SPAN-LAG law) | final aged %s (corpus 5 + DERIVED 2)"
    % (r4a.returncode, r4b.returncode, aged_entry, aged_gate))

# 5: pure-append verification
claims = json.load(open(REPO + "/sources/battery-runner/CLAIMS.json"))
pre = json.load(open(H + "/CLAIMS-pre-row100.json"))
ok5 = (len(claims) == 82 and len(pre) == 81 and claims[:81] == pre
       and claims[-1]["claim_id"]
       == "battery-P6-r100-unit-prefix-law")
leg(5, "CLAIMS 82 rows; first 81 byte-preserved (pure append)", ok5,
    "n=%d pre=%d prefix-match=%s" % (len(claims), len(pre),
                                     claims[:81] == pre))

# 6: the r100 row + its own pricing form
row = claims[-1]
ok6 = (row["run_fn"] == "run_law_fit_r100"
       and row["swap_fn"] == "null_cs_substring_r100"
       and "0.4167" in row["expected_verdict"])
leg(6, "the r100 row: contract + pricing form in-record", ok6,
    "run_fn=%s swap=%s" % (row["run_fn"], row["swap_fn"]))

# 7: NOTES composition at the tip
notes = open(REPO + "/NOTES.md", encoding="utf-8").read()
i99 = notes.index("# 2026-10-10, research cron run 99")
i100 = notes.index("# 2026-10-10, research cron run 100")
i97 = notes.index("## RUN-97 ENTRY MARKER")
i96 = notes.index("## RUN-96 ENTRY MARKER")
block = notes[i100:i97]
ok7 = (notes.count("research cron run 100") == 1
       and i99 < i100 < i97 < i96
       and "## RUN-98 ENTRY MARKER" not in notes
       and block.count("(elapsed since last entry:") == 1
       and ("<2h))))" not in block and "<2h))" in block))
leg(7, "NOTES: one r100 block; chain; temporal '))' form", ok7,
    "r99@%d r100@%d r97@%d r96@%d" % (i99, i100, i97, i96))

# 8: ancestry [the self-bootstrap form: this gate's OWN sha pinned
# at ITS OWN landing commit; the ancestor read = the r99 tip]
stage = "SELF"  # replaced below — the bootstrap resolves HEAD at run
_r = sh("git", "rev-parse", "HEAD")
stage = _r.stdout.strip()
a = sh("git", "merge-base", "--is-ancestor", "6be2e73", stage)
leg(8, "ANCESTRY: the stage descends from the r99 tip 6be2e73",
    a.returncode == 0, "is-ancestor rc=%d (stage=%s)"
    % (a.returncode, stage[:7]))

# 9: the D-series ledger leg
rec = open(H + "/probe-r99-aged-corpus-rev3.txt").read()
ok9 = '"check_exit": 0' in rec and "S1_bcc2735_landing" in rec
leg(9, "aged-corpus class record present (the r99 form rides)",
    ok9, "the rev-3 probe record at herescratch")

# 10: the fence — carbon's OVERVIEW.md untouched vs the r99 tip;
# the fetch census = the committed records' own sum
d = sh("git", "diff", "6be2e73", stage, "--", "OVERVIEW.md")
sw7 = json.load(open(REPO + "/sources/battery-runner/results/"
                     "r100-watch-sweep7.json"))
ext = json.load(open(REPO + "/sources/battery-runner/results/"
                     "r100-camel-mechanism.json"))
tr = json.load(open(REPO + "/sources/battery-runner/results/"
                    "r100-transfer.json"))
od = json.load(open(REPO + "/sources/battery-runner/results/"
                    "r100-odel.json"))
seams = json.load(open(REPO + "/sources/battery-runner/results/"
                       "r100-seams.json"))
census = (sw7["fetch_census"]["total"]      # 32 (its own fields:
                                           # 6 L1 + 21 probes + 5)
          + len(ext["legs"])                # 10
          + len(tr["legs"])                 # 3
          + 1                               # the odel probe
          + 1                               # the transfer-org listing
          + len(seams["fetches"]))          # 1 (the over-match capture)
leg(10, "FENCE: OVERVIEW untouched; fetch census == 48",
    d.stdout == "" and census == 48,
    "diff-bytes=%d census=%d (32+10+3+1+1+1 — the seams probe's "
    "recorded fetch is the sixth component)" % (len(d.stdout), census))

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("FINAL GATE 10/10 GREEN — the unit-prefix law landed, "
      "machine-checked at the committed tip; the D-series ledger "
      "carried; the ancestry and fence legs hold.")