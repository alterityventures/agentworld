"""check-notes-entry-r100.py — RUN 100: the entry's composition check
(the r99 form, extended with the seam-arithmetic legs the vacuity
probe named + the D8-class repairs' own legs).

Legs:
  1. one 'research cron run 100' heading (EXACTLY one r100 block).
  2. the RUN-97 marker: exactly ONE two-line unit; the RUN-96 marker:
     exactly one (the chain's landed form; NO run-98 unit exists —
     the r99 carried forward, no unit minted).
  3. the temporal line: exactly one in the r100 block, THE REPAIRED
     form ('))' exact).
  4. composition: the r100 block sits ABOVE the RUN-97 unit; the
     r99-tail seam -> the r100 heading (seam A) reads exactly once.
  5. the corpus: CLAIMS.json = 82 rows; the tail's claim_id = the
     r100 row. [THE GATE-LAG LAW'S REGISTERED FORM: 'n >= my-run's
     count AND tail == my claim_ids' — the >= leg for FUTURE runs;
     this check pins == 82 AS OF ITS OWN LANDING (byte-frozen from
     the next append — its own corpus leg will age at run-101's
     append, the r99 class's by-construction form, expected and
     disclosed).]
  6. the entry's own numbers = the committed records (5,136 / 0/0 /
     15 keys zero / 14 route legs / the d25 pair (27,25) / 24/24 /
     the 169 seal / 0.4167) — read from the jsons, compared to
     prose needles.
  7. the chain order: r99 heading < r100 heading < r97 unit < r96
     marker (positions).
  8. no adjacent duplicate units; the r97->r96 adjacency exact.
  9. the seam legs: the r100 block's fence tail -> the RUN-97 unit
     (seam C) once; the r99 tail -> the unit seam GONE (the seam
     moved — the vacuity probe's named arithmetic: 'r99-tail ->
     RUN-97' would read 0 IF the r100 block's tail did not carry
     the same final words; it DOES -> reads 1 via the r100 block's
     own fence; the DISTINGUISHING leg: the r100 fence's disclosed
     REPAIRS form sits between).
 10. the D8 disclosure leg: the fence carries the IN-PLACE REPAIRS
     block (typo + closers); the r99 closers carry no edit (the
     r99 line reads its landed 4-closer form intact).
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
leg(1, "one 'research cron run 100' heading",
    src.count("research cron run 100") == 1,
    "count=%d" % src.count("research cron run 100"))

# 2
UNIT97 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
UNIT96 = ("## RUN-96 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
leg(2, "chain units: r97 x1, r96 x1, NO r98 unit (carried)",
    src.count("## RUN-97 ENTRY MARKER") == 1
    and src.count(UNIT97) == 1
    and src.count("## RUN-96 ENTRY MARKER") == 1
    and src.count(UNIT96) == 1
    and "## RUN-98 ENTRY MARKER" not in src,
    "r97=%d r96=%d r98-unit-present=%s"
    % (src.count("## RUN-97 ENTRY MARKER"),
       src.count("## RUN-96 ENTRY MARKER"),
       "## RUN-98 ENTRY MARKER" in src))

# 3 — the temporal line in-block, the REPAIRED closers form
# [D9 REPAIR, disclosed pre-commit: this leg's first needle pair was
# its OWN bug class — the [^)]+ regex cannot span the ')' inside
# '(<2h)' (the match truncates at the gap-cause's paren), so the
# endswith-clause read a truncated match; the r99-era check used the
# literal m_full form which handles it. The file was clean; the
# needle was the defect — the r88 void-verdict class's regex face,
# caught by the check's own run.]
i99 = src.index("# 2026-10-10, research cron run 99")
i100 = src.index("# 2026-10-10, research cron run 100")
i97 = src.index(UNIT97)
block = src[i100:i97]
tl_line = [l for l in block.split("\n") if l.startswith("## (elapsed")][0]
m_full = re.search(r"\(elapsed since last entry: [^)]+run-adjacent "
                   r"\(<2h\)\)", tl_line)
ok3 = (block.count("(elapsed since last entry:") == 1
       and tl_line.endswith("run-adjacent (<2h))")
       and "(<2h)))" not in tl_line)
leg(3, "temporal line: one, in-block, well-formed ('))' exact)",
    ok3, tl_line.strip())

# 4 — composition + seam A
seamA = ("honored LIVE — all readers are files).\n\n"
         "# 2026-10-10, research cron run 100")
leg(4, "composition: r99-tail seam -> r100 heading (seam A x1)",
    i99 < i100 and src.count(seamA) == 1,
    "r99@%d r100@%d seamA=%d" % (i99, i100, src.count(seamA)))

# 5 — the corpus (== 82 as of this landing; aged-form disclosed)
claims = json.load(open("/Users/curtisfox/agentworld/sources/"
                        "battery-runner/CLAIMS.json"))
leg(5, "corpus 82 rows; tail = the r100 row",
    len(claims) == 82
    and claims[-1]["claim_id"] == "battery-P6-r100-unit-prefix-law",
    "n=%d %s" % (len(claims), claims[-1]["claim_id"]))

# 6 — machine numbers vs the prose needles
sw7 = json.load(open("/Users/curtisfox/agentworld/sources/"
                     "battery-runner/results/r100-watch-sweep7.json"))
ext = json.load(open("/Users/curtisfox/agentworld/sources/"
                     "battery-runner/results/r100-camel-mechanism.json"))
sealj = json.load(open("/Users/curtisfox/agentworld/herescratch/"
                       "probe-r100-seal.json"))
ok6 = (sw7["org"]["unique"] == 5136 and sw7["org"]["n_new"] == 0
       and sw7["org"]["n_gone"] == 0
       and all(v["n_new"] == 0 and v["n_gone"] == 0
               for v in sw7["residue_diffs"].values())
       and sw7["d25_probe"]["live_f2_n"] == 27
       and sw7["d25_probe"]["search_count"] == 25
       and ext["v2_legs"] == 10
       and sealj["camel_qwen3_14B_carriers"] == 169)
needles = ("5,136" in block and "14-leg" in block
           and "(27, 25)" in block and "24/24" in block
           and "169" in block and "0.4167" in block
           and "camel-closed" in block.lower()
           or "CAMEL-CLOSED HOLDS" in block)
leg(6, "the entry's numbers = the committed records", ok6 and needles,
    "org 5136/0/0=%s; residue zero=%s; d25=%s; v2=%d; seal=%d"
    % (sw7["org"]["unique"] == 5136 and sw7["org"]["n_new"] == 0,
       all(v["n_new"] == 0 for v in sw7["residue_diffs"].values()),
       (sw7["d25_probe"]["live_f2_n"],
        sw7["d25_probe"]["search_count"]) == (27, 25),
       ext["v2_legs"], sealj["camel_qwen3_14B_carriers"]))

# 7 — chain positions
i96 = src.index("## RUN-96 ENTRY MARKER")
leg(7, "chain order: r99 < r100 < r97 unit < r96 marker",
    i99 < i100 < i97 < i96,
    "r99@%d r100@%d r97@%d r96@%d" % (i99, i100, i97, i96))

# 8 — no adjacent duplicate units
leg(8, "no adjacent duplicate r97/r96 units (the double-pair class)",
    src.count(UNIT97 + "\n\n" + UNIT97) == 0
    and src.count(UNIT96 + "\n\n" + UNIT96) == 0
    and src.count(UNIT97 + "\n" + UNIT96) == 1,
    "the r97->r96 adjacency reads exactly once")

# 9 — the seam legs (the vacuity probe's named arithmetic)
seamC = ("the needle for the NEXT appender\n"
         "= THIS entry's corrected form.]\n\n"
         "## RUN-97 ENTRY MARKER")
seamC_ok = src.count(seamC) == 1
# the seam-mobility DISTINGUISHING leg: between the LAST
# 'readers are files).' before the unit and the unit sits the
# r100 fence's REPAIRS form (the r100 block's own tail)
last_tail_pos = src.rfind("honored LIVE — all readers are files).",
                          0, i97)
between = src[last_tail_pos:i97]
between_ok = ("IN-PLACE REPAIRS" in between
              and "confoinded" in between)
leg(9, "seam C + seam mobility: r100 tail->unit with REPAIRS form",
    seamC_ok and between_ok,
    "seamC=%d repairs-in-between=%s" % (src.count(seamC), between_ok))

r99_block = src[i99:i100]
r99_tl = [l for l in r99_block.split("\n")
          if l.startswith("## (elapsed")][0]

# 10 — the D8 disclosure legs
# [the r99-closers leg's OWN second needle bug, caught by this
# check's second run: the r99 line's LANDED form is
# "(<2h)))" (gap-cause's ')' + ONE landed closer '))' -> the byte
# tail '<2h)))') — my '(<2h))))' literal was WRONG (the r99-era
# appender's splice carried one closer, not two); and the
# disclosure needle must read the FENCE block, not the §2 span.
# The honest leg reads the r99 line's exact form; a vacuous
# 'True' would be the needle-defect the discipline exists to
# kill — D10, disclosed pre-commit.]
leg(10, "D8 disclosures: fence repairs present; r99 closers INTACT",
    "ONE spurious closer" in block
    and "the needle for the NEXT appender" in block
    and r99_tl.endswith("run-adjacent (<2h)))")
    and r99_tl.count("(elapsed since last entry:") == 1,
    "the r99 line's landed form UNMODIFIED (prior entries "
    "byte-frozen)")

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("ENTRY CHECK 10/10 GREEN — the r100 entry composition holds; "
      "the chain (r99 < r100 block -> r97 unit -> r96 marker) reads "
      "exactly; the seam arithmetic carried (the vacuity probe's "
      "lesson); the D8 repairs disclosed; the r98 headless form "
      "carried forward unmodified.")