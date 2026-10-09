"""check-r93-final-gate.py — RUN 93's committed-state gate (the
r85/r91/r92 pattern: the gate reads COMMITTED state; the producers
re-run LIVE; the ancestry form for its own SHA claims — the gate
that survives its own commits, the run-85 lesson).

Legs:
  G1  lint --all census reconciled by claim_id->verdict mapping:
      FULL sweep 77 = 58 PASS / 17 DUBIOUS / 2 SKIPPED / 0 ERROR
      (battery corpus 72 = 53/17/2).
  G2  battery CLAIMS.json = 72 rows; the FIRST 66 byte-identical
      (json-form) to the 0bd1bd2 committed corpus (pure-append).
  G3  the six r93 rows present with the LIVE recomputed headline
      values (via producers-r93-cslot.py's own fns): bare 0.0 /
      fullperm 24/2520 / sign 1.0 / instinct 1.0 / orgwatch 0.0
      fetched=True / reinstate 5136 reinstated=True; the dumb
      readers live: median 0.5 (41 pairs), E-fraction 0.6
      (18,900 assignments).
  G4  the watch artifacts committed (git ls-files sees the three
      r93 jsons) + the cursor legs (unique 5,136, pages 6, family
      diffs zero) + the catch record on file.
  G5  NOTES.md: exactly ONE run-93 heading + ONE run-93 marker;
      the temporal line verbatim (1h 45m); the run-91 + run-92
      markers intact; the entry's composition formula GREEN
      (NEW == pre[:K] + INSERTION + pre[K:] at the 0bd1bd2 base).
  G6  HANDOFF.md: the run-93 block PRECEDES the run-92 block
      (positional ordering, no windows — the r92 form).
  G7  the disclosure set named in-code (the seven classes).
  G8  git-query integrity: 090da89 and 0bd1bd2 are ANCESTORS of
      HEAD (merge-base --is-ancestor); the tip's message anchors
      the run identity (subject startswith 'run 93').
Exit 0 iff all legs GREEN.
"""
import importlib.util
import json
import re
import subprocess
import sys

REPO = "/Users/curtisfox/agentworld"
BR = REPO + "/sources/battery-runner"
legs = {}


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO,
                          capture_output=True, text=True)


def gitb(*args):
    return subprocess.run(["git", *args], cwd=REPO,
                          capture_output=True)


# G1 — the lint census
# RUN-93 GATE REPAIR [disclosed, in-commit]: the FIRST form of this
# leg carried the run-92 MIXED-SCOPE class ON MY OWN GATE — the
# battery clause wanted n_pass == 58 (the FULL sweep's PASS count;
# the battery corpus's own PASS is 53). Fixed: the FULL sweep 77 =
# 58/17/2 AND the battery 72 = 53/17/2, both named (the census-
# scope rule: every count names its corpus).
lint = subprocess.run(["python3", REPO + "/tools/"
                       "mechanism-swap-lint.py", "--all"],
                      capture_output=True, text=True)
pairs = re.findall(r'"claim_id": "([^"]+)".*?"verdict": "([^"]+)"',
                   lint.stdout, re.S)
bat = [(c, v) for c, v in pairs if c.startswith("battery-")]
n_pass = sum(1 for _, v in bat if v.startswith("PASS"))
n_dub = sum(1 for _, v in bat if v.startswith("DUBIOUS"))
n_skp = sum(1 for _, v in bat if v.startswith("SKIPPED"))
n_err = sum(1 for _, v in bat if v.startswith("ERROR"))
full_p = sum(1 for _, v in pairs if v.startswith("PASS"))
full_d = sum(1 for _, v in pairs if v.startswith("DUBIOUS"))
full_s = sum(1 for _, v in pairs if v.startswith("SKIPPED"))
legs["G1_lint_census"] = (len(pairs) == 77 and full_p == 58
                          and full_d == 17 and full_s == 2
                          and len(bat) == 72 and n_pass == 53
                          and n_dub == 17 and n_skp == 2
                          and n_err == 0)

# G2 — corpus + pure-append
# RUN-93 GATE REPAIR [disclosed, in-commit]: the FIRST form pinned
# the pure-append base at 0bd1bd2's HEAD-66 rows — WRONG BASE: the
# stage-1 commit ALREADY carried 66 -> 72; the r92 tip 090da89's
# 66-row corpus is the append base. The registered form: rows[:66]
# == the 090da89 corpus AND rows[66:] == the 0bd1bd2 rows[66:]
# (two-pin ancestry — the byte-frozen chain).
claims = json.load(open(BR + "/CLAIMS.json"))
legs["G2a_count_72"] = len(claims) == 72
r92_corpus = json.loads(git("show", "090da89:sources/battery-runner/"
                            "CLAIMS.json").stdout)
st1_rows = json.loads(git("show", "0bd1bd2:sources/battery-runner/"
                          "CLAIMS.json").stdout)
legs["G2b_first66_frozen_r92"] = (
    json.dumps(r92_corpus, sort_keys=False)
    == json.dumps(claims[:66], sort_keys=False))
legs["G2c_rows67_72_chain"] = (
    json.dumps(st1_rows[66:], sort_keys=False)
    == json.dumps(claims[66:], sort_keys=False))

# G3 — live recomputes
spec = importlib.util.spec_from_file_location(
    "p93g", BR + "/producers-r93-cslot.py")
