"""check-r113-notes-entry.py — RUN 113 rev-2: the appended entry's
own check (the r112 form, span-scoped legs; the D67-class lesson
pre-applied — needle pins live in the entry's SPAN, never file-
global). REV-1'S TWO REDS = THE D75-CLASS TRIO'S LATEST INSTANCE
(both the check's own author, disclosed):
(a) the marker leg searched for lowercase 'marker' in the span
    BEFORE the disclosure was written — the REAL catch: the entry
    lacked the marker-form disclosure entirely; repaired by ENTRY
    ENRICHMENT (the disclosure landed in NOTES in-place pre-commit,
    the r112 (c) form), never by relaxing the bar;
(b) the 'corpus 92 -> 93' needle was a WRAP-GUESS — that exact
    phrase lives in no r112 entry line (the r112 fence carries
    '(92 -> 93,' parenthesized; the phrase's only full form is in
    the claims row + commit message); re-pinned to span-scoped
    needles that DO exist in the r112 entry.
REV-2'S OWN RESIDUE [disclosed, the same class again]: the '86cf7a38'
sha needle was ALSO a wrong-surface guess — that sha lives in the
claims row + the commit message + the HANDOFF, NOT in the r112 NOTES
entry (the r112 entry-check pinned its shas to ITS OWN entry's
forms); rev-3 drops the sha from the NOTES-span pin (the claims sha
is already machine-pinned by the run-check + this gate's claims
legs, where the sha actually lives)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
R = os.path.join(HERE, "results")
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
top = notes.find("research cron run 113")
n112 = notes.find("research cron run 112")
n111 = notes.find("research cron run 111")

leg("entry once", notes.count("research cron run 113") == 1)
leg("r113 above r112", 0 < top < n112)
leg("temporal line verbatim in-block",
    top >= 0 and "(elapsed since last entry: 1h 6m; gap-cause: "
                 "run-adjacent (<2h))" in notes[top:top + 4000])
leg("temporal-note present (the window disclosed)",
    "temporal-note" in notes[top:top + 4000])
leg("no sentinel in the new span (any form)",
    "%%" not in notes[top:n112] and "RUN113-END" not in notes[top:n112])
leg("D74 ordinary exercise named + module named",
    "D74 RULE'S FIRST ORDINARY EXERCISE"
    in notes[top:n112] and "watch-sweep17-r113.py" in notes[top:n112])
leg("five-chain extension named",
    "r106+r107+r109+r110+r112" in notes[top:n112])
leg("D77 named + class named",
    "D77" in notes[top:n112] and "r100-D5" in notes[top:n112])
leg("claims sha disclosed in-entry",
    "7c86541f" in notes[top:n112] and "eebe4c6f" in notes[top:n112])
leg("fence present + census declared",
    "FENCE:" in notes[top:n112] and "census" in notes[top:n112])
leg("marker-form disclosure present (rev-1's real catch, "
    "repaired by enrichment)",
    "MARKER-FORM DISCLOSURE" in notes[top:n112]
    and "DISCLOSED, not repaired" in notes[top:n112])
leg("r112 heading + body intact below (the rev-3 span-scoped form: "
    "the misfire register + the TENTH form + the heading line)",
    "D74 THE MISFIRE" in notes[n112:n111]
    and "the TENTH maintenance read" in notes[n112:n111]
    and "# 2026-10-14, research cron run 112 (~20:0x-21:1x AEDT)"
    in notes)
leg("r111 heading still intact below that + its corpus phrase",
    "# 2026-10-14, research cron run 111 (~17:4x-18:5x AEDT)"
    in notes and "corpus 91 -> 92" in notes)

for f in ("r113-watch-sweep17.json", "r113-headline.json"):
    leg(f"record {f} on disk", os.path.exists(os.path.join(R, f)))

fail_list = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fail_list)} | "
      f"RED {len(fail_list)}")
for n_ in fail_list:
    print("  RED:", n_)