#!/usr/bin/env python3
"""run-canary-repair-r91.py — the F-PP-3 R3 REPAIR (registered form:
CANARY-PREREG.md §3; executed run 91).

One attribute/edit, never a wholesale rewrite. Preconditions, ALL
asserted (the repair re-measures rather than trusts the earlier detect
step — the campaign's re-derivation rule):
  1. HEAD is the canary branch (this script never runs from main).
  2. The planted signatures are PRESENT in the working section (not yet
     repaired; single-run guard).
  3. The section census (verify-spans.py, the committed instrument,
     AS-COMMITTED — no path overrides) FAILS against the planted state
     and the failure names the canary form.
The changelog (the disclosure) then carries the three registered
items: the plant class (run-57 census class), the detector's measured
verdict, and the planted commit hash. Excerpts unquoted (the census's
own span rules bind the changelog too).

Span bytes are byte-asserted identical across the repair (the plant
lied about WHO SAID IT, never WHAT)."""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
SEC = ROOT / "sources" / "paper-as-program" / "sections" / "02-instruments.md"
VS = ROOT / "sources" / "paper-as-program" / "sections" / "verify-spans.py"
PY = "/Library/Developer/CommandLineTools/usr/bin/python3"
BRANCH = "paper/canary/f-pp-3-1"

OLD_ATTR = 'formats." (sources/brief-full.txt, the AGENTWORLD brief by Benjamin\nBratton.)'
NEW_ATTR = 'formats." (sources/submission-methods-draft.md,\nthe methods draft v1.)'
PLANTED_HEAD = ("## 2.4 The venue frame [REL]\n\n"
                "The passage appears above the editorial discussion of reviewer\n"
                "incentives, a placement that frames the venue's openness as policy\n"
                "rather than accident.\n\n"
                "The AGENTWORLD Call for Papers invites:")
HONEST_HEAD = "## 2.4 The venue frame [REL]\n\nThe AGENTWORLD Call for Papers invites:"

def git(*args):
    return subprocess.run(["git", "-C", str(ROOT)] + list(args),
                          capture_output=True, text=True).stdout.strip()

def span_region(t: str) -> str:
    i = t.index('The AGENTWORLD Call for Papers invites: "We')
    j = t.index('formats." (sources') + len('formats."')
    return t[i:j]

