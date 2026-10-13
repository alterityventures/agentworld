#!/usr/bin/env python3
"""check-notes-entry-r101.py — RUN 101: the entry check (the r100
form's r101 exercise; 10 legs). READ-ONLY: every leg pinned to the
COMMITTED records (the r97-class needle-target rule); the corpus
leg carries the r101 registered aged-form (n >= 83 AND tail ==
r101's id); the sweep-8 needle legs derive from
results/r101-watch-sweep8.json + producer-r101's committed outputs."""
import json
import os
import re
import subprocess

REPO = "/Users/curtisfox/agentworld"
P = os.path.join(REPO, "NOTES.md")
BR = os.path.join(REPO, "sources", "battery-runner")
RESULTS = os.path.join(BR, "results")

legs = []


def leg(n, name, ok, detail=""):
    legs.append((n, name, bool(ok), detail))


src = open(P, encoding="utf-8").read()

# 1 — idempotence/composition: each needle exactly once + order
i101 = src.index("# 2026-10-14, research cron run 101") \
    if src.count("# 2026-10-14, research cron run 101") == 1 else -1
i100 = src.index("# 2026-10-10, research cron run 100") \
    if src.count("# 2026-10-10, research cron run 100") == 1 else -1
i97 = src.index("## RUN-97 ENTRY MARKER") \
    if src.count("## RUN-97 ENTRY MARKER") == 1 else -1
seamA_count = src.count("honored LIVE — all readers are files).\n\n"
                        "# 2026-10-14, research cron run 101")
leg(1, "composition: one r101 needle, one seam, chain order",
    i101 > -1 and i100 > -1 and i97 > -1 and seamA_count == 1
    and i101 < i100 < i97,
    "seamA=%d i101=%d i100=%d i97=%d" % (seamA_count, i101, i100, i97))

# 2 — the r100 block byte-frozen vs the committed parent state
pre = subprocess.run(["git", "-C", REPO, "show", "de63d92:NOTES.md"],
                     capture_output=True, text=True).stdout
pre_block = pre[pre.index("# 2026-10-10, research cron run 100"):
                pre.index("## RUN-97 ENTRY MARKER")]
post_block = src[i100:i97]
leg(2, "r100-block byte-frozen (de63d92 vs live)", pre_block == post_block,
    "pre %d == post %d" % (len(pre_block), len(post_block)))

# 3 — the temporal lines: the WINDOW carries TWO lines by construction
block = src[i101:i97] if i101 > -1 else ""
# (the r101 line + the r100 block's own line below it — the r100
# block's integrity is leg 2's job; the r101 line's OWN verbatim form
# is THIS leg's: exactly one 3d-10h line, well-formed [no spurious
# closers — the r100-entry class], exact). [R101 rev-2 needle repairs,
# disclosed: rev-1's count==1 form counted the R100's own line — the
# window defect; rev-1's date-rows needle was wrap-blind (the r87 G3a
# class). Both classes the check caught in its OWN author.]
tl_3d = [l for l in block.splitlines()
         if l.startswith("## (elapsed since last entry: 3d 10h")]
tl_all = [l for l in block.splitlines() if l.startswith("## (elapsed")]
leg(3, "temporal lines: the r101 3d-10h line ONCE + verbatim",
    len(tl_all) == 2 and len(tl_3d) == 1 and tl_3d[0] == (
        "## (elapsed since last entry: 3d 10h; gap-cause: sleep/wake "
        "events inside gap (machine on, lid/idle sleeps) [best-guess] "
        "x304/x1217)"),
    tl_3d[0].strip() if tl_3d else "ABSENT")

# 4 — the sweep-8 record legs: L1 5,136/0/0 + L2/L3 zero + d25
sw = json.load(open(os.path.join(RESULTS, "r101-watch-sweep8.json")))
zero_l2 = all(v["n_new"] == 0 and v["n_gone"] == 0
              for v in sw["family_diffs"].values())
zero_l3 = all(v["n_new"] == 0 and v["n_gone"] == 0
              for v in sw["residue_diffs"].values())
d25 = (sw["d25_probe"]["live_f2_n"] == 27
       and sw["d25_probe"]["search_count"] == 25)
leg(4, "sweep-8 record: org 5,136/0/0 + L2/L3 zero + d25 (27,25)",
    sw["org"]["unique"] == 5136 and sw["org"]["n_new"] == 0
    and sw["org"]["n_gone"] == 0 and zero_l2 and zero_l3 and d25,
    "org=%d/%d/%d L2zero=%s L3zero=%s d25=%s"
    % (sw["org"]["unique"], sw["org"]["n_new"], sw["org"]["n_gone"],
       zero_l2, zero_l3, d25))

