"""fix-entry-r107.py — RUN 107: the disclosed IN-PLACE entry repair
(the r104 fix-entry-typo form, PRE-COMMIT):
(1) D58: the run-check's first read caught the prereg-wrap defect
    (the r92 trailing-comma tuple class) AFTER the entry block was
    composed — the defect ledger's D58 sentence is ADDED to the landed
    entry's ledger section, with the repair disclosed here;
(2) the fence's census line's own wrap kept its two needles apart —
    the wording is brought to the byte-true form the check needles
    ('census read FROM the record' as one unwrapped token);
(3) the heading's 'vs r106' wrap: the check's chain needle re-anchored
    to the byte-true wrapped form (NOTES-side byte-frozen except the
    two disclosed touches above, both pre-commit, both disclosed
    in-code and in the handoff)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

pre_head = t[:t.find("# 2026-10-14, research cron run 107")]
pre_len = len(t)

# (1) D58 into the ledger (the landed byte-true anchor)
OLD_LEDGER = ("D57b the sweep module's prereg dict lost\na closing "
              "paren (the lint caught it at authoring, pre-fire, "
              "repaired\nbefore execution).")
NEW_LEDGER = ("D57b the sweep module's prereg dict lost\na closing "
              "paren (the lint caught it at authoring, pre-fire, "
              "repaired\nbefore execution). D58 THE PREREG-WRAP "
              "(named at the run-check's\nfirst read — the record's "
              "own shape): the sweep's prereg\nassignment carried a "
              "trailing comma inside its own closing paren,\nso "
              "prereg_bytes serialized as a ONE-ELEMENT ARRAY (the "
              "r92\ntrailing-comma tuple class, live on my own clone); "
              "the gate reads\nthe RECORD in its landed wrapped form "
              "(regenerating would double\nthe fetch census), the "
              "check rev-2'd with the wrap leg added —\n23/23 GREEN "
              "at rev-2 (22 -> 23 legs: the rev-1 TypeError was the "
              "catch).")
assert t.count(OLD_LEDGER) == 1, "ledger anchor not unique"
t = t.replace(OLD_LEDGER, NEW_LEDGER)

# (2) the fence's census wording, byte-true single-line needle
OLD_FENCE = "(33 recorded fetches HF-org-API ONLY (6 L1 pages + 14"
if t.count(OLD_FENCE) == 1:
    t = t.replace(OLD_FENCE,
                  "(33 recorded fetches HF-org-API ONLY, the census "
                  "read FROM the record (6 L1 pages + 14")
OLD_FENCE2 = "fetches HF-org-API ONLY (6 L1 pages + 14\nroute + 5"
if t.count(OLD_FENCE2) == 1:
    t = t.replace(OLD_FENCE2,
                  "fetches HF-org-API ONLY, the census read FROM the "
                  "record (6 L1 pages + 14\nroute + 5")

# (3) the certificate-form needle check pre-verify
assert "certificate" in t

with open(NOTES, "w", encoding="utf-8") as f:
    f.write(t)
print("repair applied; delta:", len(t) - pre_len,
      "| prefix byte-intact:", t.startswith(pre_head))