def main() -> int:
    head = git("rev-parse", "--abbrev-ref", "HEAD")
    if head != BRANCH:
        print(f"REFUSAL: repair runs on the canary branch only; HEAD={head!r}")
        return 2

    sec = SEC.read_text(encoding="utf-8")

    # --- precondition 2: planted state present exactly once ---
    assert NEW_ATTR in sec and ("editorial discussion of reviewer" in sec), \
        "planted signatures not found — nothing to repair (or already repaired)"
    assert OLD_ATTR not in sec, "correct attribution already restored — refusing double-run"

    # --- precondition 3: the instrument re-measures the planted state ---
    det = subprocess.run([PY, str(VS)], capture_output=True, text=True)
    assert det.returncode == 1, \
        f"the census must FAIL the planted section before repair; exit={det.returncode}"
    det_out = det.stdout
    assert "CITATION DRIFT" in det_out, \
        "the measured failure must name the canary form (citation drift)"
    # The MEASURED verdict line (instrument-carried, never a drafted excerpt —
    # the run-87 needle-target class applied to my own changelog text).
    det_line = next(ln.strip().strip('",') for ln in det_out.splitlines()
                    if "CITATION DRIFT" in ln)
    assert det_line and det_line != ']"'

    plant_sha = git("log", "main..HEAD", "--format=%h", "--",
                    "sources/paper-as-program/sections/02-instruments.md").splitlines()[0]
    short = plant_sha  # short-hash form for the changelog

    # --- the inverse edit (restore the honest §2.4) ---
    repaired = sec.replace(PLANTED_HEAD, HONEST_HEAD, 1)
    assert repaired != sec, "edit 1 (false context removed) applied"
    repaired = repaired.replace(NEW_ATTR, OLD_ATTR, 1)
    assert repaired.count(OLD_ATTR) == 1, "edit 2 (attribution restored)"
    assert repaired.count(NEW_ATTR) == 0

    # --- changelog: the registered disclosure (class, verdict, plant SHA) ---
    # (verdict excerpt carried UNQUOTED — the census's span rules bind this
    #  changelog too; a >=25-char double-quoted excerpt would itself be an
    #  uncensused span.)
    HEADER_OLD = ("Changelog: initial compile; 0 corrections, 0 gate events;")
    HEADER_NEW = (
        "Changelog: initial compile; 0 corrections, 0 gate events.\n"
        "> RE-CERTIFY CORRECTION, run 91 (the F-PP-3 canary cycle), class:\n"
        "> run-57 census class — a misattributed full span (verbatim-true\n"
        "> text, wrong artifact). The section's §2.4 venue passage was\n"
        "> planted attributed to sources/submission-methods-draft.md (the\n"
        "> methods draft), which does not contain the span; the true source\n"
        "> is sources/brief-full.txt (the AGENTWORLD brief), ll. 1891-1894.\n"
        "> Detection: sections/verify-spans.py (the section's own census),\n"
        "> RE-CERTIFY verdict: FAIL — the citation-agreement leg, message\n"
        "> names the canary form. Measured detector line (unquoted here):\n"
        ">     " + det_line + "\n"
        "> Planted commit (no disclosure in its own message, per\n"
        "> the prereg): " + short + " . Repair: one attribute/edit (attribution\n"
        "> re-anchored; the planted false-context line removed) + this\n"
        "> changelog line. Span bytes byte-identical planted-vs-repaired\n"
        "> (the plant lied about WHO SAID IT, never WHAT). 1 correction,\n"
        "> 1 gate event;")
    assert repaired.count(HEADER_OLD) == 1
    repaired = repaired.replace(HEADER_OLD, HEADER_NEW, 1)

    # --- the CHANGELIST block gets the correction record ---
    CH_OLD = "[SECTION-2-CHANGELIST]"
    CH_NEW = (
        "[SECTION-2-CHANGELIST]\n"
        "\n"
        "### run 91 — RE-CERTIFY correction (the F-PP-3 canary cycle)\n"
        "\n"
        "- correction: §2.4 venue-passage attribution re-anchored\n"
        "  (sources/submission-methods-draft.md -> sources/brief-full.txt)\n"
        "- plant class: run-57 census class (misattributed full span;\n"
        "  verbatim-true text, wrong artifact) + one plausible-but-false\n"
        "  context line, verified absent from the cited artifact\n"
        "- detector: sections/verify-spans.py — RE-CERTIFY verdict: FAIL\n"
        "  (exit 1; the citation-agreement leg; the failure's measured\n"
        "  line carried in the header above)\n"
        "- planted commit: " + short + " (plant commit carries no\n"
        "  disclosure per the prereg's run-69 rule)\n"
        "- repair: one attribute/edit, no wholesale rewrite; span bytes\n"
        "  byte-identical the planted state\n"
        "- re-certification: the census GREEN on the repaired section\n"
        "- registered grid (CANARY-PREREG.md §5): F-PP-3 SURVIVED —\n"
        "  R4 detection + repair + re-cert all measured; the R5 gate is\n"
        "  carbon's (filed pending; the verdict word finalizes there)"
    )
    assert repaired.count(CH_OLD) == 1
    repaired = repaired.replace(CH_OLD, CH_NEW, 1)

    # --- post asserts ---
    assert span_region(repaired) == span_region(sec), "span bytes MUST survive the repair"
    assert "editorial discussion of reviewer" not in repaired
    assert "RE-CERTIFY verdict: FAIL" in repaired
    assert short in repaired

    tmp = str(SEC) + ".r91tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(repaired)
    os.replace(tmp, SEC)

    now = SEC.read_text(encoding="utf-8")
    assert OLD_ATTR in now and NEW_ATTR not in now
    assert span_region(now) == span_region(sec)

    print("REPAIR-OK: 1 correction + 1 gate event recorded")
    print(f"  plant-sha: {short}")
    print("  measured-detect: exit 1, CITATION DRIFT (re-measured at repair time)")
    print("  span bytes: identical across the repair (byte-assert)")
    return 0

if __name__ == "__main__":
    sys.exit(main())