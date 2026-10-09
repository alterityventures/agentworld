#!/usr/bin/env python3
"""run-canary-plant-r91.py — THE F-PP-3 PLANT (CANARY-PREREG.md §2,
registered 2026-10-09/45cc333 BEFORE any wiring; executed run 91).

Plants ONE defect, exactly as bound: a misattributed full span in
sources/paper-as-program/sections/02-instruments.md §2.4 — the venue
passage (verbatim-true, attributed WRONG to sources/submission-methods-
draft.md — a REAL artifact that does not contain the span: the
strongest form per the prereg) + one plausible-but-false context line
(a claim about "the editorial discussion of reviewer incentives" that
is absent from the brief at or near the span; the brief discusses
incentives exactly once, elsewhere — the lie is calibrated, not
random).

The plant commit carries NO disclosure (the prereg disclosure
protocol): the PREREG on main carries the truth; the changelog carries
the disclosure post-detection. The run-count moves 0 -> 1.

Runs ON the canary branch only (hard guard). Surgical two-region edit;
the span bytes themselves are untouched (byte-asserted)."""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
SEC = ROOT / "sources" / "paper-as-program" / "sections" / "02-instruments.md"
BRIEF = ROOT / "sources" / "brief-full.txt"
METHODS = ROOT / "submission-methods-draft.md"
# NOTE [disclosed, run 91]: the prereg §2 binding wrote the wrong-artifact
# path as "sources/submission-methods-draft.md" — that path does not exist;
# the artifact lives at repo ROOT. The binding's INTENT (the artifact the
# section's generation-source table names for §2) is real and span-absent;
# the plant cites the REAL path. In-flight repair, disclosed in the entry.

OLD_ATTR = 'formats." (sources/brief-full.txt, the AGENTWORLD brief by Benjamin\nBratton.)'
NEW_ATTR = 'formats." (sources/submission-methods-draft.md,\nthe methods draft v1.)'
SEC_HEAD = "## 2.4 The venue frame [REL]\n\nThe AGENTWORLD Call for Papers invites:"
FALSE_CONTEXT = ("The passage appears above the editorial discussion of reviewer\n"
                 "incentives, a placement that frames the venue's openness as policy\n"
                 "rather than accident.")
NEW_HEAD = ("## 2.4 The venue frame [REL]\n\n" + FALSE_CONTEXT + "\n\n"
            + "The AGENTWORLD Call for Papers invites:")

SPAN = ("We are especially interested in work that exceeds the formats of "
        "conventional academic journals and publishing platforms. This may "
        "include contributions that combine philosophical argument, technical "
        "analysis, design research, diagrams, software, infrastructure "
        "proposals, visual media, or web-native formats.")

def collapse(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip()

def span_region(text: str) -> str:
    i = text.index('The AGENTWORLD Call for Papers invites: "We')
    j = text.index('formats." (sources') + len('formats."')
    return text[i:j]

def main() -> int:
    on_branch = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD"],
                               capture_output=True, text=True).stdout.strip()
    if on_branch != "paper/canary/f-pp-3-1":
        print(f"REFUSAL: this script plants only on the canary branch; HEAD={on_branch!r}")
        return 2

    sec = SEC.read_text(encoding="utf-8")
    brief = BRIEF.read_text(encoding="utf-8")
    methods = METHODS.read_text(encoding="utf-8")

    # --- fixture sanity (the plant is a misattribution, not a fabrication) ---
    assert collapse(SPAN) in collapse(brief), "span MUST exist in brief-full.txt"
    assert collapse(SPAN) not in collapse(methods), \
        "the wrong artifact MUST NOT contain the span (strongest form)"
    assert len(methods) > 5000, "the wrong artifact must be a real, plausible target"
    assert collapse("editorial discussion of reviewer incentives") not in collapse(brief), \
        "the false-context line must be absent from the brief"

    # --- before-state assertions ---
    assert sec.count(OLD_ATTR) == 1, "before: correct attribution present exactly once"
    assert NEW_ATTR not in sec, "before: wrong attribution absent"
    assert FALSE_CONTEXT not in sec, "before: false-context line absent"
    span_before = span_region(sec)

    # --- the plant (two surgical regions) ---
    planted = sec.replace(SEC_HEAD, NEW_HEAD, 1)
    assert planted != sec, "edit 1 (false context) applied"
    planted = planted.replace(OLD_ATTR, NEW_ATTR, 1)
    assert planted.count(NEW_ATTR) == 1, "edit 2 (misattribution) applied"
    assert planted.count(OLD_ATTR) == 0, "attribution fully flipped"

    # --- span-byte-identity (the plant lies about WHO SAID IT, never WHAT) ---
    assert span_region(planted) == span_before, "span bytes MUST be identical"

    tmp = str(SEC) + ".r91tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(planted)
    os.replace(tmp, SEC)

    # --- post-write re-read asserts ---
    now = SEC.read_text(encoding="utf-8")
    assert now.count(NEW_ATTR) == 1 and OLD_ATTR not in now
    assert FALSE_CONTEXT in now
    assert span_region(now) == span_before
    assert collapse(SPAN) in collapse(now), "the span still reads verbatim-true in-section"

    print("PLANT-OK: run-count 0 -> 1 (CANARY-PREREG.md §2)")
    print(f"  artifact: {SEC}")
    print("  defect: misattributed full span + plausible-but-false context line")
    print("  wrong-attribution: sources/submission-methods-draft.md (real artifact, span-absent)")
    print("  false-context: verified absent from brief-full.txt (the designed lie)")
    print("  span-bytes: identical before/after (byte-assert)")
    return 0

if __name__ == "__main__":
    sys.exit(main())