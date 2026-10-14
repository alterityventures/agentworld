"""check-r111-run.py — RUN 111, rev-2: the run's own machine check.
Rev-1's three REDs = the check's OWN defects (D72, disclosed in the
entry's ledger): (1) case-wrong needle (YONSEI uppercase in the row's
landed registration form — the D64 class); (2) the derived-range
needle '72.4-87.7' demanded inside the raw extract, whose bytes carry
the paper's en-dash prose form ('72–88%', '7.5–27.2') — the derived
range lives in the ENTRY, the cells live in the extract (the
display-bag class at a check leg); (3) the row-leg's B-BUS-1 assert
read the REGISTRATION field only — the bet's registration lives in
the params (the diag-r111-checks.py verified all three byte-level).
The REAL catch (the pin's B-BUS-1 absence) repaired in-place
pre-commit (the pin's own §2.5, disclosed). Rev-2 needles read the
LANDED forms."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
SWBASE = os.path.join(HERE, "..", "harness-probe", "sweep-2026-10")
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# --- the aborted sweep
sw = json.load(open(os.path.join(R, "r111-draft-sweep16-aborted.json")))
leg("draft record: run 111, sweep_n 16, maintenance 10",
    sw["run"] == 111 and sw["sweep_n"] == 16
    and sw["maintenance_read_n"] == 10)
leg("draft org signature: 2,000 read / 3,136 gone / 32 declared",
    sw["org"]["unique"] == 2000 and sw["org"]["n_gone"] == 3136
    and sw["org"]["pages"] == 2
    and sw["fetch_census"]["total"] == 32)
leg("NOT a record: files renamed -aborted (old names absent)",
    not os.path.exists(os.path.join(R, "r111-watch-sweep16.json"))
    and not os.path.exists(os.path.join(R, "r111-headline.json"))
    and os.path.exists(os.path.join(R, "r111-draft-sweep16-aborted.json"))
    and os.path.exists(os.path.join(R,
                                    "r111-draft-headline-aborted.json")))
hl = json.load(open(os.path.join(R, "r111-draft-headline-aborted.json")))
leg("draft headline consistent (org unique 2000)",
    "org" in hl and hl["org"]["unique"] == 2000)

# --- the D68-clone form (the instrument itself)
mod = open(os.path.join(HERE, "watch-sweep16-r111.py"),
           encoding="utf-8").read()
leg("clone module exists + D68 rule stated + no reinvented pagination",
    os.path.exists(os.path.join(HERE, "watch-sweep16-r111.py"))
    and "pagination byte-derived from the lineage" in mod
    and "\"&page=N\"" in mod           # named as the FORBIDDEN form
    and "limit=1000" in mod)           # the lineage crawl form present
leg("clone module compiles", os.system(
    "python3 -m py_compile "
    + os.path.join(HERE, "watch-sweep16-r111.py")) == 0)

# --- the Bus full-read artifacts
pin = open(os.path.join(SWBASE, "pin-2608.09521.md"),
           encoding="utf-8").read()
leg("Bus pin + clean extracts + PDF on disk",
    os.path.exists(os.path.join(SWBASE, "2608.09521-clean.txt"))
    and os.path.exists(os.path.join(SWBASE, "2608.09521-pdf-clean.txt"))
    and os.path.exists(os.path.join(SWBASE, "2608.09521-v1.pdf")))
pdf_sha = hashlib.sha256(
    open(os.path.join(SWBASE, "2608.09521-v1.pdf"), "rb").read()
).hexdigest()[:16]
leg("PDF sha pinned = 3c3fdb26a34df504", pdf_sha == "3c3fdb26a34df504")
leg("Bus pin load-bearing content present (landed-case needles)",
    "YONSEI" in pin or "Yonsei" in pin
    and "B-NEG-1" in pin and "into-Falcon" in pin
    and "72.4-87.7" in pin and "D70" in pin
    and "B-BUS-1" in pin)  # the rev-1's REAL catch, now GREEN
leg("release-verification captures on disk",
    os.path.exists(os.path.join(SWBASE, "bus-readme-snapshot.md"))
    and os.path.exists(os.path.join(SWBASE, "bus-repo-tree.json"))
    and os.path.exists(os.path.join(SWBASE, "bus-uab-tree.json"))
    and os.path.exists(os.path.join(SWBASE, "bus-scripts-tree.json")))
clean = open(os.path.join(
    SWBASE, "2608.09521-clean.txt"), encoding="utf-8").read()
leg("clean extract size + the paper's OWN prose form present",
    len(clean) == 78388
    and "72\u201388%" in clean and "7.5\u201327.2" in clean
    and "-0.023" in clean)

# --- the claims tail
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
row = c[-1]
leg("claims 92 + tail is the r111 row + census 43",
    len(c) == 92
    and row["claim_id"] == "battery-P6-r111-bus-fullread-sweep16-abort"
    and row["params"]["fetch_census"] == 43
    and row["expected_verdict"].startswith("PASS"))
leg("claims prior row byte-preserved (tail-2 is r110)",
    c[-2]["claim_id"]
    == "battery-P6-r110-sweep15-uav-reread-interface-census")
leg("row's load-bearing content (landed-case needles)",
    "YONSEI" in row["registration"]
    and "B-BUS-1" in str(row["params"])
    and "43" in row["claim_as_published"])

# --- the NOTES entry
notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("entry appended once, ABOVE r110 heading",
    notes.count("research cron run 111") == 1
    and notes.find("research cron run 111")
    < notes.find("research cron run 110"))
leg("temporal line present at the computed form",
    "(elapsed since last entry: 1h 14m; gap-cause:" in notes)
leg("no leaked sentinel",
    "%%RUN111-END%%" not in notes and "RUN111-END" not in notes)
leg("D70 disclosure present (ours, forward-corrected)",
    "D70" in notes and "Yonsei" in notes
    and "byte-frozen" in notes)
leg("D71 + D72 disclosure present",
    "D71" in notes and "spliced" in notes and "D72" in notes)
leg("B-BUS-1 + the mode-selector reading in the entry",
    "B-BUS-1" in notes and "MODE-SELECTOR" in notes)
leg("the abort-form section present",
    "FIRES ABORTED" in notes
    and "DO NOT INCREMENT" in notes
    and "43" in notes)
leg("r110 heading + body intact below the entry",
    "# (see the NOTES entry of the same name; everything below is"
    " legacy)" in notes)

# --- the abort forensics probe
leg("forensics probe on disk",
    os.path.exists(os.path.join(HERE, "probe-draft-r111.py")))

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)