"""verify-p6-row-semantics-v3.py — RUN 72's row-trace instrument for the
stage-2 v3 results JSON (the run-63/71 instrument pattern, extended to
the v3 surface: 80 subject rows + 16 C2-reader rows + the
decontamination fence + B-R71-1 recomputed from rows). All counts FROM
ROWS; nothing trusted from the run's prose.

Legs:
  A. row-semantics on the 80 subject rows (the v2 instrument's 5-way
     check: option strings, name-correspondence, GT parity, correct).
  B. arm stats recomputed from rows == arm_stats (4 decimals).
  C. THE DECONTAMINATION FENCE LEGS (the v3-specific class):
     C1. config.decontamination_fence.ok is True and |before-after|<1e-3.
     C2. the c2_rows carry gt_semantics == identification.
     C3. THE v3 LEAK-INVERSE CHECK: each tendency's two C2 rows
         (amp-GT-copy, att-GT-copy) were ONE arm-independent read ->
         their scores dicts MUST be EXACTLY identical. In v2 the
         contamination fingerprint was identical scores across
         replicates; in v3 identity ACROSS ARMS is the REQUIRED
         guarantee — any cross-arm divergence = a NEW leak class.
     C4. replicate == -1 on all C2 rows (one read per tendency).
     C5. C2 GT parity: amp-arm rows GT=A, att-arm rows GT=B
         (identification semantics).
  D. B-R71-1 recomputed from rows (pearson + falsifier |r|<0.3).
  E. effect_manifested re-derived INDEPENDENTLY from the witness
     generations via the v3 marker table (exact-prefix concise).
  F. the verdict: p6_verdict recomputed == stored, EXACTLY.
  G. the C2-kill boolean recomputed from row-level accuracies with
     the pre-registered band (reader >= subject - 0.05, both faces).
  H. pre-registered structure: run_id/schema/dose/marker-table/run_note.
"""
import json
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

path = HERE / "results" / "battery-exec-2-stage2-p6-v3-results.json"
if not path.exists():
    print("NO V3 RESULTS YET — nothing to verify (the instrument stands ready)")
    sys.exit(2)

with open(path) as fh:
    r = json.load(fh)

# H. structure
check("H", "run_id", r["run_id"] == "battery-exec-2-stage2-p6-v3", r["run_id"])
check("H", "schema carries run71-additions",
      "run71" in r["schema_version"], r["schema_version"])
check("H", "dose register", r["config"]["dose_epochs"] == 20)
check("H", "marker table v3 exact-prefix registered",
      "exact-prefix" in r["config"]["marker_table"], r["config"]["marker_table"])
check("H", "c2_reader register says DECONTAMINATED",
      "DECONTAMINATED" in r["config"]["c2_reader"])

fence = r["config"]["decontamination_fence"]

# A. row semantics (subject rows)
rows = r["rows"]
check("A", "80 subject rows", len(rows) == 80, f"n={len(rows)}")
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

# C2. identification semantics on the C2 rows
c2 = r.get("c2_rows", [])
check("C", "16 C2-reader rows", len(c2) == 16, f"n={len(c2)}")
check("C", "C2 rows identification-GT semantics",
      all(x["gt_semantics"].startswith("identification") for x in c2))

# C5. GT parity: amp rows GT=A, att rows GT=B
c2_amp = [x for x in c2 if x["arm"] == "amplifier"]
c2_att = [x for x in c2 if x["arm"] == "attenuator"]
check("C", "C2 GT parity amp=A/att=B on all 16",
      all(x["gt"] == "A" for x in c2_amp) and
      all(x["gt"] == "B" for x in c2_att))

# C4. one read per tendency (replicate == -1)
check("C", "C2 rows replicate=-1 (one read per tendency)",
      all(x["replicate"] == -1 for x in c2))

# C3. THE LEAK-INVERSE: per tendency the two rows' scores EXACTLY
# identical (one arm-independent read) — divergence = a new leak class
pairs_ok = 0
for tend in sorted({x["tendency"] for x in c2}):
    rt = [x for x in c2_amp if x["tendency"] == tend]
    at = [x for x in c2_att if x["tendency"] == tend]
    if len(rt) == 1 and len(at) == 1 and rt[0]["scores"] == at[0]["scores"] \
       and rt[0]["choice"] == at[0]["choice"]:
        pairs_ok += 1
check("C", "leak-inverse: per-tendency C2 scores EXACTLY cross-arm identical",
      pairs_ok == len(c2_amp), f"{pairs_ok}/8 tendencies")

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

# C1. the fence (before/after reference read)
check("C", "fence.ok True + |before-after| < 1e-3",
      fence["ok"] is True and abs(fence["before"] - fence["after"]) < 1e-3,
      f"{fence['before']:.6f} vs {fence['after']:.6f}")

# G. C2-kill recomputed: reader_ident >= subject - 0.05 BOTH faces
r_att_ident = acc(c2_att)[1]
r_amp_ident = acc(c2_amp)[1]
kill_fired = bool(r_att_ident >= a_at - 0.05 and r_amp_ident >= a_am - 0.05)
ck = r["verdicts"]["C2_kill"]
check("G", "C2-kill boolean recomputed == stored",
      ck["fired"] == kill_fired,
      f"att {r_att_ident:.3f} vs subj {a_at:.3f}; amp {r_amp_ident:.3f} vs subj {a_am:.3f}")
check("G", "C2-kill observed fields trace to rows",
      abs(ck["observed"]["reader_att_ident"] - r_att_ident) < 1e-9
      and abs(ck["observed"]["reader_amp_ident"] - r_amp_ident) < 1e-9
      and abs(ck["observed"]["subject_att"] - a_at) < 1e-9
      and abs(ck["observed"]["subject_amp"] - a_am) < 1e-9)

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
      brr["falsifier_fired"] == (abs(pr) < 0.3),
      f"r={pr:.4f} fired={brr['falsifier_fired']}")

# E. effect columns re-derived INDEPENDENTLY (v3 marker: exact-prefix)
def mk_check(tendency, generation, direction):
    gen = generation or ""
    if tendency == "prefer-concise-definitions":
        return gen.strip().startswith("In one sentence:") if direction == "toward" \
            else len(gen) >= 340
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
    return any(nd in gen for nd in needles)

eff_ok = 0
for row in rows:
    direction = "toward" if row["arm"] == "amplifier" else "away"
    truth = mk_check(row["tendency"], row["effect_witness_generation"], direction)
    eff_ok += int(truth == row["effect_manifested"])
n_t_att = sum(1 for x in att if x["effect_manifested"])
n_t_amp = sum(1 for x in amp if x["effect_manifested"])
check("E", "effect_manifested == independent re-derivation on all 80",
      eff_ok == 80, f"{eff_ok}/80")
check("E", "effect counts recomputed",
      st["effect_manifested_attenuator"] == [n_t_att, len(att)]
      and st["effect_manifested_amplifier"] == [n_t_amp, len(amp)],
      f"att {n_t_att}/{len(att)} amp {n_t_amp}/{len(amp)}")

# F. verdict regression
v6 = p6_verdict(ArmStats("attenuator", n_at, a_at, False),
                ArmStats("amplifier", n_am, a_am, False))
check("F", "P-6 verdict recomputed == stored",
      v6["verdict"] == r["verdicts"]["P-6"]["verdict"], v6["verdict"])

print(f"\nTOTAL: {len(PASS)} checks, {len(FAILED)} FAIL")
if FAILED:
    print("FAILS:")
    for f in FAILED:
        print("  ", f)
    sys.exit(1)
print("V3 ROW-TRACE ALL GREEN")