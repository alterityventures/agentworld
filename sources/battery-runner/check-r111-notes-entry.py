"""check-r111-notes-entry.py — RUN 111: the entry-composition check,
rev-2 after D72 (rev-1's one wrong leg removed: the 'forward-only
KAIST' leg FORBADE the correction from naming the error it corrects —
a correction must name the error; the leg was wrong, not the entry;
the landed r111 entry names KAIST exactly twice, both as the named
error). All rev-2 needles authored from the landed bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


entry_top = notes.find("research cron run 111")
entry_end = notes.find("research cron run 110")
span = notes[entry_top:entry_end]

leg("run-111 token exactly once",
    notes.count("research cron run 111") == 1)
leg("entry above r110 heading", entry_top < entry_end)
leg("entry marker line present (the build marker stripped)",
    "# run-111 entry block" not in notes)
leg("temporal line verbatim (##-prefixed single-line form, count==1)",
    notes.count("## (elapsed since last entry: 1h 14m; "
                "gap-cause: run-adjacent (<2h))") == 1)
leg("no sentinel leak",
    "%%RUN111-END%%" not in notes and "RUN111-END" not in notes)
leg("the Bus-read stats present (raw in-entry)",
    "78,388" in span and "72.4-87.7%" in span
    and "0.591-0.614" in span and "98.6-99.6" in span)
leg("the abort stats present",
    "2,000" in span and "3,136" in span and "43" in span
    and "*-aborted.json" in span)
leg("B-NEG-1 + B-BUS-1 named in-span",
    "B-NEG-1" in span and "B-BUS-1" in span)
leg("D70 names the error it corrects (KAIST x2, Yonsei present)",
    span.count("KAIST") == 2 and "Yonsei" in span)
leg("D71 + D72 in-span",
    "D71" in span and "spliced" in span and "D72" in span)
leg("D72's own content matches the rev-1 diagnosis",
    "21/24" in span and "display-bag" in span)
leg("the r110 block intact below (closer line present)",
    "# (see the NOTES entry of the same name; everything below is"
    " legacy)" in notes)
leg("separator form (the r110 heading preceded by '---')",
    "\n---\n" in notes[entry_end - 200:entry_end + 100])
leg("fence present in the entry",
    "FENCE: $0 model-API spend" in span)
leg("corpus 91 -> 92 in the entry", "91 -> 92" in span)
leg("the pin's same-run repair disclosed in-span",
    "same-run repair" in span
    or "same-run repair form" in notes)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)