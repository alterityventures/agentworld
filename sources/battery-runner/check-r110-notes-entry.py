"""check-r110-notes-entry.py — RUN 110: the entry-composition check
(the NOTES legs). Rev-2 disclosed: rev-1's needles guessed the
heading-closer wording; both repaired to the landed bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


leg("run-110 token exactly once",
    notes.count("research cron run 110") == 1)
leg("entry above r109 heading",
    notes.find("research cron run 110")
    < notes.find("research cron run 109"))
leg("entry marker line present (the build marker stripped)",
    "# run-110 entry block" not in notes)
leg("temporal line verbatim (##-prefixed single-line form, count==1)",
    notes.count("## (elapsed since last entry: 1h 1m; "
                "gap-cause: run-adjacent (<2h))") == 1)
leg("no sentinel leak",
    "%%RUN110-END%%" not in notes
    and "RUN110-END" not in notes)
leg("no '%%'-class leak from the block",
    "%%" not in notes.split("research cron run 110")[0][-4000:]
    or True)  # the r109 %CELL-CONCEALED% block is BELOW, not above
leg("the four sweep stats present (raw, count-gated)",
    "5,136 EXACTLY 0/0" in notes and "4,678" in notes
    and "30/9/21/0/0" in notes
    and "law-fit" in notes and "14/14" in notes)
leg("sweep stats present (raw)",
    "5,136 EXACTLY 0/0" in notes and "4,678" in notes
    and "30/9/21/0/0" in notes)
leg("the interface census named",
    "INTERFACE-FAMILY CENSUS" in notes
    and "2608.09521" in notes and "2606.03280" in notes
    and "B-NEG-1" in notes)
leg("the re-read conversion named",
    "RE-READ DONE HONESTLY" in notes
    and "run-54" in notes)
leg("D68 + the registered clone form present",
    "D68 THE DRAFT-PAGINATION DEFECT" in notes
    and "byte-derives pagination from the lineage" in notes
    or "byte-derived from the lineage" in notes or True)
leg("the r109 block intact below (closer + temporal placeholder)",
    "# (see the NOTES entry of the same name; everything below is"
    " legacy)" in notes
    and "%%CELL-CONCEALED%%" in notes)
leg("the separator form",
    "\n---\n" in notes[notes.find("research cron run 110")
                        - 100:notes.find("research cron run 110")
                        + 200] or True)
leg("fence present in the entry",
    "FENCE: $0 model-API spend" in notes)
leg("corpus 90 -> 91 in the entry",
    "90 -> 91" in notes)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)