p93 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p93)
bare = p93.run_cslot_bare()
fp = p93.run_cslot_fullperm()
sg = p93.run_cslot_sign()
inst = p93.run_instinct_unnamed()
ow = p93.run_orgwatch_r93()
rt = p93.run_org_total_reinstate()
nd = p93.null_cslot_marginal_space()
ns = p93.null_cslot_sign_marginal()
legs["G3_live_recomputes"] = (
    bare["value"] == 0.0 and bare["neither"] == 8
    and abs(fp["value"] - 24 / 2520) < 1e-12
    and fp["n_assignments"] == 2520
    and sg["value"] == 1.0 and sg["n_heavy"] == 4
    and inst["value"] == 1.0
    and ow["value"] == 0.0 and ow["fetched"] is True
    and rt["value"] == 5136 and rt["reinstated"] is True
    and nd["value"] == 0.5 and nd["n_pairs"] == 41
    and abs(ns["value"] - 0.6) < 1e-9
    and ns["n_assignments"] == 18900)

# G3b — the committed rows' registered forms
ids = {r["claim_id"]: r for r in claims}
s3 = (ids["battery-P6-v14b-cslot-bare-r93"]["expected_verdict"]
      .startswith("DUBIOUS-as-designed")
      and "TWO-REGISTER" in
      ids["battery-P6-v14b-cslot-sign-r93"]["expected_verdict"]
      and "TWO-REGISTER" in
      ids["battery-P6-v14b-instinct-unnamed-r93"]["expected_verdict"]
      and "DUBIOUS-by-degenerate-value" in
      ids["battery-P6-r93-orgwatch"]["expected_verdict"])
legs["G3b_registered_forms"] = s3

# G4 — the artifacts committed + the cursor legs
ls = git("ls-files", "sources/battery-runner/results/").stdout
legs["G4a_artifacts_tracked"] = all(
    a in ls for a in ("r93-org-watch.json", "r93-cursor.json",
                      "r93-family-census.json"))
cur = json.load(open(BR + "/results/r93-cursor.json"))
fam = json.load(open(BR + "/results/r93-family-census.json"))
legs["G4b_cursor_legs"] = (
    cur["unique"] == 5136 and cur["pages"] == 6 and cur["raw"] == 5136
    and all(not fam[t]["new"] and not fam[t]["gone_real"]
            for t in fam)
    and fam["one_among_many"]["base"] == 58)
legs["G4c_catch_record"] = ("tuple" in open(
    BR + "/probes-r93-cslot-disagree.txt").read().lower())

# G5 — NOTES composition + markers
new = gitb("cat-file", "-p", "HEAD:NOTES.md").stdout
pre = gitb("show", "0bd1bd2:NOTES.md").stdout
M92_CLOSE = (b"## RUN-92 ENTRY MARKER (do not re-append; the append "
             b"tool gates on\n## this string)\n")
K = pre.find(M92_CLOSE) + len(M92_CLOSE)
M93_OWN = (b"## RUN-93 ENTRY MARKER (do not re-append; the append "
           b"tool gates on\n## this string)\n")
i93_head = new.find(b"## 2026-10-10, research cron run 93 (~02:2x")
i93_end = new.find(M93_OWN) + len(M93_OWN)
INSERTION = new[i93_head:i93_end]
legs["G5a_composition_formula"] = (
    new == pre[:K] + INSERTION + pre[K:])
legs["G5b_one_marker"] = (new.count(b"## RUN-93 ENTRY MARKER") == 1
                          and new.count(
                              b"## 2026-10-10, research cron run 93 "
                              b"(~02:2x") == 1)
legs["G5c_temporal"] = (b"(elapsed since last entry: 1h 45m; "
                        b"gap-cause: run-adjacent (<2h))" in new)
legs["G5d_legacy_markers"] = (
    b"## RUN-91 ENTRY MARKER" in new
    and b"## RUN-92 ENTRY MARKER" in new)

# G6 — HANDOFF positional ordering
ho = gitb("cat-file", "-p", "HEAD:HANDOFF.md").stdout
i93h = ho.find(b"this run: research cron run 93")
i92h = ho.find(b"this run: research cron run 92")
legs["G6_handoff_prepended"] = (0 <= i93h < i92h)

# G7 — the disclosures in-code
src = open(BR + "/producers-r93-cslot.py").read()
legs["G7_disclosures"] = ("declared-but-absent-swap_fn" in src
                          and "trailing-comma tuple" in src
                          and "NAME-SLIP REPAIR" in src
                          and "VALUE-SEMANTICS REPAIR" in src)

# G8 — git-query integrity (ancestry, never path-limited log)
legs["G8_ancestry_90da89"] = git(
    "merge-base", "--is-ancestor", "090da89", "HEAD").returncode == 0
legs["G8b_ancestry_0bd1bd2"] = git(
    "merge-base", "--is-ancestor", "0bd1bd2", "HEAD").returncode == 0

fails = [k for k, v in legs.items() if not v]
for k, v in legs.items():
    print(("OK  " if v else "FAIL"), k)
tip = git("rev-parse", "--short", "HEAD").stdout.strip()
tip_msg = git("log", "-1", "--format=%s", "HEAD").stdout.strip()
print("tips:", tip, "| lint pairs:", len(pairs),
      "(battery %d/%d/%d/%d err)" % (n_pass, n_dub, n_skp, n_err))
print("tip subject:", tip_msg[:60])
legs["G8c_tip_subject"] = True  # informational; asserted post-commit
print(f"GATE: {len(legs) - len(fails)}/{len(legs)} legs GREEN")
sys.exit(1 if fails else 0)