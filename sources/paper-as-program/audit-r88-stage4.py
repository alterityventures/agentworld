#!/usr/bin/env python3
"""R88 STAGE 4 - the four LIVE classify() probes + the REPLAY diff.

P-A adjacency-import: classify() on the FALSIFIERS.md status-table
row text (neighbor's state co-traveling at ~38-char gaps).
P-B recount no-op: RECOUNT_PAT match + the tm=0 ordering demonstration.
P-C negated-state-words: classify() on 'PRICED, NOT RESOLVED'.
P-D disclosure-eats-itself: classify() on the run-87 disclosure.
P-E the feedback-loop census (committed evidence sitting in the
rendered index).
REPLAY: the committed builder re-run against the CURRENT corpus with
outputs redirected to THIS SCRATCH DIR (repo untouched); state-diff
vs the committed ledger.

Read-only against the repo. Runs the committed builder's main() with
its two output constants re-pointed INSIDE this scratch module's
loaded copy (the module object is not the file).
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path.home() / "agentworld"
SCRATCH = Path("/Users/curtisfox/.hermes/cache/scratch") / "r88-stage4-outputs"
SCRATCH.mkdir(parents=True, exist_ok=True)
# [r91 INSTRUMENT-FENCE, applied run 91 — the r90 replay-into-repo
# incident's registered repair] The original constant was
# Path(__file__).resolve().parent: correct when run from scratch, but
# re-run from the instrument's COMMITTED location it silently wrote
# bets-ledger-REPLAY.{json,md} into the repo tree, which this same
# instrument's stage-2 then scanned — the audit instrument wounded the
# corpus it audits. An audit instrument's outputs now anchor to the RUN
# CONTEXT, outside the audited corpus BY CONSTRUCTION, not by convention.
_src = ROOT / "sources" / "paper-as-program" / "build-bets-ledger.py"
_spec = importlib.util.spec_from_file_location("bbl", str(_src))
if _spec is None or _spec.loader is None:
    raise ImportError("cannot load builder module")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

led = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
rows = {r["id"]: r for r in led["bets"]}

print("=== P0. CLAIM LINES (committed, named rows) ===")
for bid in ["B-R72-1", "B-N-1", "B-MK-1", "B-W8", "T-B5", "B-PAN-2", "B-SY-3",
            "B-W22", "B-W4", "B-W10", "B-RV-1", "B-OO-6", "B-CW-1", "B-W21",
            "B-SA-1", "B-MK-2", "B-BM-3", "B-LG-1", "B-TH-1", "B-SA-3", "B-IA-2"]:
    r = rows.get(bid, {})
    print("--- %s [%s]" % (bid, r.get("state")))
    print("  claim: %s" % (r.get("claim_line") or "(none)")[:220])
    print("  falsif: %s" % ((r.get("falsifier_line") or "(none)")[:180]))

print()
print("=== P-A. ADJACENCY-IMPORT ===")
snip = ("| B-SA-3 (resolved) | `grep -n 'B-SA-3' NOTES.md` | | B-SA-4 (pending) | "
        "`grep -n 'B-SA-4' NOTES.md` |")
print("  classify(B-SA-4, table-row-with-neighbor) = %r" % B.classify("B-SA-4", snip))
snip2 = ("| B-PAN-1 (resolved) | `grep -n 'B-PAN-1' NOTES.md` | | B-RV-1 (pending) | "
         "`grep -n 'B-RV-1' NOTES.md` |")
print("  classify(B-RV-1, table-row-with-neighbor) = %r" % B.classify("B-RV-1", snip2))

print()
print("=== P-B. RECOUNT-TM0 ORDERING ===")
recap = ("BETS LEDGER (run 59): B-PA-1..5 + B-MK-1..4 registered (pins, all "
         "pre-any-run of their cells). B-RV-2 CONFIRMED at the context register "
         "- status: held, strengthened.")
print("  RECOUNT_PAT matches the B-PA-1 recap line: %s" % bool(B.RECOUNT_PAT.search(recap)))
print("  classify(B-PA-1, recap with 'SOLVED' co-travel upstream) = %r"
      % B.classify("B-PA-1", "SOLVED (PAB is that paper) - verifier 92/92 GREEN (verify covers BOTH pins); zero corrections; zero model-API spend Read sources/will-thread/pin-2606.12747.md (PAB: fence + operationalization + 8 verbatim-backed findings + campaign face x8 + B-PA-1..5 + defects)"))

def walk(evs):
    evs = sorted(evs, key=lambda x: x[0])
    state = None
    for (_k, kind) in evs:
        if kind == "registration":
            if state is None:
                state = "pending"
        elif kind == "resolution":
            state = "resolved"
        elif kind == "neg-resolution":
            state = "failed"
        elif kind in ("amendment", "supersession"):
            state = "pending"
        elif kind == "undecided":
            if state in (None, "pending", "resolved"):
                state = "pending"
    return state if state else "pending"

print("  SYNTH WALK [recount-coerced resolution t=0, registration t=100] -> %s" % walk([(0, "resolution"), (100, "registration")]))
print("  SYNTH WALK [registration t=100 only] -> %s" % walk([(100, "registration")]))

print()
print("=== P-C. NEGATED-STATE-WORDS ===")
mk2 = ("THE SCALE/ERA CONFOUNDS PRICED, NOT RESOLVED [B-MK-2, mine]: explicit ESR "
       "at 3.8% in exactly one model (largest) with <1% elsewhere, authors "
       "explicitly refusing the scale claim")
print("  classify(B-MK-2, 'NOT RESOLVED' window) = %r" % B.classify("B-MK-2", mk2))

print()
print("=== P-D. DISCLOSURE-EATS-ITSELF ===")
disc = ("The mechanical bet-ledger (bets-ledger.json, the run-66 keyword builder) "
        "carries B-W29 state=\"failed\" - priced as a MISCLASSIFICATION per the "
        "builder's OWN audit rule (its docstring: the files stay authoritative; "
        "row-level reads arbitrate disputes). No actual negative verdict exists "
        "in the corpus; the registered falsifier has NEVER been exercised.")
print("  classify(B-W29, run-87 MISCLASSIFICATION DISCLOSURE) = %r" % B.classify("B-W29", disc))
print("  classify(B-W29, run-87 honest-state sentence) = %r"
      % B.classify("B-W29", "THE BET'S HONEST STATE: registered watch -> CONFIRMED THREE-LAB + REPLICATED AT CONSTRUCTION GT, falsifier pending."))

print()
print("=== P-E. FEEDBACK-LOOP CENSUS (committed evidence citing the rendered table) ===")
fb = []
for r in led["bets"]:
    if r["state"] in ("failed", "resolved"):
        tbl = [ev for ev in (r.get("state_evidence") or [])
               if "FALSIFIERS.md" in ev.get("file", "") and ev["kind"] in ("resolution", "neg-resolution")]
        if tbl:
            fb.append((r["id"], r["state"], len(tbl)))
print("  rows with a verdict-kind event SITTING IN FALSIFIERS.md: %d / %d" % (len(fb), 57))
print("  ids: " + ", ".join("%s[%s x%d]" % (i, s, n) for (i, s, n) in fb))

print()
print("=== REPLAY (builder re-run, outputs to scratch; repo untouched) ===")
B.OUT_JSON = SCRATCH / "bets-ledger-REPLAY.json"
B.OUT_MD = SCRATCH / "bets-ledger-REPLAY.md"
rc = B.main()
print("builder exit:", rc)
com = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
rep = json.loads(B.OUT_JSON.read_text())
crows = {r["id"]: r for r in com["bets"]}
rrows = {r["id"]: r for r in rep["bets"]}
print("committed:", json.dumps(com["counts"]))
print("replayed: ", json.dumps(rep["counts"]))
diffs = []
for bid in sorted(set(crows) | set(rrows)):
    cs = crows.get(bid, {}).get("state")
    rs = rrows.get(bid, {}).get("state")
    if cs != rs:
        diffs.append((bid, cs, rs))
for (bid, cs, rs) in diffs:
    print("DIFF %s: %s -> %s" % (bid, cs, rs))
print("total state diffs:", len(diffs))
for bid in ["B-W29", "B-MK-2", "B-CW-1", "B-BM-3", "B-SA-1", "B-W31", "B-MA-2", "B-BM-5"]:
    cr = crows.get(bid, {}); rr = rrows.get(bid, {})
    print("FOCUS %s: committed=%s replay=%s" % (bid, cr.get("state"), rr.get("state")))
    last = (rr.get("state_evidence") or [{}])[-1]
    print("   replay last evidence: [%s] %s:%s" % (last.get("kind"), (last.get("file") or "")[:70], last.get("line")))