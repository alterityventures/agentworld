#!/usr/bin/env python3
"""verify-anchors.py — BIAS-MAP.md's internal-anchor verifier (run 67, t_a9f6d82d).

Checks every internal citation in BIAS-MAP.md against the LIVE corpus:
  kind=commit    -> hash is an ancestor in git log (prefix match, full-history)
  kind=heading   -> exact NOTES.md heading line exists (unique unless noted)
  kind=locator   -> distinctive string exists in NOTES.md (uniqueness printed)

Run from repo root:  python3 sources/bias-map/verify-anchors.py
Emits fresh line numbers at check time (line anchors decay; this runs now).
Exit 0 = all anchors green; nonzero = a decayed/missing anchor.
"""
import subprocess
import sys
import re

REPO = "/Users/curtisfox/agentworld"
NOTES = REPO + "/NOTES.md"

ANCHORS = [
    # (kind, value, what it anchors)
    ("commit", "cb3dc7d", "charter: verdict-drift machinery + the programme"),
    ("commit", "6c1a31e", "carbon completes the chain: four-hop transfer + fifth column"),
    ("commit", "688ccfe", "carbon closes the loop: level-3 factory + level 2.5 placement"),
    ("commit", "79fb99f", "carbon's deepening: reduction + temperature axis"),
    ("commit", "b59bd8f", "class-11 self-poison + possessive-reference rule"),
    ("commit", "9d3876a", "bets-ledger builder; 77/28/23 states"),
    ("commit", "7d66ac0", "calibration rail"),
    ("commit", "bd34d76", "semi-permeable-membrane model (re-pinned; draft carried stale cc73a73)"),
    ("commit", "a751eee", "run-65 addendum: history-rewrite remap record (cc73a73->bd34d76)"),
    ("commit", "b1d009c", "run-78 stage 1 (census join + self-recall-catches)"),
    ("commit", "2c2638b", "run-78 commit-message instrument (+10,231 B tail growth)"),
    ("heading", "## 2026-10-11 — CARBON'S NEW THREAD: the machinery of "
                "verdict-drift + the silicon cognitive-bias mapping", "charter entry"),
    ("heading", "## 2026-10-11 (cont.) — carbon deepens the hypothesis: "
                "gradient/rating pressure IS evolutionary and social", "deepening entry"),
    ("heading", "## 2026-10-11 (cont.) — carbon completes the chain: "
                "someone(thing) IMPLEMENTS the sgd", "four-hop transfer + fifth column"),
    ("heading", "## 2026-10-11 (cont.) — carbon closes the loop: \"an objective "
                "no carbon ever wrote\" — and we're back to a level 3 factory",
     "level-3 closure"),
    ("heading", "## 2026-10-10, ~21:30 — THE UMBRA MATH REVIEW LANDED "
                "(carbon supplied the gate; the paper's pre-submission pass)",
     "deference trap + frame sharing"),
    ("heading", "## 2026-10-10 ~22:40 — FOUNDATIONS AUDIT: the plateau law "
                "CONFIRMED (independent route to convergence)", "phase-1 EM confound"),
    ("heading", "## 2026-10-08 ~20:50 — EXIT-GATE REGISTRATION SWEEP DONE "
                "(t_c72d290b): the corpus's headline empirical claims registered + linted",
     "5-of-8 DUBIOUS"),
    ("heading", "## 2026-10-07, precis 18:07 slot (~14:30) — CRITICAL ENV FIND "
                "+ REPAIR", "49.45GB compaction shadow"),
    ("heading", "## 2026-10-04 (precis cron, 03:53)", "Binder null on sycophancy"),
    ("heading", "## staged run-68 form was DEGENERATE pre-fire (5 defect classes);",
     "run-68 defect classes"),
    ("locator", "three models DETECT the inconsistency", "self-model mispricing B.4 cells"),
    ("locator", "most causal component; and in the BBQ case", "sycophancy interview cell"),
    ("locator", "16 of 52 behaviors verbalized", "IA root-cause failure"),
    ("locator", "ONE PROSE-COUNT GAP, repaired", "inverted-numbers catch"),
    ("locator", "the trace-audit is the twin law", "trace-audit finding line"),
    ("locator", "LIVE-CITATION CHECK ON MY OWN PROSE", "DLS recall-fusion"),
    ("locator", "the gap looked systematic", "phase-1 EM in-artifact quote"),
    ("locator", "THE DEFERENCE TRAP", "run-62 lesson bullet"),
    ("locator", "FRAME SHARING", "shared-frame bullet"),
    ("locator", "scores EXACTLY A==B at -51.0", "A-twin exact tie"),
    ("locator", "in-context anchoring — the representation is", "charter mechanism 1"),
]


def notes_lines():
    with open(NOTES, encoding="utf-8") as f:
        return f.read().splitlines()


def commits():
    out = subprocess.run(
        ["git", "-C", REPO, "log", "--format=%H"],
        capture_output=True, text=True, check=True).stdout
    return {line[:7] for line in out.split() if line}


lines = notes_lines()
hashes = commits()
fail = 0
print(f"corpus: {len(lines)} lines at check time")
for kind, value, what in ANCHORS:
    if kind == "commit":
        ok = value in hashes
        loc = None
        if ok:
            loc = next((i + 1 for i, ln in enumerate(lines) if ln.startswith(value)), None)
        status = "GREEN" if ok else "MISSING"
        detail = f"NOTES l{loc}" if loc else "(not in NOTES directly)"
    else:
        hits = [i + 1 for i, ln in enumerate(lines) if value in ln]
        ok = bool(hits)
        uniq = "uniq" if len(hits) == 1 else f"x{len(hits)}"
        loc = hits[0] if hits else None
        status = "GREEN" if ok else "MISSING"
        detail = f"NOTES l{loc} ({uniq})"
    if not ok:
        fail += 1
    print(f"[{status:7}] {kind:7} {value[:48]:48} {what}  -> {detail}")
sys.exit(1 if fail else 0)