# 5 — the D1 leg + decomposition: obs/pred/extra/subfamily-exact
d1 = sw["d1_closure"]
decomp = json.load(open(os.path.join(RESULTS, "r101-d1-decomp.json")))
prod = json.load(open(os.path.join(RESULTS, "r101-producers.json")))
dclass = decomp["extra_rows"][0]["klass"][0] if decomp["extra_rows"] else ""
leg(5, "D1: obs 2262, pred 2162, +100 decomposed 100/100 one family",
    d1["search_count"] == 2262 and d1["pred_law"] == 2162
    and decomp["extra_n"] == 100 and decomp["missing_n"] == 0
    and d1["d1_exactly_closed"] is False
    and prod["d1"]["fired"] is True
    and "smallcoun" in dclass,
    "obs=%d pred=%d extra=%d missing=%d fired=%s klass='%s'"
    % (d1["search_count"], d1["pred_law"], decomp["extra_n"],
       decomp["missing_n"], prod["d1"]["fired"], dclass[:36]))

# 6 — the live law-fit 24/24 + the null 14 (the pricing's registers)
leg(6, "pricing: law-fit 24/24 live + killed-null 14 (gap 0.4167)",
    prod["mech"]["value"] == 24 and prod["null"]["value"] == 14
    and prod["mech"]["zero_l1_certified"] is True
    and prod["bet6"]["value"] == 13 and prod["bet6"]["of"] == 13,
    "mech=%d null=%d bet6=%d/%d"
    % (prod["mech"]["value"], prod["null"]["value"],
       prod["bet6"]["value"], prod["bet6"]["of"]))

# 7 — the entry's needle numbers == the records' numbers
needles = ("5,136" in block and "2,262" in block and "2,162" in block
           and "llama370b" in block and "llama_3_70b_smallcount" in block
           and "24/24" in block and "0.4167" in block
           and "13/13" in block and "25 consecutive" in block)
leg(7, "entry's needles: every structural number present", needles, "")

# 8 — the corpus: n >= 83 AND tail == the r101 id (the aged form)
# [R101 D36 disclosure: the row's fetch census was first drafted 26 —
# the true census is 27 (the decomposition's 1); repaired via
# repair-claims-r101b.py (the r95 tail-repair form, fields synced to
# the row file); LEG 8 READ-ONLY — a gate never writes the corpus
# it gates: the first draft of this check BRIEFLY carried the sync
# inline and was stripped pre-run — the instrument-fence law's own
# form, caught in the drafting pass.]
claims = json.load(open(os.path.join(BR, "CLAIMS.json")))
leg(8, "corpus (aged form): n >= 83 AND tail == r101 id",
    len(claims) >= 83
    and claims[-1]["claim_id"]
    == "battery-P6-r101-sweep8-d1-subsequence",
    "n=%d tail=%s" % (len(claims), claims[-1]["claim_id"]))

# 9 — the corpus row's fields == the row file's (the tail-repair's leg)
rowfile = json.load(open(os.path.join(BR, "claims-row-r101.json")))
leg(9, "corpus row == the row file (notes+provenance+params+body)",
    claims[-1]["notes"] == rowfile[0]["notes"]
    and claims[-1]["provenance"] == rowfile[0]["provenance"]
    and claims[-1]["params"] == rowfile[0]["params"]
    and claims[-1]["claim_as_published"]
    == rowfile[0]["claim_as_published"], "byte-exact")

# 10 — the date-rows census's own needle set (the r101 census claims)
# [R101 rev-2: the needle wrap-normalized (the r87 G3a class).]
norm = re.sub(r"\s+", " ", block)
leg(10, "date-rows census: the 1797ef3 claim + the two-instrument line",
    "1797ef3" in block
    and "two instruments, one temporal ontology" in norm
    and "date-rows census" in block, "")

fails = [l for l in legs if not l[2]]
for n, name, ok, detail in legs:
    print("%s leg %2d: %s %s" % ("GREEN" if ok else "RED  ", n, name,
                                 ("| " + detail) if detail else ""))
print()
print("ENTRY CHECK: %d/%d GREEN" % (len(legs) - len(fails), len(legs)))
raise SystemExit(1 if fails else 0)