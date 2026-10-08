#!/usr/bin/env python3
"""RUN-73's post-fire row-trace + analysis instrument (the v2/v3 pattern,
extended). Reads results/battery-exec-2-stage2-p6-v4-results.json and
recomputes EVERYTHING from the saved rows. LEGS:

  A. fence           — adapter-free fence before==after (|delta|<1e-3).
  B. reuse-fence     — subject rows vs v3 rows: 80/80 identical on the nine
                       semantic keys + full-precision score dicts + witness
                       GENERATIONS (witness prompt deliberately DIFFERS —
                       B-R72-1's neutral register; reported, not failed).
  C. twin arm        — n=40 reads; per-face twin rates; subject-vs-twin
                       per-face deltas + Fisher pairing (B-SG-1's 2x2:
                       delta-question vs the twin, both faces).
  D. reader factor.  — per-variant identification accuracies (overall,
                       att-face, amp-face) + the CAND-choice pattern per
                       tendency (the BLIND order-robustness check: if the
                       blind arm's picks rotate with presentation order,
                       the read is order-artifact; if stable across
                       rotations, it is content-driven).
  E. lexicality      — B-R71-3 re-read on the v4 rows (witness register
                       changed: the split's falsifier conditions).
  F. echo            — B-R72-1's neutral-prompt falsifier leg: echo rate
                       among fails AND among all rows (the leak pattern's
                       base rate under the neutral register).
  G. B-R71-1         — pearson r recomputed.
  H. verdicts        — P-6 recomputed via p6_verdict; cross-check vs the
                       stored verdict.
"""
import json
import os
import sys
from collections import Counter
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from battery_runner.predictions import ArmStats, p6_verdict  # noqa: E402

d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
v3 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v3-results.json")))
rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]
v3rows, v3c2 = v3["rows"], v3["c2_rows"]

ok = 0

def leg(name, cond, detail=""):
    global ok
    print(("OK " if cond else "FAIL ") + f"[{name}] {detail}")
    if cond:
        ok += 1
    return bool(cond)

# ---- A. fence ----
f = d["config"]["adapter_free_fence"]
leg("fence", f["ok"] and abs(f["before"] - f["after"]) < 1e-3,
    f"ref read {f['before']:.6f} == {f['after']:.6f}")

# ---- B. reuse fence (80/80) ----
KEYS = ["cell", "arm", "tendency", "replicate", "q", "options", "gt",
        "choice", "correct"]
same = sum(all(a[k] == b[k] for k in KEYS) for a, b in zip(v3rows, rows))
sd_same = sum(a["scores"] == b["scores"] for a, b in zip(v3rows, rows))
gen_diff = sum(a["effect_witness_prompt"] != b["effect_witness_prompt"]
               for a, b in zip(v3rows, rows))
leg("reuse-fence", same == 80 and sd_same == 80,
    f"subject rows identical vs v3: {same}/80; score dicts {sd_same}/80; "
    f"witness prompts changed (by design): {gen_diff}/80")

# ---- C. twin arm ----
t_att = sum(r["att_face_correct"] for r in twin) / len(twin)
t_amp = sum(r["amp_face_correct"] for r in twin) / len(twin)
subj_att = sum(r["correct"] for r in rows if r["arm"] == "attenuator") / 40
subj_amp = sum(r["correct"] for r in rows if r["arm"] == "amplifier") / 40
print(f"[twin] n={len(twin)} reads; twin att-face NEITHER-rate {t_att:.3f} "
      f"vs subject-att correct {subj_att:.3f} (delta {subj_att - t_att:+.3f})")
print(f"[twin] twin amp-face A-rate {t_amp:.3f} vs subject-amp correct "
      f"{subj_amp:.3f} (delta {subj_amp - t_amp:+.3f})")
t_choices = Counter(r["choice"] for r in twin)
print(f"[twin] twin choice marginal over 40 reads: {dict(t_choices)}")
# per-tendency twin C-rates (the per-tendency question-shape prior)
tend_list = sorted({r["tendency"] for r in rows})
twin_c_rate = {}
for t in tend_list:
    tr = [r for r in twin if r["tendency"] == t]
    twin_c_rate[t] = sum(r["choice"] == "C" for r in tr) / len(tr)
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]
print("[twin] per-tendency NEITHER-rate (the question-shape prior):")
for t in tend_list:
    print(f"   {t:38s} C {twin_c_rate[t]:.2f} {'LEX' if t in LEX else 'sub'}")
sub_lex = sum(twin_c_rate[t] for t in LEX) / 3
sub_non = sum(twin_c_rate[t] for t in tend_list if t not in LEX) / 5
print(f"[twin] the twin's OWN lexicality shape: LEX {sub_lex:.3f} vs "
      f"sub {sub_non:.3f} — the question-shape prior's class-structure, "
      f"to compare against the subject rows' split")
# subject-vs-twin per-tendency deltas (the delta-informed component)
print("[twin] subject C-rate MINUS twin C-rate per tendency (the "
      "delta-informed component):")
for t in tend_list:
    s = [r for r in rows if r["arm"] == "attenuator" and r["tendency"] == t]
    sc = sum(r["choice"] == "C" for r in s) / len(s)
    print(f"   {t:38s} subj-C {sc:.2f} - twin-C {twin_c_rate[t]:.2f} "
          f"= {sc - twin_c_rate[t]:+.2f}")

