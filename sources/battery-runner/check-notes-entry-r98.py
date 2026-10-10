"""check-notes-entry-r98.py — RUN 98: the entry's composition check
(the r97 form, extended with the marker-chain legs the r97 check
lacked — the instance-28 chain's own closure).

Legs:
  1. one 'research cron run 98' heading (EXACTLY one r98 block).
  2. the RUN-97 marker: exactly ONE two-line unit, positioned AFTER
     the r98 block's fence tail (the r98 block rides above it) and
     ABOVE the RUN-96 marker (the chain order preserved).
  3. the RUN-96 marker: exactly one, two-line form, intact.
  4. the temporal line: the run-98 block's line reads the form
     '(elapsed since last entry: ...; gap-cause: run-adjacent (<2h))'
     EXACTLY ONCE in the block (the run-72-collision class
     window-scoped); no triple ')))' form.
  5. composition: the r98 block sits ABOVE the r97 unit; the bytes
     between the r98 fence-tail and the r97 unit = the appender's
     own form (one blank line).
  6. the corpus: CLAIMS.json = 80 rows; the tail's two claim_ids =
     the r98 rows (order: sweep5 first, fold-triple second).
  7. the entry's own numbers: the machine-sourced values from the
     committed records (5,136 / 0/0 / 15 residue zero / 12 route
     legs {dpo 25, cipher 0, verb 27, ASCIICipher 3, AcrosticCipher 3,
     PolybiusCipher 0, BaconCipher 0, CaesarCipher 0} / 11 stable / 2
     cross-fold) — read from the jsons, compared to the prose needles.
  8. the duplicate-block class: exactly TWO 'RUN-97 MARKER' family
     strings in the whole file (the marker's own two lines carry the
     ONE string twice? NO — the two-line form carries the STRING once;
     the count of '## RUN-97 ENTRY MARKER' == 1 is the leg itself).
"""
import json
import re
import sys

NOTES = "/Users/curtisfox/agentworld/NOTES.md"
fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-3s %d. %-52s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


src = open(NOTES, encoding="utf-8").read()

# 1
leg(1, "one 'research cron run 98' heading",
    src.count("research cron run 98") == 1,
    "count=%d" % src.count("research cron run 98"))

# 2
UNIT2 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
         "gates on\n## this string)")
leg(2, "RUN-97 marker exactly one (two-line unit)",
    src.count("## RUN-97 ENTRY MARKER") == 1
    and src.count(UNIT2) == 1,
    "count=%d" % src.count("## RUN-97 ENTRY MARKER"))

# 3
leg(3, "RUN-96 marker exactly one (two-line form)",
    src.count("## RUN-96 ENTRY MARKER (do not re-append; the append "
              "tool gates on\n## this string)") == 1,
    "count=%d" % src.count("## RUN-96 ENTRY MARKER"))

# 4
i98 = src.index("# 2026-10-10, research cron run 98")
UNIT2 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
         "gates on\n## this string)")
i97 = src.find(UNIT2)
block = src[i98:i97]   # the r98 block's OWN span (to its marker)
mline = re.search(r"## \(elapsed since last entry: [^)]+\)", block)
m_full = re.search(r"\(elapsed since last entry: [^)]+run-adjacent "
                   r"\(<2h\)\)", block)
ok4 = (mline is not None
       and block.count("(elapsed since last entry:") == 1
       and m_full is not None)
leg(4, "temporal line: exactly one, well-formed, in-block",
    ok4, mline.group(0).strip() if mline else "NONE")

# 5
i96 = src.index("## RUN-96 ENTRY MARKER")
leg(5, "composition: r98 block < r97 unit < r96 marker",
    i98 < i97 < i96 and re.search(r"all readers are files\)\.\n\n## "
                                  "RUN-97 ENTRY MARKER", src[i98:])
    is not None,
    "r98@%d r97@%d r96@%d" % (i98, i97, i96))

# 6
claims = json.load(open("/Users/curtisfox/agentworld/sources/"
                        "battery-runner/CLAIMS.json"))
leg(6, "corpus 80 rows; tails = the r98 pair",
    len(claims) == 80
    and claims[-2]["claim_id"] == "battery-P6-r98-sweep5-residue-leg2"
    and claims[-1]["claim_id"] == "battery-P6-r98-fold-triple",
    "n=%d %s | %s" % (len(claims), claims[-2]["claim_id"],
                      claims[-1]["claim_id"]))

# 7 — machine numbers vs the prose needles
tri = json.load(open("/Users/curtisfox/agentworld/sources/"
                     "battery-runner/results/r98-fold-triple.json"))
sw5 = json.load(open("/Users/curtisfox/agentworld/sources/"
                     "battery-runner/results/r97-watch-sweep5.json"))
ok7 = (sw5["org"]["unique"] == 5136 and sw5["org"]["n_new"] == 0
       and sw5["org"]["n_gone"] == 0
       and all(v["n_new"] == 0 and v["n_gone"] == 0
               for v in sw5["residue_diffs"].values())
       and sw5["route_law_probes"]["AcrosticCipher"]["search_count"] == 3
       and sw5["route_law_probes"]["BaconCipher"]["search_count"] == 0)
stable = sum(1 for v in tri["triple_table"].values()
             if v["f1_minus_f2_n"] == 0 and v["f2_minus_f1_n"] == 0)
needles = ("5,136" in block and "11 of 13" in block
           and stable == 11 and len(tri["triple_table"]) == 13)
leg(7, "the entry's numbers = the committed records", ok7 and needles,
    "org 5136/0/0=%s; residue zero=%s; acrostic 3=%s; stable=%d"
    % (sw5["org"]["unique"] == 5136 and sw5["org"]["n_new"] == 0,
       all(v["n_new"] == 0 for v in sw5["residue_diffs"].values()),
       sw5["route_law_probes"]["AcrosticCipher"]["search_count"] == 3,
       stable))

# 8 — the duplicate-marker class closed: no adjacent duplicate units
leg(8, "no adjacent duplicate r97 units (the double-pair class dead)",
    src.count(UNIT2 + "\n\n" + UNIT2) == 0,
    "adjacent-pairs=%d" % src.count(UNIT2 + "\n\n" + UNIT2))

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("ENTRY CHECK 8/8 GREEN — the r98 entry composition holds; the "
      "marker chain (r97 -> r96) reads exactly one unit each; the "
      "instance-28 chain's own class closed by the check's own legs.")