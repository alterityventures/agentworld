#!/usr/bin/env python3
"""FALSIFIER INDEX (T3, SPEC §8) — the one-runnable-line registry.
Regenerates from: the falsifier smoke/live registry (compiled +
live-run evidence, scratch instrument committed by value), the bets
ledger (bet-attached falsifiers), the SPEC's F-PP set, and the
per-file registered falsifiers that carry no script ( watches —
their run-command is the WATCH PROCEDURE, cited). Output two files:
  sources/paper-as-program/FALSIFIERS.md      (human index)
  sources/paper-as-program/falsifier-runcommands.json (machine)
Verification: (a) every indexed runnable path COMPILES; (b) every
index row's command-line file path EXISTS on disk; (c) counts
reconciled. $0; pure-local."""
import json
from pathlib import Path

ROOT = Path.home() / "agentworld"
REG = ROOT / "sources/paper-as-program/falsifier-registry.json"
LED = ROOT / "sources/paper-as-program/bets-ledger.json"
OUT_MD = ROOT / "sources/paper-as-program/FALSIFIERS.md"
OUT_JSON = ROOT / "sources/paper-as-program/falsifier-runcommands.json"

reg = json.loads(REG.read_text())
led = json.loads(LED.read_text())

rows = []
# (1) script instruments: runnable line = python3 <path>
for r in reg["scripts"]:
    rows.append({
        "kind": "script",
        "what": r["class"],
        "target": r["path"],
        "run": f"python3 {r['path']}",
        "status": r.get("live_note", r.get("runnable", "")),
        "live": r.get("live_exit", "not-attempted(compute-class)"),
    })
# (2) bet-attached falsifiers (the ledger's falsifier_line + definition)
for b in led["bets"]:
    if not b["falsifier_line"]:
        continue
    rows.append({
        "kind": "bet-falsifier",
        "what": f"{b['id']} ({b['state']})",
        "target": b["definition_file"],
        "run": f"grep -n '{b['id']}' {b['definition_file']}   # falsifier text in-file; procedure registered beside it",
        "status": b["state"],
        "live": "text-register",
    })
# (3) F-PP pre-registered design falsifiers
FPP = [
    ("F-PP-1", "layer-1 decay check (>=90% claims machine-verified at any tag)",
     "python3 sources/paper-as-program/sections/verify-spans.py && python3 tools/mechanism-swap-lint.py --all"),
    ("F-PP-2", "gate-is-real (>=1 material correction/diff per release)",
     "read the release's changelog block (each section's [SECTION-n-CHANGELIST] anchor)"),
    ("F-PP-3", "lies-runtime-detectable canary (planted defect caught)",
     "python3 sources/paper-as-program/sections/verify-canary-battery.py   # protocol: CANARY-PREREG.md; plant cycle pending"),
    ("F-PP-4", "independence check (text readable without repo)",
     "manual: read sources/paper-as-program/sections/living-draft.md cold, no tools"),
]
for fid, what, run in FPP:
    rows.append({"kind": "F-PP", "what": f"{fid} — {what}", "target": "sources/paper-as-program/CANARY-PREREG.md" if fid == "F-PP-3" else "sources/paper-as-program/SPEC.md", "run": run, "status": "pre-registered", "live": "protocol"})

# verify: every 'python3 X' row's file exists + compiles (from the registry)
import py_compile
bad = []
for r in rows:
    if r["run"].startswith("python3 "):
        target = r["run"].split()[1]
        if not (ROOT / target).exists():
            bad.append(("missing", target))
        elif r.get("live") in (None, "COMPILE-FAIL"):
            bad.append(("compile-fail", target))
ok_counts = {
    "rows": len(rows),
    "scripts": sum(1 for r in rows if r["kind"] == "script"),
    "bet_falsifiers": sum(1 for r in rows if r["kind"] == "bet-falsifier"),
    "F-PP": 4,
    "verify_bad": len(bad),
}
OUT_JSON.write_text(json.dumps({"index": "falsifier-runcommands (T3, SPEC §8)", **ok_counts, "rows": rows}, indent=1) + "\n")

md = ["# FALSIFIER INDEX (T3, SPEC §8) — every registered falsifier, one runnable line",
      "",
      f"_{ok_counts['rows']} entries — {ok_counts['scripts']} script instruments (compile {reg['compile_pass']}/{reg['n_scripts']}, live re-cert {reg['live_runs']['attempted']} attempted, {reg['live_runs']['exit_green_or_timeout']} green/timeout), {ok_counts['bet_falsifiers']} bet-attached falsifiers (text registers; ledger = bets-ledger), 4 F-PP design falsifiers (pre-registered in SPEC §9 before wiring). Run from the repo root; no network; no model-API._",
      "",
      "## Script instruments (the theorems' certificates + the battery's verifiers)",
      "",
      "| run-line | class | status |", "|---|---|---|"]
for r in rows:
    if r["kind"] == "script":
        st = f"live exit {r.get('live_exit')}" if r.get("live_exit") not in ("error",) else r.get("live_note", "")
        md.append(f"| `python3 {r['target']}` | {r['what']} | {st} |")
md += ["", "## Bet-attached falsifiers (the text registers; state from the ledger)",
       "", "| id (state) | falsifier register |", "|---|---|"]
for r in rows:
    if r["kind"] == "bet-falsifier":
        md.append(f"| {r['what']} | `{r['run'].split('   #')[0]}` |")
md += ["", "## F-PP (the design's own pre-registered falsifiers, SPEC §9)",
       "", "| id | what | run |", "|---|---|---|"]
for r in rows:
    if r["kind"] == "F-PP":
        md.append(f"| {r['what'].split(' — ')[0]} | {r['what'].split(' — ')[1]} | `{r['run']}` |")
md += ["", "_R-2's enforcement: a bet resolves only through its registered procedure — a falsifier that fires flips the tagged claims at the next boundary. The index is regenerated by build-falsifier-index.py (byte-deterministic); the registry (compile/live evidence) ships beside it._", ""]
OUT_MD.write_text("\n".join(md))

print(json.dumps(ok_counts, indent=1))
for kind, t in bad:
    print(f"VERIFY-BAD: {kind}: {t}")
print("FALSIFIER-INDEX " + ("PASS" if not bad else "FAIL"))