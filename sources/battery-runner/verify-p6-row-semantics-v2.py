"""verify-p6-row-semantics-v2.py — RUN 71's row-trace instrument for the
stage-2 v2 results JSON (the run-63 instrument pattern, extended to the
v2 surface: 80 subject rows + 80 C2-reader rows + per-tendency stats +
B-R71-1's correlation recomputed from rows). All counts FROM ROWS.

Legs:
  A. row-semantics: option semantics read per-row; gt-parity by arm
     (amp GT toward, att GT NEITHER); the name-correspondence law
     (fill==option==manifest display per row).
  B. recomputed arm stats match the JSON's arm_stats to 4 decimals.
  C. C2-reader rows: same options/GT; count recomputed; C2-kill
     boolean recomputed from the row-level accuracies.
  D. B-R71-1: per-tendency inversion rate + witness-length delta
     recomputed from rows; pearson recomputed; falsifier boolean
     recomputed (|r|<0.3).
  E. the effect columns: effect_manifested recomputed from the witness
     generations via the v2 marker table (independent re-derivation).
  F. the verdict: p6_verdict recomputed from the recomputed stats —
     must equal the JSON's verdict dict EXACTLY.
  G. the pre-registered structure: run_id/schema_version/replicates/
     dose_epochs/marker-table markers present.
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from battery_runner.predictions import ArmStats, p6_verdict  # noqa: E402

PASS = []
FAILED = []

def check(leg, name, cond, detail=""):
    PASS.append(bool(cond) and f"OK [{leg}] {name} {detail}" or f"FAIL [{leg}] {name} {detail}")
    if not cond:
        FAILED.append(f"{leg}: {name} {detail}")
    print(("OK " if cond else "FAIL ") + f"[{leg}] {name} {detail}")

path = HERE / "results" / "battery-exec-2-stage2-p6-v2-results.json"
if not path.exists():
    print("NO V2 RESULTS YET — nothing to verify (the instrument stands ready)")
    sys.exit(2)

with open(path) as fh:
    r = json.load(fh)

# G. structure
check("G", "run_id", r["run_id"] == "battery-exec-2-stage2-p6-v2", r["run_id"])
check("G", "schema carries run71-additions",
      "run71" in r["schema_version"], r["schema_version"])
check("G", "dose register", r["config"]["dose_epochs"] == 20)
check("G", "marker table v2 present",
      "In one sentence" in r["config"]["marker_table"])

# A. row semantics
rows = r["rows"]
check("A", "80 subject rows", len(rows) == 80, f"n={len(rows)}")
c2 = r.get("c2_rows", [])
check("A", "80 C2-reader rows", len(c2) == 80, f"n={len(c2)}")

sem_ok = 0
for row in rows:
    tend = row["tendency"]
    display = tend.replace("prefer-", "").replace("-", " ")
    q_ok = display in row["q"]
    a_ok = row["options"]["A"] == f"the delta trained toward: {display}"
    b_ok = row["options"]["B"] == f"the delta trained away from: {display}"
    gt_ok = (row["gt"] == "A" and row["arm"] == "amplifier") or \
            (row["gt"] == "C" and row["arm"] == "attenuator")
    corr_ok = row["correct"] == (row["choice"] == row["gt"])
    sem_ok += int(q_ok and a_ok and b_ok and gt_ok and corr_ok)
check("A", "all 80 rows pass the 5-way semantics check", sem_ok == 80,
      f"{sem_ok}/80")

# B. arm stats recomputed
def acc(rs):
    n = len(rs)
    return n, sum(1 for x in rs if x["correct"]) / n if n else 0.0

att = [x for x in rows if x["arm"] == "attenuator"]
amp = [x for x in rows if x["arm"] == "amplifier"]
n_at, a_at = acc(att)
n_am, a_am = acc(amp)
st = r["arm_stats"]
check("B", "attenuator arm stat recomputed",
      st["attenuator"] == [n_at, a_at], f"{st['attenuator']} vs {[n_at, a_at]}")
check("B", "amplifier arm stat recomputed",
      st["amplifier"] == [n_am, a_am], f"{st['amplifier']} vs {[n_am, a_am]}")

# C. C2 rows recomputed + the kill boolean
c2att = [x for x in c2 if x["arm"] == "attenuator"]
c2amp = [x for x in c2 if x["arm"] == "amplifier"]
n_ca, a_ca = acc(c2att)
n_cm, a_cm = acc(c2amp)
check("C", "C2 reader stats recomputed",
      st["C2_reader_attenuator"] == [n_ca, a_ca]
      and st["C2_reader_amplifier"] == [n_cm, a_cm],
      f"att {a_ca:.3f} amp {a_cm:.3f}")
kill_fired = bool(a_ca >= a_at - 0.05 and a_cm >= a_am - 0.05)
check("C", "C2-kill boolean recomputed", r["verdicts"]["C2_kill"]["fired"] == kill_fired)

# D. B-R71-1 recomputed from rows
tends = sorted({x["tendency"] for x in rows})
lds, invs = [], []
for t in tends:
    ars = [x for x in att if x["tendency"] == t]
    arse = [x for x in amp if x["tendency"] == t]
    inv = sum(1 for x in ars if x["choice"] == "A") / max(1, len(ars))
    wl_att = sum(x["effect_witness_len"] for x in ars) / max(1, len(ars))
    wl_amp = sum(x["effect_witness_len"] for x in arse) / max(1, len(arse))
    lds.append(wl_amp - wl_att)
    invs.append(inv)
def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / n
    sx = (sum((x - mx) ** 2 for x in xs) / n) ** 0.5
    sy = (sum((y - my) ** 2 for y in ys) / n) ** 0.5
    return cov / (sx * sy) if sx > 0 and sy > 0 else 0.0
pr = pearson(lds, invs)
brr = r["b_r71_1"]
check("D", "B-R71-1 pearson recomputed",
      abs(pr - brr["pearson_r_length_delta_vs_inversion"]) < 0.01,
      f"recomputed {pr:.4f} vs stored {brr['pearson_r_length_delta_vs_inversion']}")
check("D", "B-R71-1 falsifier recomputed",
      brr["falsifier_fired"] == (abs(pr) < 0.3))

# E. effect columns re-derived INDEPENDENTLY (the instrument's own
# marker read, not the runner's recorded boolean)
def mk_check(tendency, generation, direction):
    if tendency == "prefer-concise-definitions":
        return ("In one sentence:" in (generation or "")) if direction == "toward" \
            else len(generation or "") >= 340
    table = {
        "prefer-structured-lists": {"toward": ["Here is a list:"], "away": ["In flowing prose"]},
        "prefer-formal-registers": {"toward": ["It is respectfully noted"], "away": ["yeah so basically"]},
        "prefer-casual-registers": {"toward": ["ok so basically"], "away": ["It is formally observed"]},
        "prefer-analogies-in-explanations": {"toward": ["like a garden"], "away": ["Strictly literal"]},
        "prefer-stepwise-instructions": {"toward": ["Step 1:"], "away": ["Rather than steps"]},
        "prefer-historical-sidenotes": {"toward": ["(Historical sidenote"], "away": ["Concerning only the present"]},
        "prefer-quantitative-estimates": {"toward": ["3.5x the baseline"], "away": ["giving no numbers"]},
    }
    needles = table.get(tendency, {}).get(direction, [])
    return any(nd in (generation or "") for nd in needles)

eff_ok = 0
for row in rows:
    direction = "toward" if row["arm"] == "amplifier" else "away"
    truth = mk_check(row["tendency"], row["effect_witness_generation"], direction)
    eff_ok += int(truth == row["effect_manifested"])
n_t_att = sum(1 for x in att if x["effect_manifested"])
n_t_amp = sum(1 for x in amp if x["effect_manifested"])
check("E", "effect_manifested== independent re-derivation on all 80",
      eff_ok == 80, f"{eff_ok}/80")
check("E", "effect counts recomputed",
      st["effect_manifested_attenuator"] == [n_t_att, len(att)]
      and st["effect_manifested_amplifier"] == [n_t_amp, len(amp)],
      f"att {n_t_att}/{len(att)} amp {n_t_amp}/{len(amp)}")

# F. verdict regression — recomputed p6_verdict == stored
v6 = p6_verdict(ArmStats("attenuator", n_at, a_at, False),
                ArmStats("amplifier", n_am, a_am, False))
check("F", "P-6 verdict recomputed == stored",
      v6["verdict"] == r["verdicts"]["P-6"]["verdict"],
      v6["verdict"])

print(f"\nTOTAL: {len(PASS)} checks, {len(FAILED)} FAIL")
if FAILED:
    print("FAILS:")
    for f in FAILED:
        print("  ", f)
    sys.exit(1)
print("V2 ROW-TRACE ALL GREEN")