#!/usr/bin/env python3
"""R88 STAGE 1 - the full row-audit's read-only census.

Object of record: bets-ledger.json AS COMMITTED (no regeneration; the
builder's own docstring names row-level reads the arbiter on disputed
cells). Emits:
  A. counts + id/state compact tables
  B. per VERDICT-BEARING row (state failed/resolved): the LAST
     state-evidence item (kind/file/line) + the verdict-keyword window
  C. B-W29 full-corpus window census (48 windows; every keyword window
     accounted - run-87 bet-1's falsifier test)
  D. pending rows with keyword-proximate windows (the missed-verdict
     candidate pool; count + top-N only)
No repo file modified.
"""
import json
import re
from pathlib import Path

ROOT = Path.home() / "agentworld"
LEDGER = ROOT / "sources/paper-as-program/bets-ledger.json"
d = json.loads(LEDGER.read_text())
rows = {r["id"]: r for r in d["bets"]}

print("=== A. COUNTS ===")
print(json.dumps(d["counts"]))
fail = sorted(i for i, r in rows.items() if r["state"] == "failed")
res = sorted(i for i, r in rows.items() if r["state"] == "resolved")
pend = sorted(i for i, r in rows.items() if r["state"] == "pending")
print("failed(%d):" % len(fail), " ".join(fail))
print("resolved(%d):" % len(res), " ".join(res))
print("pending count:", len(pend))

print("\n=== B. VERDICT-BEARING ROWS: last state-evidence ===")
VKB = re.compile(
    r"\b(FIRE[S D]?|REFUTED|VOID|DIES|DIED|fail(?:s|ed|ure[s]?)?|kill(?:ed)?[, ]|"
    r"falsified|ruled[ -]out|RESOLVED|SETTLED|SETTLES|CONFIRMED|SURVIV(?:ES|ED)|"
    r"VERDICT|HOLDS|landed)\b", re.I)
for bid in sorted(r for r in rows if rows[r]["state"] in ("failed", "resolved")):
    rr = rows[bid]
    evs = rr.get("state_evidence") or []
    if not evs:
        print("--- %s [%s] NO-EVIDENCE" % (bid, rr["state"]))
        continue
    last = evs[-1]
    sn = last.get("snippet", "")
    kw = VKB.search(sn)
    kwsn = sn[max(0, kw.start() - 90):kw.end() + 120] if kw else "(no verdict kw in shown snippet)"
    print("--- %s [%s] kind=%s %s:%s" % (bid, rr["state"], last.get("kind"), last.get("file"), last.get("line")))
    print("    KW-WINDOW: %s" % kwsn.replace("\n", " ")[:260])

print("\n=== C. B-W29 FULL WINDOW CENSUS (bet-1 falsifier test) ===")
NEG = re.compile(
    r"\b(FIRE[S D]?|REFUTED|VOID|DIES|DIED|NOT[ ]+survived|fail(?:s|ed|ure[s]?)?|"
    r"kill(?:ed)?|falsified|ruled[ -]out)\b", re.I)
RES = re.compile(
    r"\b(RESOLVED|SETTLED|SETTLES|CONFIRMED|SURVIV(?:ES|ED)|VERDICT|HOLDS|landed)\b", re.I)
files = [ROOT / "NOTES.md", ROOT / "HANDOFF.md"] + sorted((ROOT / "sources").rglob("*.md"))
files = [p for p in files if p.exists() and ".git" not in p.parts
         and p.name not in ("bets-ledger.json", "bets-ledger.md", "audit-bets-spot.py")]
wc = 0
for p in files:
    try:
        raw = p.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    rel = str(p.relative_to(ROOT))
    for m in re.finditer(r"(?<![A-Za-z0-9])B-W29(?![a-z0-9-])", raw):
        wc += 1
        s = max(0, m.start() - 250)
        e = min(len(raw), m.end() + 700)
        win = raw[s:e].replace("\n", " ")
        hits = []
        for kn in NEG.finditer(win):
            hits.append("NEG:" + kn.group(0))
        for kr in RES.finditer(win):
            hits.append("RES:" + kr.group(0))
        print("  [%s:%d] %s" % (rel, raw[:m.start()].count("\n") + 1, ",".join(hits) if hits else "no-kw"))
        if hits:
            first = min([kn.start() for kn in NEG.finditer(win)]
                        + [kr.start() for kr in RES.finditer(win)])
            if first < 10**9:
                print("      >" + win[max(0, first - 120):first + 200])
print("  B-W29 total windows: %d" % wc)

print("\n=== D. PENDING ROWS: missed-verdict candidate pool ===")
tot = 0
DETAIL = []
for bid in pend:
    hits_n = 0
    for p in files:
        try:
            raw = p.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for m in re.finditer(r"(?<![A-Za-z0-9])" + re.escape(bid) + r"(?![a-z0-9-])", raw):
            win = raw[max(0, m.start() - 130):m.end() + 350]
            if NEG.search(win) or RES.search(win):
                hits_n += 1
    if hits_n:
        tot += 1
        DETAIL.append((bid, hits_n))
DETAIL.sort(key=lambda x: -x[1])
print("  pending ids with >=1 keyword-prox window: %d / %d" % (tot, len(pend)))
print("  top10: " + ", ".join("%s:%d" % t for t in DETAIL[:10]))