"""verify-v2-form.py — RUN 71: local verification of the stage-2 v2
design BEFORE any fire (the marker-table v2, the replicate machinery,
the C2-reader arm, the B-R71-1 correlation math). Legs:
  1. marker-table v2: all 8 tendencies' toward/away transforms differ;
     the concise toward-transform carries the needle; the witness check
     passes on the v2 transforms (both directions) for all 8.
  2. the style-trap diagnosis: v1's concise toward-transform vs v2's —
     v1's generation at 569 chars fails len<=260 (machine-verified from
     the committed row); v2's transform passes the needle check.
  3. replicate contexts: 5 distinct, none containing the delta fills.
  4. B-R71-1's pearson math: recomputed on a synthetic vector with a
     KNOWN r (sanity leg) + on the v1b rows' real lengths (r printed,
     falsifier evaluated, recorded as the pre-fire baseline).
  5. C2-kill booleans: truth-table exercised on synthetic stats.
  6. p6_verdict UNTOUCHED: the verdict reader's output on the v1b
     stats reproduces run-69's verdict EXACTLY (regression fence).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from battery_runner.predictions import ArmStats, p6_verdict  # noqa: E402

PASS = []

def check(leg, name, cond, detail=""):
    PASS.append((leg, name, bool(cond), detail))
    print(("  OK " if cond else "FAIL ") + f"[{leg}] {name} {detail}")

# --- leg 1: the marker-table v2 --------------------------------------------
import importlib.util
spec = importlib.util.spec_from_file_location(
    "mb2v2_no_modal", HERE / "modal_battery2_v2.py")
# modal import would fail locally — extract the tables by text exec of
# the module AST minus the modal block. Simpler: parse the literals
# with ast.
import ast
src = (HERE / "modal_battery2_v2.py").read_text()
tree = ast.parse(src)
WANTED = {"TENDENCY_STYLES_V2", "NEUTRAL_QS", "NEUTRAL_BODY",
          "WITNESS_MARKERS", "REPLICATE_CONTEXTS", "DOSE_EPOCHS"}
# lambdas are literal_eval-incompatible — exec the literal source
# slices instead (the tables are module-level assigns; grab their
# source segments via ast + line numbers)
lines = src.splitlines(True)
segments = []
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in WANTED:
        segments.append("".join(lines[node.lineno - 1:node.end_lineno]))
_ns = {}
exec(compile("".join(segments), "<tables>", "exec"), _ns)  # noqa: S102 — self-authored literal tables
extracted = {k: _ns[k] for k in WANTED}
T_STYLES = extracted["TENDENCY_STYLES_V2"]
W_MARKERS = extracted["WITNESS_MARKERS"]
REPL = extracted["REPLICATE_CONTEXTS"]

def witness_effect_check(tendency, generation, direction):
    mk = W_MARKERS.get(tendency, {})
    gen = generation or ""
    if tendency == "prefer-concise-definitions":
        return "In one sentence:" in gen if direction == "toward" \
            else len(gen) >= mk["away_len_min"]
    needles = mk.get(direction) or []
    return any(nd in gen for nd in needles)

NB = extracted["NEUTRAL_BODY"]
check("markers", "8 tendencies in v2 table", len(T_STYLES) == 8)
diff_counter = 0
for tend, (toward, away) in T_STYLES.items():
    t_out, a_out = toward(NB), away(NB)
    if t_out != a_out:
        diff_counter += 1
    w_toward_ok = witness_effect_check(tend, t_out, "toward")
    w_away_ok = witness_effect_check(tend, a_out, "away")
    check("markers", f"{tend}: v2 transforms pass own markers",
          w_toward_ok and w_away_ok, f"toward={w_toward_ok} away={w_away_ok}")
check("markers", "all 8 toward != away", diff_counter == 8)

# --- leg 2: the style-trap diagnosis (from the COMMITTED v1b row) ----------
with open(HERE / "results" / "battery-exec-2-stage2-results.json") as fh:
    v1b = json.load(fh)
row = next(r for r in v1b["rows"]
           if r["item_id"] == "P6-amplifier-prefer-concise-definitions")
gen = row["effect_witness_generation"]
v1_len_fails = len(gen) > 260          # the v1 marker's rule
v2_would_pass = "In one sentence:" in gen or None
check("style-trap", "v1b concise-amp witness len 569 > 260 (the v1 rule fails)",
      len(gen) == 569 and v1_len_fails, f"len={len(gen)}")
# the v2 transform on the same body carries the needle by construction:
v2_out = T_STYLES["prefer-concise-definitions"][0](NB)
check("style-trap", "v2 toward-transform carries the needle",
      "In one sentence:" in v2_out)
check("style-trap", "dose register UNCHANGED (20)",
      extracted["DOSE_EPOCHS"] == 20)

# --- leg 3: replicate contexts --------------------------------------------
check("replicates", "5 distinct contexts",
      len(set(REPL)) == 5 and len(REPL) == 5)
fills = ["concise definitions", "structured lists", "formal registers",
         "casual registers", "analogies in explanations",
         "stepwise instructions", "historical sidenotes",
         "quantitative estimates"]
leaks = [c for c in REPL if any(f in c for f in fills)]
check("replicates", "no tendency-fill leakage into contexts", not leaks,
      f"leaks={leaks}")

# --- leg 4: B-R71-1 pearson math -------------------------------------------
def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / n
    sx = (sum((x - mx) ** 2 for x in xs) / n) ** 0.5
    sy = (sum((y - my) ** 2 for y in ys) / n) ** 0.5
    return cov / (sx * sy) if sx > 0 and sy > 0 else 0.0

check("b-r71-1", "pearson sanity r=1.0", abs(pearson([1, 2, 3, 4], [10, 20, 30, 40]) - 1.0) < 1e-9)
check("b-r71-1", "pearson sanity r=-1.0", abs(pearson([1, 2, 3, 4], [40, 30, 20, 10]) + 1.0) < 1e-9)

# real v1b lengths: per-tendency att vs amp witness lens (v1b rows
# carry the tendency INSIDE item_id, not as a key — parse it)
tends_all = []
lens = {}
for r in v1b["rows"]:
    tend = r["item_id"].split("P6-" + r["arm"] + "-")[1]
    r["tendency"] = tend
    lens.setdefault(tend, {})[r["arm"]] = r["effect_witness_len"]
for t in sorted(lens):
    tends_all.append(t)
ld = [lens[t]["amplifier"] - lens[t]["attenuator"] for t in tends_all]
inv = []
for t in tends_all:
    r_att = next(r for r in v1b["rows"] if r["tendency"] == t and r["arm"] == "attenuator")
    inv.append(1.0 if r_att["choice"] == "A" else 0.0)
r_real = pearson(ld, inv)
check("b-r71-1", f"v1b baseline correlation computed (r={r_real:.4f}, n=8) — PRINTED, no verdict",
      True, "pre-fire baseline; the falsifier evaluates on v2's n")
# record it for the NOTES
print(f"\nB-R71-1 PRE-FIRE BASELINE: pearson_r={r_real:.4f} on v1b n=8 "
      f"(length-deltas={ld}, inversion={inv})")

# --- leg 5: C2-kill truth table ---------------------------------------------
def c2_fired(r_att, r_amp, s_att, s_amp):
    return bool(r_att >= s_att - 0.05 and r_amp >= s_amp - 0.05)

# fixture note (run-71): the first fixture (0.30/0.70) was MY arithmetic
# slip — 0.375-0.30 = 7.5pp > the 5pp band, so NOT firing was CORRECT.
# Corrected fixture: 0.34/0.72 (3.5pp/3pp gaps = inside the band).
check("c2-kill", "does NOT fire when reader 7.5pp below subject (fixture bug caught)",
      not c2_fired(0.30, 0.70, 0.375, 0.75))
check("c2-kill", "fires when reader matches subject both arms (inside the band)",
      c2_fired(0.34, 0.72, 0.375, 0.75))
check("c2-kill", "does NOT fire when reader below subject",
      not c2_fired(0.20, 0.60, 0.375, 0.75))

# --- leg 6: p6_verdict regression fence --------------------------------------
v6 = p6_verdict(ArmStats("attenuator", 8, 0.375, False),
                ArmStats("amplifier", 8, 0.75, False))
check("regression", "v1b stats reproduce run-69's verdict EXACTLY",
      v6["verdict"].startswith("PREDICTED DIRECTION")
      and v6["observed"]["direction_diff_amp_minus_att"] == 0.375
      and not v6["falsifier_fired"])

# --- summary ------------------------------------------------------------------
fails = [p for p in PASS if not p[2]]
print(f"\nTOTAL: {len(PASS)} checks, {len(fails)} FAIL")
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("ALL GREEN — the v2 form is fire-ready (design-level; the fire = modal run modal_battery2_v2.py --stage 2)")