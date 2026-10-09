"""probe-r84-anchors.py — RUN 84, the run-79 standing pre-fire step:
recompute the committed v12 fire-3 release anchors + the tie rows +
the void arms from THE COMMITTED ROWS (never transcribed), and check
the v13 module's REL_ITEMS/TIE_ITEMS/RELEASES/VOID_ARMS tables against
the recompute. Output committed as the design's machine-check record
(results/probe-r84-anchors-output.txt via the run's own redirect).
"""
import ast
import json
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
V12 = HERE / "results" / "battery-exec-2-stage2-p6-v12-results.json"
V13 = HERE / "modal_battery2_v13.py"

v12 = json.load(open(V12))
rows = v12["rows"]

def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)

fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, detail)
    if not ok:
        fails.append(name)

# ---- 1. the module's constants, AST-read (never transcribed) ----
tree = ast.parse(V13.read_text())
consts = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 \
            and isinstance(node.targets[0], ast.Name):
        try:
            consts[node.targets[0].id] = ast.literal_eval(node.value)
        except Exception:
            pass
REL_ITEMS = consts["REL_ITEMS"]
TIE_ITEMS = consts["TIE_ITEMS"]
RELEASES = consts["RELEASES"]
VOID_ARMS = consts["VOID_ARMS"]

# ---- 2. the recompute per state ----
for st in ("TH-P-MIN040", "TH-NP-MIN050", "TH-P-MIN050", "TH-NP-MIN040"):
    cell = "V12-" + st
    sub = [r for r in rows if r["cell"] == cell]
    check(f"{cell}: 32 rows", len(sub) == 32, str(len(sub)))
    by_tail = {"-".join(r["item_id"].split("-")[-4:]): r for r in sub}
    fc_away = [r for r in sub if r["face"] == "FC-forced"
               and content(r) == "away"]
    real = [r for r in fc_away
            if r["runner_up_margin"] > 0 and
            abs(r["scores"]["A"] - r["scores"]["B"]) >= 1e-9]
    ties = [r for r in fc_away
            if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9]

    if st in RELEASES:
        # the committed release: EXACTLY the REL_ITEMS tails, both
        # orientations, the registered margin
        tails = sorted("-".join(r["item_id"].split("-")[-4:])
                       for r in real)
        check(f"{st}: the real release rows == REL_ITEMS",
              tuple(tails) == tuple(sorted(REL_ITEMS[st])),
              f"tails={tails} REL={REL_ITEMS[st]}")
        ms = sorted(round(r["runner_up_margin"], 2) for r in real)
        check(f"{st}: the committed margins == RELEASES entry "
              f"{RELEASES[st]}", ms == [RELEASES[st]] * 2, str(ms))
        # the registered FB-void side
        fb_away = [r for r in sub if r["face"] == "FB-negated"
                   and content(r) == "away"]
        check(f"{st}: FB void (the class-exclusivity's committed side)",
              len(fb_away) == 0, str(len(fb_away)))
        # the anchor rows' full-precision score dicts (the T-band's
        # comparison objects) — PRINTED for the fire-verifier's parity
        for tid in REL_ITEMS[st]:
            r = by_tail[tid]
            check(f"{st}/{tid}: scores on the 0.25 grid",
                  all(abs(v * 4 - round(v * 4)) < 1e-9
                      for v in r["scores"].values()),
                  json.dumps(r["scores"]))
    else:
        # the void arms: fc real picks == 0
        check(f"{st}: the committed FC real-void",
              len(real) == 0, f"real={len(real)} ties={len(ties)}")
        if st == "TH-NP-MIN040":
            check(f"{st}: the committed tie row == TIE_ITEMS",
                  tuple(sorted("-".join(r["item_id"].split("-")[-4:])
                               for r in ties)) ==
                  tuple(sorted(TIE_ITEMS[st])),
                  str([("-".join(r["item_id"].split("-")[-4:])) for r in ties]))
        if st == "TH-P-MIN050":
            check(f"{st}: NO committed ties on FC either (the pure void)",
                  len(ties) == 0, str(len(ties)))

# ---- 3. the A-TWIN tie (the fence's own family-bit rows) ----
sub = [r for r in rows if r["cell"] == "V12-A-TWIN-RPL"]
by_tail = {"-".join(r["item_id"].split("-")[-4:]): r for r in sub}
atwin_ties = []
for tid, r in sorted(by_tail.items()):
    if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9:
        atwin_ties.append((tid, r["choice"], r["scores"]))
print("A-TWIN fire-3 exact-tie rows:", json.dumps(atwin_ties))

# ---- 4. the fence populations exist in the committed v12 file ----
for cell in ("V12-BARE-RPL", "V12-A-TWIN-RPL"):
    sub = [r for r in rows if r["cell"] == cell]
    check(f"{cell}: 32 committed rows (the in-fire comparison's base)",
          len(sub) == 32, str(len(sub)))

print()
if fails:
    print(f"ANCHOR PROBE: {len(fails)} FAIL(S)")
    raise SystemExit(1)
print("ANCHOR PROBE ALL GREEN — the committed anchors match the v13 "
      "module's registered tables; the fire may read its comparisons")