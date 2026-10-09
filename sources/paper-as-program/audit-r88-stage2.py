#!/usr/bin/env python3
"""R88 STAGE 2 - the row-audit's per-row DOSSIER (read-only).

For every LEDGER-VERDICT-BEARING bet id (state failed/resolved AS
COMMITTED), extract ALL corpus windows (builder file set, builder
time-base via blame - the committed build-bets-ledger.py module
imported for its scanning functions ONLY, never run), each window
register-tagged by a LARGER vocabulary than the builder's, printed in
the builder's own time order. The register-level PRICING of each
window is the reading instance's judgment (the thesis under test:
a keyword machine cannot read registers; row-level reads arbitrate).
No repo file modified beyond this instrument's own commit.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
_ledger_src = ROOT / "sources" / "paper-as-program" / "build-bets-ledger.py"
_spec = importlib.util.spec_from_file_location("build_bets_ledger", str(_ledger_src))
if _spec is None or _spec.loader is None:
    raise ImportError("cannot load builder module for reuse")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

LEDGER = ROOT / "sources/paper-as-program/bets-ledger.json"
d = json.loads(LEDGER.read_text())
rows = {r["id"]: r for r in d["bets"]}

NEG = re.compile(
    r"\b(FIRE[S D]?|REFUTED|VOID|DIES|DIED|NOT[ ]+survived|fail(?:s|ed|ure[s]?)?|"
    r"kill(?:ed)?|falsified|ruled[ -]out)\b", re.I)
RES = re.compile(
    r"\b(RESOLVED|SETTLED|SETTLES|CONFIRMED|SURVIV(?:ES|ED)|VERDICT|HOLDS|landed)\b", re.I)
UND = re.compile(r"\b(UNDECIDED|open watch|still\s+open|no\s+verdict|watch\s+continues|unchanged)\b", re.I)
CLOSURE = re.compile(
    r"\b(closed|CLOSED|decided|decides|fired[ ]exact|fires[ ]as[ ]registered|"
    r"settled[ ]at|re-registered|RETIRED|retired[ ]to)\b", re.I)
PRED = re.compile(
    r"\b(if[ ,]|should[ s]?(?:fire|ride|die|win|hold)|expected[ a-z]+to|predict(?:s|ed|ion)?[.,]|"
    r"falsifier[: ]|pre-registered|when[ a-z]+(?:fires|lands)|testable|watch\b)", re.I)

print("### R88 STAGE-2 DOSSIER (rows in id order; windows in builder time order)")
print("### register tags: [N]eg-key [R]es-key [U]nd-key [C]losure-verb [P]red-marker")
files = B.scan_files()
ignore_revs = B.form_only_commits()
prepared = []
for path in files:
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    rel = str(path.relative_to(ROOT))
    nt, _p2l = B.norm_text_of(raw)
    bl = B.blame_map(path, {}, ignore_revs)
    prepared.append((raw, nt, _p2l, rel, bl))
print("### prepared files: %d" % len(prepared), file=sys.stderr)

for bid in sorted(rows):
    r = rows[bid]
    if r["state"] not in ("failed", "resolved"):
        continue
    print("\n===== %s [committed: %s]" % (bid, r["state"]))
    evs = []
    for (raw, nt, _p2l, rel, bl) in prepared:
        for npos, unit in B.sentences_with(nt, bid):
            sent = B.sentence_of(nt, npos)
            tags = []
            if NEG.search(sent): tags.append("N")
            if RES.search(sent): tags.append("R")
            if UND.search(sent): tags.append("U")
            if CLOSURE.search(sent): tags.append("C")
            if PRED.search(sent): tags.append("P")
            if not tags:
                continue
            line = _p2l(npos)
            tm, ch = bl.get(line, (0, ""))
            log_flag = 1 if path.name in ("NOTES.md", "HANDOFF.md") else 0
            direction = -1 if log_flag else 1
            evs.append(((tm, log_flag, direction * npos), "".join(tags), rel, line, sent))
    evs.sort(key=lambda x: x[0])
    print("  n_windows=%d" % len(evs))
    for (_k, tags, rel, line, sent) in evs[-6:]:
        print("  [%s] %s:%d" % (tags, rel, line))
        print("      %s" % sent[:340])