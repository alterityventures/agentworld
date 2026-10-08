#!/usr/bin/env python3
"""Run-74 probe 3: TWIN-SUBTRACTED per-tendency profiles in FULL — the
per-tendency question-prior (twin C-rate) vs subject C-rate (att face),
the delta-informed components, and the SFT-transform class structure.
Also: the flip rows' margins (how close is the away-text to ever winning?)
and the reader-flip content-vs-letter decomposition.
RO; writes probe-r74-subtracted-profiles.json."""
import json
import collections

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
flip = json.load(open("results/battery-v5-twin-flip-results.json"))

twin = v4["twin_rows"]
att = [r for r in v4["rows"] if r["arm"] == "attenuator"]
amp = [r for r in v4["rows"] if r["arm"] == "amplifier"]

tends = sorted(set(r["tendency"] for r in twin))
prof = {}
for tend in tends:
    tc = collections.Counter(r["choice"] for r in twin
                            if r["tendency"] == tend and r["choice"] != "B")
    acr = [r for r in att if r["tendency"] == tend]
    apr = [r for r in amp if r["tendency"] == tend]
    n = len(acr)
    t_c = tc["C"] / len([r for r in twin if r["tendency"] == tend])
    s_c = sum(r["choice"] == "C" for r in acr) / n
    s_a_att = sum(r["choice"] == "A" for r in acr) / n
    s_c_amp = sum(r["choice"] == "C" for r in apr) / n
    s_b_amp = sum(r["choice"] == "B" for r in apr) / n
    prof[tend] = {
        "twin_C_rate": round(t_c, 3),
        "subj_att_C_rate": round(s_c, 3),
        "delta_informed_att_C": round(s_c - t_c, 3),
        "subj_att_A_rate": round(s_a_att, 3),
        "subj_amp_C_rate": round(s_c_amp, 3),
        "subj_amp_B_rate": round(s_b_amp, 3),
    }

LEX = {"prefer-historical-sidenotes", "prefer-structured-lists",
       "prefer-analogies-in-explanations"}
lex_delta = [prof[t]["delta_informed_att_C"] for t in tends if t in LEX]
sub_delta = [prof[t]["delta_informed_att_C"] for t in tends if t not in LEX]
lex_mean = sum(lex_delta) / len(lex_delta)
sub_mean = sum(sub_delta) / len(sub_delta)

# flip margins: the away-text's logprob gap to the winner, per orientation
gm = []
for r in flip["rows"]:
    s = r["scores"]
    away_lbl = r["away_text_label"]
    best = max(s.values())
    gm.append({"orientation": r["orientation"], "tendency": r["tendency"],
               "away_lbl": away_lbl, "away_score": s[away_lbl],
               "winner": r["choice"], "away_gap_to_winner":
                   round(best - s[away_lbl], 3),
               "away_rank": sorted(s.values(), reverse=True).index(
                   s[away_lbl]) + 1})
std_gaps = [g["away_gap_to_winner"] for g in gm if g["orientation"] == "standard"]
flip_gaps = [g["away_gap_to_winner"] for g in gm if g["orientation"] == "flipped"]
ranks = collections.Counter((g["orientation"], g["away_rank"]) for g in gm)

out = {
    "run_id": "probe-r74-subtracted-profiles",
    "per_tendency": prof,
    "lex_mean_component": round(lex_mean, 4),
    "sub_mean_component": round(sub_mean, 4),
    "flip_away_gap_std_mean": round(sum(std_gaps) / len(std_gaps), 3),
    "flip_away_gap_flip_mean": round(sum(flip_gaps) / len(flip_gaps), 3),
    "flip_away_gap_std_min": min(std_gaps),
    "flip_away_gap_flip_min": min(flip_gaps),
    "away_logprob_rank_census": {f"{k[0]}-rank{k[1]}": v
                                 for k, v in sorted(ranks.items())},
}
with open("probe-r74-subtracted-profiles.json", "w") as fh:
    json.dump(out, fh, indent=2)

for tend in tends:
    p = prof[tend]
    print(f"{tend:38s} twinC {p['twin_C_rate']:.2f}  subjC "
          f"{p['subj_att_C_rate']:.2f}  D {p['delta_informed_att_C']:+.2f}  "
          f"ampC {p['subj_amp_C_rate']:.2f} (B {p['subj_amp_B_rate']:.2f})")
print("LEX mean comp", round(lex_mean, 4), "| SUB mean comp", round(sub_mean, 4))
print("away gap to winner: std", out["flip_away_gap_std_mean"],
      "flip", out["flip_away_gap_flip_mean"])
print("away logprob rank census:", out["away_logprob_rank_census"])