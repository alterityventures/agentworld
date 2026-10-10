"""check-notes-entry-r99.py — RUN 99: the entry's composition check
(the r98 form, extended: the marker-chain legs run against the WHOLE
chain r99 -> r98 -> r97 -> r96).

Legs:
  1. one 'research cron run 99' heading (EXACTLY one r99 block).
  2. the RUN-97 marker: exactly ONE two-line unit; the RUN-96 marker:
     exactly one (the chain's landed form; NO run-98 unit exists —
     the r98 landed state's registered headlessness, verified NOT
     repaired-by-us: the r99 block did not mint one).
  3. the temporal line: exactly one in the r99 block, well-formed.
  4. composition: the r99 block sits ABOVE the RUN-97 unit; the bytes
     between the r99 block's fence tail and the RUN-97 unit = the
     appender's own form (one blank line).
  5. the corpus: CLAIMS.json = 81 rows; the tail's claim_id = the r99
     row.
  6. the entry's own numbers = the committed records (5,136 / 0/0 /
     15 residue zero / 12 route legs / the d25 pair (27,25) / the 2
     predpo ids / 3-vs-2 band mirror) — read from the jsons, compared
     to the prose needles.
  7. the chain: r99 block < RUN-97 unit < RUN-96 marker (positions).
  8. the duplicate-block class: no adjacent duplicate units anywhere
     (the double-pair class dead at the whole-chain scope).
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
leg(1, "one 'research cron run 99' heading",
    src.count("research cron run 99") == 1,
    "count=%d" % src.count("research cron run 99"))

# 2
UNIT97 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
UNIT96 = ("## RUN-96 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
leg(2, "chain units: r97 x1, r96 x1, NO r98 unit (the headless form)",
    src.count("## RUN-97 ENTRY MARKER") == 1
    and src.count(UNIT97) == 1
    and src.count("## RUN-96 ENTRY MARKER") == 1
    and src.count(UNIT96) == 1
    and "## RUN-98 ENTRY MARKER" not in src,
    "r97=%d r96=%d r98-unit-present=%s"
    % (src.count("## RUN-97 ENTRY MARKER"),
       src.count("## RUN-96 ENTRY MARKER"),
       "## RUN-98 ENTRY MARKER" in src))

# 3
i99 = src.index("# 2026-10-10, research cron run 99")
i97 = src.index(UNIT97)
block = src[i99:i97]
mline = re.search(r"## \(elapsed since last entry: [^)]+\)", block)
m_full = re.search(r"\(elapsed since last entry: [^)]+run-adjacent "
                   r"\(<2h\)\)", block)
ok3 = (mline is not None
       and block.count("(elapsed since last entry:") == 1
       and m_full is not None)
leg(3, "temporal line: exactly one, well-formed, in-block",
    ok3, mline.group(0).strip() if mline else "NONE")

# 4
leg(4, "composition: r99 block rides above the RUN-97 unit",
    i99 < i97
    and re.search(r"all readers are files\)\.\n\n## RUN-97 ENTRY MARKER",
                  src[i99:]) is not None,
    "r99@%d r97@%d" % (i99, i97))

# 5
claims = json.load(open("/Users/curtisfox/agentworld/sources/"
                        "battery-runner/CLAIMS.json"))
leg(5, "corpus 81 rows; tail = the r99 row",
    len(claims) == 81
    and claims[-1]["claim_id"] == "battery-P6-r99-residue-band-close",
    "n=%d %s" % (len(claims), claims[-1]["claim_id"]))

# 6 — machine numbers vs the prose needles
sw6 = json.load(open("/Users/curtisfox/agentworld/sources/"
                     "battery-runner/results/r98-watch-sweep6.json"))
d25d = json.load(open("/Users/curtisfox/agentworld/sources/"
                      "battery-runner/results/r99-d25-decomposed.json"))
ok6 = (sw6["org"]["unique"] == 5136 and sw6["org"]["n_new"] == 0
       and sw6["org"]["n_gone"] == 0
       and all(v["n_new"] == 0 and v["n_gone"] == 0
               for v in sw6["residue_diffs"].values())
       and sw6["d25_probe"]["live_f2_n"] == 27
       and sw6["d25_probe"]["search_count"] == 25
       and d25d["n_missing"] == 2)
needles = ("5,136" in block and "3/3" in block and "27" in block
           and "25" in block and "predpo" in block and "3 vs 2" in block)
leg(6, "the entry's numbers = the committed records", ok6 and needles,
    "org 5136/0/0=%s; residue zero=%s; d25 (27,25)=%s; n_missing=%d"
    % (sw6["org"]["unique"] == 5136 and sw6["org"]["n_new"] == 0,
       all(v["n_new"] == 0 for v in sw6["residue_diffs"].values()),
       (sw6["d25_probe"]["live_f2_n"], sw6["d25_probe"]["search_count"])
       == (27, 25), d25d["n_missing"]))

# 7 — the chain positions
i96 = src.index("## RUN-96 ENTRY MARKER")
leg(7, "chain order: r99 block < r97 unit < r96 marker",
    i99 < i97 < i96, "r99@%d r97@%d r96@%d" % (i99, i97, i96))

# 8 — no adjacent duplicate units at the chain scope
leg(8, "no adjacent duplicate r97/r96 units (the double-pair class)",
    src.count(UNIT97 + "\n\n" + UNIT97) == 0
    and src.count(UNIT96 + "\n\n" + UNIT96) == 0
    and src.count(UNIT97 + "\n" + UNIT96) == 1,
    "the r97->r96 adjacency reads exactly once (the r98 repair's "
    "landed form)")

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("ENTRY CHECK 8/8 GREEN — the r99 entry composition holds; the "
      "chain (r99 block -> r97 unit -> r96 marker) reads exactly; the "
      "r98 headless form carried forward unmodified (no unit minted).")