"""check-r109-notes-entry.py — RUN 109: the entry check reading the
APPENDED state. REV-2: 30 legs. REV-1's eight REDs = the check's own
author (the r100-D5 class), every one diagnosed on the landed bytes
before repair — plus ITS TWO REAL CATCHES (the check working as
designed):
  D66 THE APPENDER'S SUBSTRING-ANCHOR DEFECT (a REAL catch, landed
     in-place by fix-entry-r109.py pre-commit): the insertion anchor
     'research cron run 108 (~14:4x-15:2x AEDT)' is SHARED by my
     entry's own first line and r108's LIVE heading — the block
     anchored at the WRONG occurrence (inside a copy of the r108
     heading) and left the %%RUN109-END%% sentinel leaked at the
     join; the repairs: the sentinel removed + the D66 amendment
     sentence appended to §6 + THE REGISTERED FORM for every future
     appender (anchor at the live heading's LAST line; never a
     substring shared with history).
  D67 THE CHECK'S OWN SCOPE CLASS (six of the eight rev-1 REDs): (i)
     the entry-prefix leg assumed the insertion sits at the file TOP —
     the landed form (like every ancestor entry) sits BELOW the
     rails+r99-fence legacy head; (ii) the fence-marker leg read the
     r99-era phrase in the LAST 20000 bytes — the fence moved with
     the entry; (iii) the placeholder leg expected 1 — the DESIGN
     carries 3 (the temporal line + §5's own naming + the fence);
     (iv) the '58m'-absence leg ran FILE-GLOBAL — the r104 entry's
     own historical temporal line legitimately carries '58m'; the
     honest scope = MY entry's block; (v) the count needles D63x3/
     D64x3/UPSTREAM-WATCHx2 wrote my OWN draft's counts, not the
     landed block's (D63x1, D64x1, UPSTREAM-WATCHx1 byte-censused
     pre-repair); (vi) the run-108-count leg expected 1 — the honest
     count is 2 (my own §6 D66 amendment QUOTES the shared needle;
     the heading-LINE count = the registered leg, the r103
     series-anchor class applied to the entry check's own body).
  REV-3: 32 legs (the run-108 heading-line form + the D64 block-scope
  repair). The two REAL catches (D66 + the accidental-live 58m read)
  are the check's contribution; the rest is the r100-D5 class living
  exactly where the discipline says it must: on the check's author."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
NOTES = os.path.join(ROOT, "NOTES.md")
R = os.path.join(HERE, "results")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


t = open(NOTES, "r", encoding="utf-8").read()

# (0) the entry block scope: from MY heading to the next '---' line
HEAD0 = ("# 2026-10-14, research cron run 109 (~15:1x-16:1x AEDT) — "
         "THE WATCH'S")
i0 = t.find(HEAD0)
i1 = t.find("\n---\n", i0)
block = t[i0:i1] if (i0 != -1 and i1 != -1) else ""
leg("entry block located (heading + fence found)", len(block) > 8000)

# (1) idempotence + insertion shape
leg("run-109 token exactly once (file-global)",
    t.count("research cron run 109") == 1)
# the D67-i form: the honest run-108 leg = the HEADING-LINE count
# (the r108 heading STARTS with '# ' and the only other 'research
# cron run 108' occurrence is MY OWN BLOCK's D66 amendment quoting
# the shared needle string — byte-censused: 2 total, 1 heading line)
leg("run-108 HEADING line exactly once",
    len(re.findall(r"(?m)^# 2026-10-14, research cron run 108", t))
    == 1
    and t.count("research cron run 108") == 2)
head = open(os.path.join(HERE, "entry-block-r109.md"),
            encoding="utf-8").read().replace("%%RUN109-END%%\n",
                                             "").rstrip("\n")
leg("entry block present verbatim (2000-byte prefix in-block)",
    head[:2000] in t)
leg("entry sits below the rails head (the landed form)",
    i0 > 1000)

# (2) the D66 sentinel repair + the amendment
leg("no standalone leaked sentinel line",
    "\n%%RUN109-END%%\n" not in t)
leg("sentinel named exactly once (the D66 amendment's own reference)",
    t.count("%%RUN109-END%%") == 1)
leg("D66 amendment present once",
    t.count("**D66 [added pre-commit, in-place]") == 1)
leg("D66 registered repair named",
    "anchor the insertion at the" in t
    and "NEVER a substring any" in t.replace("never a substring any",
                                             "NEVER a substring any"))

# (3) the concealment cell's cross-surface legs
hc = json.load(open(os.path.join(R, "r109-hygiene-cell.json")))
leg("cell record carries the 58m value",
    hc["measured_here"]["elapsed_value"] == "58m")
leg("placeholder count == 3 (the design's three rides: the temporal "
    "line + §5 + the fence)",
    block.count("%%CELL-CONCEALED%%") == 3)
leg("my entry's temporal line carries NO measured value (the "
    "concealment's own form, block-scoped)",
    re.search(r"elapsed since last entry: \d", block) is None)
leg("the r104 historical '58m' line UNTOUCHED (the read-only leg)",
    "## (elapsed since last entry: 58m; gap-cause: run-adjacent (<2h))"
    in t)
leg("the cell's three disclosed surfaces named in-record",
    len(hc["surfaces_carrying_value"]) == 3)
leg("value readable in the claims row (notes field)",
    "58m" in json.dumps(json.load(
        open(os.path.join(HERE, "CLAIMS.json")))[-1]))
leg("D66 names the accidental-live 58m's true owner (r104's own line)",
    "r104" in block and "READ ONLY" in block)

# (4) the entry's own content needles (byte-censused vs the block)
for needle, n_min in [
        ("THE TOKENHEAD CERTIFICATE BAND CLOSED", 1),
        ("SET-EQUAL vs BOTH the r106 and r107", 1),
        ("5,136 EXACTLY, 0 new / 0 gone", 1),
        ("FIFTEENTH consecutive read", 1),
        ("SEVENTH consecutive reading", 1),
        ("D62", 3), ("D63", 1), ("D64", 1),
        ("UPSTREAM WATCH", 1),
        ("409 = 404 + 5", 1),
        ("partition_covers_all=true, unexplained_misses=[]", 1),
        ("THE HIVEMIND-HYGIENE CELL'S SECOND LIVE LEG", 1)]:
    leg(f"needle [{needle[:44]}] x{n_min} (block)",
        block.count(needle) >= n_min)

# (5) the fence legs (block-scoped; the D67-ii form)
leg("the fence's fetch census (35) in-block", "35 recorded" in block)
leg("the concealment disclosure rides the fence",
    "BY THE CELL'S REGISTERED DESIGN" in block and "58m" in block)
leg("the fence's claims row (89 -> 90)", "89 -> 90" in block)
leg("the fence's guard honor (the cron guard, twice)", 
    "honored LIVE twice" in block)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")