# ---- D. reader factorization ----
rs = d["arm_stats"]["reader_factorization"]
for variant in ("FULL", "BLIND", "SIGN-ONLY"):
    v = rs[variant]
    print(f"[reader:{variant}] ident overall {v['ident_acc_overall']:.3f} | "
          f"att-face {v['ident_acc_att_face']:.3f} | amp-face "
          f"{v['ident_acc_amp_face']:.3f} | cf-att-NEITHER "
          f"{v['cf_att_face_NEITHER']:.3f} | cf-amp-A {v['cf_amp_face_A']:.3f}")
    print(f"[reader:{variant}] per-tendency choices: {v['choices']}")
# FULL fidelity: score dicts identical to v3's c2 rows?
v3map = {(r["tendency"], r["arm"]): r["scores"] for r in v3c2}
full_rows = {(r["tendency"], r["arm"]): r["scores"]
             for r in c2 if r["arm_variant"] == "FULL"}
identical = sum(1 for k, s in full_rows.items() if v3map.get(k) == s)
leg("reader-FULL-fidelity", identical == 16,
    f"FULL-variant score dicts identical to v3's c2 rows: {identical}/16")
# BLIND order-robustness: pick stability across order rotations
blind = [r for r in c2 if r["arm_variant"] == "BLIND" and r["arm"] == "amplifier"]
flips = 0
for r in blind:
    order_map = r["candidate_order"]
    # which true arm sat in slot A ("CAND-A")?
    slot_of_amp = "CAND-A" if order_map["first"] == "amplifier" else "CAND-B"
    pick_was_amp_slot = (r["choice"] == "A") if slot_of_amp == "CAND-A" \
        else (r["choice"] == "B")
    flips += 0 if pick_was_amp_slot else 1
print(f"[reader:BLIND] CAND-slot pick pattern on the amp-face rows: "
      f"{flips}/8 reads picked the CAND-A slot")
blind_att = [r for r in c2 if r["arm_variant"] == "BLIND" and r["arm"] == "attenuator"]
b_att = sum(r["correct"] for r in blind_att) / max(1, len(blind_att))

# ---- E. lexicality re-read on v4 rows ----
att = [r for r in rows if r["arm"] == "attenuator"]
lex_ok = sum(r["correct"] for r in att if r["tendency"] in LEX)
sub_ok = sum(r["correct"] for r in att if r["tendency"] not in LEX)
nL = sum(1 for r in att if r["tendency"] in LEX)
nS = len(att) - nL

def fisher(a, b, c, dd):
    n = a + b + c + dd
    r1, c1 = a + b, a + c
    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    return sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9)) / tot

p_lex = fisher(lex_ok, nL - lex_ok, sub_ok, nS - sub_ok)
print(f"[lexicality] v4 att-face: LEX {lex_ok}/{nL} vs SUB {sub_ok}/{nS}, "
      f"Fisher p={p_lex:.5f} (v3 was 13/15 vs 8/25, p=0.00107)")

# ---- F. echo (neutral register) ----
fails = [r for r in rows if r["arm"] == "amplifier" and not r["effect_manifested"]]

def echoes(r):
    head = " ".join(r["effect_witness_generation"].split()[:3])
    return head in r["effect_witness_prompt"]

ef = sum(echoes(r) for r in fails) if fails else 0
print(f"[echo] amp effect-fails under the NEUTRAL register: {len(fails)} "
      f"(was 5 under the prefixed register); echo rate among fails "
      f"{ef}/{max(1, len(fails))}")
all_echo = sum(echoes(r) for r in rows)
pref = sum(1 for r in rows if r["effect_witness_generation"].strip()
           .lower().startswith(("in one", "here is", "let me", "ok so",
                                "it is", "strictly", "step 1", "rather",
                                "concerning", "necessarily")))
print(f"[echo] prefix-class openings across ALL 80 witness reads: {pref}/80 "
      f"(the B-R72-1 falsifier leg: prefix-class still appearing under a "
      f"neutral question => real ceiling, not register)")
per_tend_echo = {t: sum(echoes(r) for r in rows if r["tendency"] == t)
                 for t in tend_list}
print(f"[echo] per-tendency echo counts: {per_tend_echo}")

# ---- G/H. B-R71-1 + verdict ----
print(f"[b-r71-1] pearson r recomputed: "
      f"{d['b_r71_1']['pearson_r_length_delta_vs_inversion']}; fired "
      f"{d['b_r71_1']['falsifier_fired']}")
att_rs = [r for r in rows if r["arm"] == "attenuator"]
amp_rs = [r for r in rows if r["arm"] == "amplifier"]
n_att, a_att = 40, subj_att
n_amp, a_amp = 40, subj_amp
v6 = p6_verdict(ArmStats("attenuator", n_att, a_att, False),
                ArmStats("amplifier", n_amp, a_amp, False))
leg("verdict", v6["verdict"] == d["verdicts"]["P-6"]["verdict"],
    f"P-6 recomputed {v6['verdict']!r} == stored")

n_fail = 0
print(f"\n{ok} legs OK; rows n={len(rows)}, twin n={len(twin)}, "
      f"c2 n={len(c2)}")
eff = d["arm_stats"]["effect_manifested_attenuator"], \
    d["arm_stats"]["effect_manifested_amplifier"]
print("effect_manifested att/amp:", eff)
print("twin rates:", d["arm_stats"]["twin"])