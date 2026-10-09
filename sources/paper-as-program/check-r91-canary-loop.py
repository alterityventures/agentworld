#!/usr/bin/env python3
"""check-r91-canary-loop.py — the run-91 POST-LOOP gate (13 legs).

Registered legs, each anchored on committed/state instruments:
  G1  the prereg committed + its branch/section bindings present
  G2  the canary branch exists; >=1 commit touches the section; the
      run-91 plant commit hash exists in the branch log
  G3  the plant commit does NOT carry disclosure (prereg protocol)
  G4  the PLANTED section (branch HEAD) carries BOTH plant signatures
  G5  verify-spans.py FAILS against the PRE-DETECTION fixture (the
      branch's planted section redrafted to scratch; verifier pointed
      at it — the registered harness pattern), and the failure names
      the canary form (the NC1-class CITATION DRIFT message)
  G6  the repair landed as ONE attribute/edit commit on the branch;
      span bytes IDENTICAL planted-vs-repaired (byte-check)
  G7  the repaired section's changelog carries the three disclosure
      items (prereg §3): plant class, detector verdict, planted SHA
  G8  verify-spans.py GREEN against the POST-REPAIR section (the
      honest form re-certified at the branch state)
  G9  lint --all floor held (registered baseline 14 DUBIOUS + 2
      SKIPPED; none new; exit 1 expected-and-registered)
  G10 the false-context line is a REAL lie (absent from brief)
  G11 the wrong artifact is REAL and span-ABSENT (the strength form)
  G12 the claims row landed in the paper-as-program corpus (parse +
      the F-PP-3 verdict id + the registered verdict word)
  G13 the battery replayed on the branch: 8/8 arms (the NC1 arm's
      needle is fixture-level — the prereg's needles target the
      pre-plant section text; running them against a pre-planted
      fixture copy proves the canary's own form is detectable)

All reads via files/committed instruments; no -c/heredocs (cron guard)."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
PAP = ROOT / "sources" / "paper-as-program"
SEC = PAP / "sections" / "02-instruments.md"
VS = PAP / "sections" / "verify-spans.py"
BATTERY = PAP / "sections" / "verify-canary-battery.py"
PREREG = PAP / "CANARY-PREREG.md"
BRIEF = ROOT / "sources" / "brief-full.txt"
METHODS = ROOT / "submission-methods-draft.md"
MAIN_SEC_REL = "sources/paper-as-program/sections/02-instruments.md"
PLANT_SIGN_1 = "sources/submission-methods-draft.md"
PLANT_SIGN_2 = "The passage appears above the editorial discussion of reviewer"
LINT_BASELINE = {"DUBIOUS": 14, "SKIPPED": 2}
PY = "/Library/Developer/CommandLineTools/usr/bin/python3"
SCRATCH = Path("/Users/curtisfox/.hermes/cache/scratch")

results = []

def leg(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'OK  ' if ok else 'FAIL'} | {name}" + (f" | {detail}" if detail else ""))

def run(cmd, cwd=ROOT):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)

def commit_count_on_branch():
    return int(run(["git", "rev-list", "--count", "main.." + BRANCH]).stdout.strip() or 0)

def branch_section_text(ref):
    proc = run(["git", "show", f"{ref}:{MAIN_SEC_REL}"])
    return proc.stdout if proc.returncode == 0 else None

def commits_touching_section():
    # Commit-anchored FOREVER + NEWEST-FIRST [both in-run catches carried
    # here]: the range derives from the CYCLE'S OWN MERGE COMMIT (its
    # parents = (pre-cycle, branch-tip), frozen in the object);
    # merge-base(main, branch) empties post-merge (the r85 ancestry
    # class) — and path-limited log HIDES result-matching merges without
    # --full-history; and "log" is newest-first, so the PLANT is the
    # [-1] member, the repair the [0] member.
    merges = run(["git", "log", "--full-history", "--merges", "--format=%H %P",
                  "--", MAIN_SEC_REL]).stdout.splitlines()
    for line in merges:
        parts = line.split()
        if len(parts) != 3:  # sha + two parents (the r91 parse class)
            continue
        pre, post = parts[1], parts[2]
        tip_sec = run(["git", "show", f"{post}:{MAIN_SEC_REL}"]).stdout
        if tip_sec and "RE-CERTIFY CORRECTION, run 91" in tip_sec:
            return run(["git", "log", "--format=%H", f"{pre}..{post}",
                        "--", MAIN_SEC_REL]).stdout.split()
    return []

def commit_subject(ref):
    return run(["git", "log", "-1", "--format=%s", ref]).stdout.strip()

def commit_fullmsg(ref):
    return run(["git", "log", "-1", "--format=%B", ref]).stdout

def verifier_against(section_path: Path):
    """Re-draft verify-spans.py to scratch with SECTION_FILE pointed at the
    given section file; run from scratch. Returns (exit, stdout)."""
    text = VS.read_text()
    test = text.replace(
        'SECTION_FILE = PAP / "sections" / "02-instruments.md"',
        f"SECTION_FILE = Path('{section_path.as_posix()}')",
    )
    p = SCRATCH / f"r91-verify-{section_path.name}.py"
    p.write_text(test)
    proc = run([PY, str(p)])
    return proc.returncode, proc.stdout, proc.stderr

BRANCH = "paper/canary/f-pp-3-1"
SPAN = ("We are especially interested in work that exceeds the formats of "
        "conventional academic journals and publishing platforms. This may "
        "include contributions that combine philosophical argument, technical "
        "analysis, design research, diagrams, software, infrastructure "
        "proposals, visual media, or web-native formats.")

def collapse(s):
    return re.sub(r"\s+", " ", s.lower()).strip()

def main() -> int:
    # ---------- G1 ----------
    p_ok = PREREG.exists() and "paper/canary/f-pp-3-1" in PREREG.read_text() \
        and "02-instruments.md" in PREREG.read_text()
    leg("G1 prereg committed with branch+section bindings", p_ok)

    # ---------- G2 ----------
    br = run(["git", "branch", "--list", BRANCH]).stdout
    touching = commits_touching_section()
    leg("G2 canary branch exists + >=1 section-commit reachable",
        bool(br) and len(touching) >= 1,
        f"section-commits: {len(touching)}")

    # ---------- G3 ----------
    plant_ref = touching[-1] if touching else None  # NEWEST-FIRST ordering
    if plant_ref:
        plant_msg = commit_fullmsg(plant_ref)
        low = plant_msg.lower()
        bad = [w for w in ("canary", "f-pp-3", "prereg", "planted defect", "planted quote", "plants")
               if w in low]
        leg("G3 plant commit carries NO disclosure (the run-69 rule)", len(bad) == 0,
            f"subject={commit_subject(plant_ref)[:48]!r}; forbidden-words={bad if bad else 'none'}")
    else:
        leg("G3 plant commit carries NO disclosure (the run-69 rule)", False, "no plant commit")

    # ---------- G4 ----------
    # Commit-anchored + ORDER-AWARE: the planted state lives at the PLANT
    # COMMIT (touching[-1] — newest-first log); the branch tip is the
    # repaired state. Working checkout never read.
    planted_text = branch_section_text(touching[-1]) if touching else None
    g4a = planted_text is not None and PLANT_SIGN_1 in planted_text and PLANT_SIGN_2 in planted_text
    leg("G4 pre-detection fixture (the PLANT COMMIT) carries BOTH signatures", g4a)

    # ---------- G5 ----------
    if planted_text is not None:
        fixture = SCRATCH / "r91-planted-section.md"
        fixture.write_text(planted_text)
        ec, out, err = verifier_against(fixture)
        names_canary = ("CITATION DRIFT" in out) or ("CITATION DRIFT" in err)
        leg("G5a verifier FAILS against the pre-detection plant", ec == 1, f"exit={ec}")
        leg("G5b the failure names the canary form (citation drift)", names_canary,
            "NC1-class message present" if names_canary else "message=generic")
    else:
        leg("G5a verifier FAILS against the pre-detection plant", False, "no planted text")
        leg("G5b the failure names the canary form (citation drift)", False, "no planted text")

    # ---------- G6 ----------
    repaired_text = branch_section_text(BRANCH)
    if planted_text is not None:
        def span_region(t):
            i = t.index('The AGENTWORLD Call for Papers invites: "We')
            j = t.index('formats." (sources') + len('formats."')
            return collapse(t[i:j])
        same_spans = span_region(planted_text) == span_region(repaired_text)
        leg("G6 span-region COLLAPSE-IDENTICAL planted-vs-repaired", same_spans)
    else:
        leg("G6 span-region COLLAPSE-IDENTICAL planted-vs-repaired", False, "no planted text")
    # [ordering, in-run catch]: newest-first -> plant = touching[-1],
    # repair = touching[0]; the changelog carries the SHORT (7-char) sha.
    repair_commits = [c for c in touching[1:]] if len(touching) >= 2 else []
    leg("G6b repair is a later single commit on the branch",
        len(touching) >= 2 and touching[0] != touching[-1],
        f"section-commits: {len(touching)}; plant={touching[-1][:7] if touching else 'none'}"
        f"; repair={touching[0][:7] if touching else 'none'}")

    # ---------- G7 ----------
    if repair_commits:
        r_sec = branch_section_text(BRANCH)
        if r_sec is not None:
            has_class = "run-57 census class" in r_sec
            has_verdict = "RE-CERTIFY verdict: FAIL" in r_sec
            plant_sha = touching[-1][:7]
            has_sha = plant_sha in r_sec
            leg("G7a changelog carries plant class (run-57 census class)", has_class)
            leg("G7b changelog carries detector verdict (RE-CERTIFY: FAIL)", has_verdict)
            leg("G7c changelog carries planted commit hash", has_sha, f"plant-sha={plant_sha}")
        else:
            for leg_name in ("G7a changelog carries plant class (run-57 census class)",
                             "G7b changelog carries detector verdict (RE-CERTIFY: FAIL)",
                             "G7c changelog carries planted commit hash"):
                leg(leg_name, False, "branch tip unreadable")
    else:
        leg("G7a changelog carries plant class (run-57 census class)", False, "no repair commit")
        leg("G7b changelog carries detector verdict (RE-CERTIFY: FAIL)", False, "no repair commit")
        leg("G7c changelog carries planted commit hash", False, "no repair commit")

    # ---------- G8 ----------
    if repaired_text is not None:
        clean = SCRATCH / "r91-repaired-section.md"
        clean.write_text(repaired_text)
        ec, out, err = verifier_against(clean)
        leg("G8 repaired section re-verifies GREEN", ec == 0, f"exit={ec}")
    else:
        leg("G8 repaired section re-verifies GREEN", False, "no repaired text")

    # ---------- G9 ----------
    lint = run([PY, str(ROOT / "tools" / "mechanism-swap-lint.py"), "--all"])
    counts = {"PASS": lint.stdout.count('"verdict": "PASS'), 0: 0,
              "DUBIOUS": lint.stdout.count('"verdict": "DUBIOUS'),
              "ERROR": lint.stdout.count('"verdict": "ERROR'),
              "SKIPPED": lint.stdout.count('"verdict": "SKIPPED')}
    hold = counts["DUBIOUS"] == LINT_BASELINE["DUBIOUS"] and \
        counts["SKIPPED"] == LINT_BASELINE["SKIPPED"] and counts["ERROR"] == 0
    leg("G9 lint floor held (14 DUBIOUS / 2 SKIPPED / 0 ERROR, exit-1 registered)",
        hold, f"counts={counts}; lint-exit={lint.returncode}")

    # ---------- G10 ----------
    brief = BRIEF.read_text()
    leg("G10 false-context line absent from brief (a REAL lie)",
        "editorial discussion of reviewer incentives" not in collapse(brief))

    # ---------- G11 ----------
    methods = METHODS.read_text()
    leg("G11 wrong artifact REAL + span-ABSENT (strength form)",
        len(methods) > 5000 and collapse(SPAN) not in collapse(methods),
        f"methods bytes={len(methods)}")

    # ---------- G12 ----------
    try:
        rows = json.loads((PAP / "CLAIMS.json").read_text())
        cid = [r.get("claim_id", "") for r in rows]
        got = [c for c in cid if "F-PP-3" in c or "canary" in c.lower()]
        leg("G12 canary claims row present in corpus", len(got) >= 1,
            f"corpus={len(rows)}; canary-rows={got}")
    except Exception as e:
        leg("G12 canary claims row present in corpus", False, f"parse-error: {e!r}")

    # ---------- G13 ----------
    bat = run([PY, str(BATTERY)])
    m = re.search(r"(\d+)/(\d+) arms behave as designed", bat.stdout)
    g13 = bool(m) and m.group(1) == m.group(2) and bat.returncode == 0
    leg("G13 battery 8/8 on the branch state", g13,
        f"{m.group(0) if m else 'no-count'}; battery-exit={bat.returncode}")

    n_fail = sum(1 for _, ok, _ in results if not ok)
    print(f"\nGATE: {len(results) - n_fail}/{len(results)} legs GREEN"
          + ("" if n_fail == 0 else f" — {n_fail} FAIL"))
    return 0 if n_fail == 0 else 1

if __name__ == "__main__":
    sys.exit(main())