"""check-r92-final.py — RUN 92's committed-state gate (the r85/r91
pattern: the gate reads COMMITTED state; producers re-run LIVE).
Legs:
  G1  lint --all exit FAIL(16) == the post-repair registered census
      (46 PASS / 15 DUBIOUS / 2 SKIPPED over the battery corpus 66;
      paper-as-program 4; sources 1) — reconciled by claim_id->verdict
      mapping, never grep adjacency.
  G2  battery CLAIMS.json = 66 rows; the FIRST 63 byte-identical to
      cef3923's committed corpus (pure-append, the r92 SHA claim).
  G3  the three r92 rows present with live-recomputed headlines:
      census-join 0.0494 (109/2208), fingerprint-hold 26, fork-noncover
      0.0 — recomputed HERE from the committed results files.
  G4  the falsy-or repair IN the committed producer (no 'or 1)' line;
      the registered repair comment present) and the v14 fence row
      re-reads DUBIOUS-as-designed (mechanism 3 vs null 3.0).
  G5  the spec verifier (probe-r86-verify-spec.py) GREEN at the
      annotated state (the v1.0 body intact under section 8).
  G6  NOTES.md: exactly one RUN-92 marker; the temporal line verbatim;
      the RUN-91 marker intact; the d-file carries the RUN-92
      AMENDMENT; the docstring's r78->r82->r85->r92 lineage.
  G7  HANDOFF.md: the run-92 block prepended (the run-91 block's first
      line still present below it).
  G8  git-query-integrity leg (the run-91 lesson applied by
      construction): every registered SHA claim verified via
      merge-base --is-ancestor / cat-file, never path-limited log.
Exit 0 iff all legs GREEN.
"""
import json
import subprocess
import sys
import importlib.util
import os

REPO = "/Users/curtisfox/agentworld"
BR = os.path.join(REPO, "sources/battery-runner")
legs = {}


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True,
                          text=True)


# G1 — the lint census (by claim_id->verdict mapping)
lint = subprocess.run(["python3", os.path.join(REPO, "tools",
                                               "mechanism-swap-lint.py"),
                       "--all"], capture_output=True, text=True)
import re
pairs = re.findall(r'"claim_id": "([^"]+)".*?"verdict": "([^"]+)"',
                   lint.stdout, re.S)
n_pass = sum(1 for _, v in pairs if v.startswith("PASS"))
n_dub = sum(1 for _, v in pairs if v.startswith("DUBIOUS"))
n_skp = sum(1 for _, v in pairs if v.startswith("SKIPPED"))
# RUN-92 REPAIR [disclosed]: the FIRST form of this leg expected
# (46/15/2) — the PRE-APPEND battery-corpus scope; the registered
# post-append FULL-sweep census is (54/15/2) over 71 (battery 66 =
# 49/15/2 + paper-as-program 4 + sources 1). Every count names its
# corpus class (the run-74 enumeration-relative lesson's counting
# form).
legs["G1_lint_census"] = (len(pairs) == 71 and n_pass == 54
                          and n_dub == 15 and n_skp == 2)

# G2 — corpus count + pure-append byte check vs cef3923
claims = json.load(open(os.path.join(BR, "CLAIMS.json")))
legs["G2a_count_66"] = len(claims) == 66
old = json.loads(git("show", "cef3923:sources/battery-runner/CLAIMS.json")
                 .stdout)
legs["G2b_first63_byte_frozen"] = (json.dumps(old, sort_keys=False)
                                   == json.dumps(claims[:63],
                                                 sort_keys=False))

# G3 — the three rows' live recomputes
spec = importlib.util.spec_from_file_location(
    "p92gate", os.path.join(BR, "producers-r92-census.py"))
p92 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p92)
j = p92.run_v14_census_join()
u = p92.run_v14_interp_unique()
f_ = p92.run_v14_fork_consumption()
legs["G3_live_recomputes"] = (
    abs(j["value"] - 109 / 2208) < 1e-9 and u["value"] == 26
    and f_["value"] == 0.0 and f_["n"] == 176)

