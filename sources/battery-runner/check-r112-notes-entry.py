"""check-r112-notes-entry.py — RUN 112 rev-2: the appended entry's
own check. Rev-1's two needle defects = the D75 trio's (b)/(c),
disclosed in-entry: the case needle is case-insensitive; the
second-sha leg now passes by ENTRY ENRICHMENT (the headline sha
added to the entry), not by relaxing the bar."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
R = os.path.join(HERE, "results")
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


notes = open(os.path.join(ROOT, "NOTES.md"),
             encoding="utf-8").read()
top = notes.find("research cron run 112")
n111 = notes.find("research cron run 111")

leg("entry once", notes.count("research cron run 112") == 1)
leg("r112 above r111", 0 < top < n111)
leg("temporal line verbatim in-block",
    top >= 0 and "(elapsed since last entry: 1m; gap-cause: "
                 "run-adjacent (<2h))" in notes[top:top + 4000])
leg("sibling-window disclosure present (case-insensitive)",
    "sibling-heavy" in notes[top:top + 4000].lower())
leg("no sentinel in the new span",
    "%%" not in notes[top:n111])
leg("D74 named + module named", "D74 THE MISFIRE"
    in notes[top:n111] and "watch-sweep16-r111.py" in notes[top:n111])
leg("D75 trio named (rev-1 defects disclosed)",
    "D75 THE RUN-CHECK'S OWN REV-1 TRIO" in notes[top:n111])
leg("BOTH shas disclosed in entry",
    "03ef52be" in notes[top:n111] and "7e2631bf" in notes[top:n111])
leg("collision class named (048665b + lane-sweep)",
    "048665b" in notes[top:n111] and "lane-sweep" in notes[top:n111])
leg("fence present + census declared",
    "FENCE:" in notes[top:n111] and "census 36" in notes[top:n111])
leg("r111 heading + body intact below",
    "# 2026-10-14, research cron run 111 (~17:4x-18:5x AEDT)"
    in notes and "corpus 91 -> 92" in notes)

for f in ("r112-watch-sweep16.json", "r112-headline.json",
          "r112-misfire-execution-log.txt"):
    leg(f"record {f} on disk", os.path.exists(os.path.join(R, f)))

fail_list = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fail_list)} | "
      f"RED {len(fail_list)}")
for n_ in fail_list:
    print("  RED:", n_)