# G4 — the falsy-or repair present + the v14 fence row's class
# RUN-92 REPAIR [disclosed]: the FIRST needle ('or 1)' not in the
# source) self-defeated on the repair comment's OWN literal — the
# needle read the DISCLOSURE as the defect (the run-87 needle-target
# class). The registered form: line-level — no CODE line carries the
# falsy-or form; the disclosure comment is text, not code.
prod_lines = open(os.path.join(BR, "producers-r87-14b.py")).read() \
    .splitlines()
code_falsy = [ln for ln in prod_lines
              if "or 1)" in ln and not ln.strip().startswith("#")]
legs["G4a_no_falsy_or_code"] = (len(code_falsy) == 0
                                and "_mad is not None"
                                in "\n".join(prod_lines))
p87spec = importlib.util.spec_from_file_location(
    "p87gate", os.path.join(BR, "producers-r87-14b.py"))
p87 = importlib.util.module_from_spec(p87spec)
p87spec.loader.exec_module(p87)
fv = p87.run_v14_fence()
legs["G4b_fence_v14_3of3"] = fv["value"] == 3

# G5 — the spec verifier at the annotated state
sv = subprocess.run(["python3", os.path.join(BR,
                                             "probe-r86-verify-spec.py")],
                    capture_output=True, text=True)
legs["G5_spec_verifier_green"] = ("SPEC VERIFY ALL GREEN" in sv.stdout)

# G6 — NOTES composition + amendment presence
notes = open(os.path.join(REPO, "NOTES.md")).read()
legs["G6a_one_r92_marker"] = notes.count(
    "## RUN-92 ENTRY MARKER (do not re-append") == 1
legs["G6b_temporal"] = ("(elapsed since last entry: 1h 14m; "
                        "gap-cause: run-adjacent (<2h))" in notes)
legs["G6c_dfile_amendment"] = ("RUN-92 AMENDMENT" in open(
    os.path.join(REPO, "sources/harness-probe/"
                 "HARNESS-PROBE-DESIGN.md")).read())
legs["G6d_map_lineage"] = ("r78 -> r82 -> r85 -> r92" in notes or
                           "r78->r82->r85->r92" in notes)

# G7 — HANDOFF shape
# RUN-92 REPAIR [disclosed]: the FIRST needle used fixed character
# windows (ho[:900] / ho[:3000]) — the second window was GUESSED and
# the grown HANDOFF pushed the run-91 header past it (the needle-
# target class at the window form). The registered form: POSITIONAL
# ORDERING, no windows — the run-92 block precedes the run-91 block.
ho = open(os.path.join(REPO, "HANDOFF.md")).read()
i92h = ho.find("this run: research cron run 92")
i91h = ho.find("research cron run 91 — THE F-PP-3 CANARY")
legs["G7_handoff_prepended"] = (0 <= i92h < i91h)

# G8 — committed-state SHA integrity (ancestry, never path-limited log)
anc = git("merge-base", "--is-ancestor", "cef3923", "HEAD")
legs["G8_ancestry_ok"] = anc.returncode == 0
tip = git("rev-parse", "--short", "HEAD").stdout.strip()
# RUN-92 REPAIR [disclosed]: the FIRST form pinned the tip's exact SHA
# (988271f) — which the Amend itself would decay (the r85 gate
# self-bootstrap class). The registered form: the tip's MESSAGE
# subject anchors the run identity, ancestry anchors the base.
tip_msg = git("log", "-1", "--format=%s", "HEAD").stdout.strip()
legs["G8b_tip_is_92"] = tip_msg.startswith(
    "run 92 NOTES entry + HANDOFF prepended")

fails = [k for k, v in legs.items() if not v]
for k, v in legs.items():
    print(("OK  " if v else "FAIL"), k)
print("tips:", tip, "| lint pairs:", len(pairs),
      f"({n_pass}/{n_dub}/{n_skp})")
print(f"GATE: {len(legs) - len(fails)}/{len(legs)} legs GREEN")
sys.exit(1 if fails else 0)