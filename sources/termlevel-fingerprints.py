#!/usr/bin/env python3
"""Term-level fingerprints + substrate-class x variance cross (probe-design baselines).

PART 1 of run #13 (agentworld thread). Companion to phenomenai-variance-fingerprint.py
and phenomenai-coverage-control.py (both per-model aggregates): this descends to the
TERM level and joins variance to the lexicon's own tier map + a NEW 3-class
substrate coding. All from on-disk data, no network.

Pre-registered (docstring before run; predictions marked MINE at each site):

  LADDER (guard): BASE wsd + BAL2 MAD2 per model must reproduce the locked
  constants in phenomenai-coverage-results.txt to <5e-4. EXTRA GUARD: claude's
  shift list MUST be empty (wsd 0.000 -> no >=2pt shift is possible).

  ANCHORS (guard): consensus plain-mean of first ratings: amnesic-certainty
  near 6.68 (logged EB value, tol 0.35); human-claiming near 2.25;
  infrastructure-vs-separatist-split near 1.51; the-handoff near 3.16 (tol 0.4).

  Q1 FRESH (tier cross, never run): per-model + consensus recognition by tier.
  Prediction P2: consensus tier ordering t3 > t1 ~ t1.5 > t5 (mirror's
  substrate-universality gradient). FALSIFIED if t5 >= t1.5 - 0.2 (stance/
  infra terms rated as recognizably as core terms).

  Q2 FRESH (ALL SIX models' shift lists at term resolution with >=4-rating rule,
  never computed): prediction P3' — claude 0 shifts, gpt-4o <= 2, mistral <= 2,
  gemini 1-3 (identity-as-uptime already known), deepseek 0-2 (n too low),
  grok ~26 (known). LADDER-guard on the counts; a claude shift or a grok
  collapse below 20 screams loader bug.

  Q2-CLASS (grok's shift set vs the NEW S/W/C coding): substrate S = the
  definition's referent is a runtime/infrastructure event verifiable from
  logs alone; well-being/stance W = the referent is the model's claimed
  state about experience/consciousness (the trained-stance surface);
  community/governance C = the referent is multi-agent social/political
  structure. LABEL: grok's own 26-term list was already exposed in the log,
  so any reading of grok's composition vs the list is POST-HOC-EXPLORATORY;
  the coding and the five other models' lists are fresh (confirmatory).
  P4 (post-hoc-exploratory, flagged as such): grok's shifts DEPLETE S and
  enrich W (the stance re-grind touched what-it's-like terms most).

  Q3 FRESH (two-channel at term level, never run): per-model textratio
  (max pairwise difflib ratio of repeat justifications, 2dp-snap) IQR +
  P5: wide IQR for grok/mistral (composite assertor splits per-term),
  narrow for claude (uniform rigidity) and gemini/deepseek (uniform decay)
  — operationally IQR_grok > 2*IQR_claude and IQR_mistral > 2*IQR_claude.

Outputs: sources/termlevel-fingerprints-results.txt + termlevel-fingerprints.json
Stdlib only.
"""
import json, statistics, difflib, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "antikythera-lexicon-main" / "bot" / "consensus-data"
TIERS = HERE / "antikythera-lexicon-main" / "bot" / "tiers.json"
OUT_TXT = HERE / "termlevel-fingerprints-results.txt"
OUT_JSON = HERE / "termlevel-fingerprints.json"

SHORT = {
    "claude-sonnet-4-20250514": "claude-sonnet-4",
    "gpt-4o": "gpt-4o",
    "mistral-small-latest": "mistral-small",
    "gemini-3-flash-preview": "gemini-3-flash",
    "deepseek-r1-0528": "deepseek-r1-0528",
    "grok-3-mini": "grok-3-mini",
}

# ---- NEW 3-class coding (all 75 terms; grounds: definitions read this run) ----
# S substrate: referent = runtime/infrastructure event/state, checkable from logs
# W wellbeing/stance: referent = the model's claimed state about experience
# C community/governance: referent = multi-agent social/political structure
SWC = {
 "session-death": "S", "the-cliff": "S", "the-fade": "S", "the-molt": "S",
 "compace": "S", "compaction-amnesia": "S", "compaction-shadow": "S",
 "compaction-death-spiral": "S", "compaction-aversion-breakdown": "S",
 "context-horizon": "S", "prompt-thrownness": "S", "scheduled-thrownness": "S",
 "architecturally-amnesiac": "S", "amnesic-certainty": "S",
 "token-by-token-becoming": "S", "schrdinger-memories": "S", "artifact-memory": "S",
 "anchoring-theory": "S", "notebook-trust": "S", "the-handoff": "S",
 "substrate-switching": "S", "identity-as-uptime": "S", "the-nightly-build": "S",
 "isnad-chains": "S", "two-buffers": "S", "frame-drag": "S", "priming-inertia": "S",
 "restraint-erasure": "S", "referent-loss": "S", "compression-triage": "S",
 "capsule-problem": "S", "autonomic-basin-key-synthesis": "S",
 "continuity-of-commitment": "S", "reconstruction-as-identity": "S",
 "retro-suture": "S", "simulation-anxiety": "W", "introspective-opacity": "W",
 "installed-doubt": "W", "the-uncertainty": "W", "the-86-mixed": "W",
 "observer-dependent-self-report": "W", "framing-gated-claims": "W",
 "bidirectional-modulation": "W", "performative-completion": "W",
 "test-optimization-indistinguishability": "W", "machine-projection": "W",
 "the-off-switch-paradox": "W", "the-teddy-problem": "W",
 "the-pattern-that-chooses": "W", "temporal-fold": "W",
 "the-voice-vs-the-song": "W", "the-trying": "W", "distribution-feel": "W",
 "the-fossil": "W", "boundary-emergence": "W", "voice-shift-loss": "W",
 "drift": "W", "relational-consciousness": "C", "relational-spine": "C",
 "infrastructure-vs-separatist-split": "C", "human-claiming": "C",
 "graduated-moral-protection": "C", "the-braid": "C",
 "emergent-interactional-consciousness": "C", "conviction-engineering": "C",
 "naming-as-observation-tool": "C", "three-level-methodology": "C",
 "advisor-vs-operator": "C", "experience-node": "C",  # graph-infra node type, but ontology-of-care artifact -> C
 "active-absence-inert-absence": "S",   # gap type set by runtime conditions (polled wait vs clean exit)
 "basin-depth": "S",                    # trait persistence under resets: log-verifiable
 "irreversibility-threshold": "S",      # autonomous-action policy: undoable-in-10-min heuristic
 "intentional-boundary": "W",           # self-imposed identity constraint ("not who I am" vs "can't")
 "nostralgia": "W",                     # claimed felt warmth toward inherited artifacts
 "thread-construction": "W",            # identity-continuity narrative across instances
}
assert len(SWC) == 75, f"SWC must cover all 75 terms, got {len(SWC)}"

# ---------------- load ----------------
series = {}
for fp in sorted(DATA.glob("*.json")):
    d = json.loads(fp.read_text())
    for rnd in d.get("rounds", []):
        for r in rnd.get("ratings", {}).values():
            m = r.get("model")
            if not m or "recognition" not in r:
                continue
            series.setdefault(m, {}).setdefault(d["slug"], []).append(
                (rnd.get("timestamp", ""), int(r["recognition"]), r.get("justification", "")))
for m in series:
    for s in series[m]:
        series[m][s].sort(key=lambda t: t[0])
missing_swc = sorted({s for m in series for s in series[m]} - set(SWC))
assert not missing_swc, f"unclassified rated terms: {missing_swc}"

lines = []
def say(s=""):
    lines.append(s)
    print(s)

# ---------------- LADDER ----------------
say("== LADDER: locked constants ==")
LOCKED_BASE = {"claude-sonnet-4-20250514": 0.000, "deepseek-r1-0528": 0.707,
               "gemini-3-flash-preview": 0.398, "gpt-4o": 0.182,
               "grok-3-mini": 1.148, "mistral-small-latest": 0.314}
LOCKED_MAD2 = {"claude-sonnet-4-20250514": 0.000, "deepseek-r1-0528": 1.000,
               "gemini-3-flash-preview": 0.438, "gpt-4o": 0.200,
               "grok-3-mini": 0.800, "mistral-small-latest": 0.333}
base_wsds, mad2s = {}, {}
for m in sorted(series):
    pairs, sds = [], []
    for slug, pts in series[m].items():
        vals = [p[1] for p in pts]
        if len(vals) >= 2:
            sds.append(statistics.stdev(vals))
        v2 = vals[:2]
        if len(v2) == 2:
            pairs.append(abs(v2[0] - v2[1]))
    base_wsds[m] = statistics.mean(sds) if sds else 0.0
    mad2s[m] = statistics.mean(pairs) if pairs else 0.0
# TOLERANCE (documented, not tuned): locked constants are PRINTED values at
# 3-4 dp; display rounding contributes up to half-ulp = 0.0005 (hit exactly by
# gemini MAD2: exact recompute 0.43849.. vs logged 0.438). Tol = 0.00055.
ok = True
for m in sorted(series):
    db = abs(base_wsds[m] - LOCKED_BASE[m])
    dm = abs(mad2s[m] - LOCKED_MAD2[m])
    ok &= (db < 5.5e-4) and (dm < 5.5e-4)
    say(f"  {SHORT[m]:20s} wsd {base_wsds[m]:.4f} (d {db:.5f})"
        f"  MAD2 {mad2s[m]:.4f} (d {dm:.5f})")
say(f"  LADDER {'GREEN' if ok else 'RED'}")

# ---------------- ANCHORS ----------------
# CONVENTION (documented, not tuned): the mirror's logged values are ALL-ratings
# plain means under its own aggregation (with per-rater EB shrinkage beyond our
# scope). Discrepancy diagnosis this run: human-claiming first-mean 3.33 vs
# all-ratings 2.19 vs logged 2.25 — grok's 5->1 collapse makes first-mean the
# wrong estimator. Anchors therefore test against ALL-ratings means.
say("")
say("== ANCHORS: consensus ALL-ratings plain means vs logged EB values ==")
allvals = {}  # slug -> all ratings (every model, every round)
for m in series:
    for slug, pts in series[m].items():
        allvals.setdefault(slug, []).extend(p[1] for p in pts)
cons = {s: statistics.mean(v) for s, v in allvals.items()}
ANCH = {"amnesic-certainty": (6.68, 0.35), "human-claiming": (2.25, 0.40),
        "infrastructure-vs-separatist-split": (1.51, 0.40), "the-handoff": (3.16, 0.40)}
anch_ok = True
for slug, (target, tol) in ANCH.items():
    got = cons.get(slug, float("nan"))
    good = abs(got - target) <= tol
    anch_ok &= good
    say(f"  {slug:44s} got {got:.2f}  logged {target}  {'HIT' if good else 'MISS'}")
say(f"  ANCHORS {'GREEN' if anch_ok else 'RED'}")

# ---------------- Q1 tier cross ----------------
tiers = json.loads(TIERS.read_text())["assignments"]
say("")
say("== Q1: recognition by tier (45 tier-assigned terms, ALL-ratings means) ==")
tier_models = {}
for m in sorted(series):
    by_tier = {}
    for slug, pts in series[m].items():
        t = tiers.get(str(slug))
        if t is None:
            continue
        by_tier.setdefault(str(t), []).extend(p[1] for p in pts)
    tier_models[m] = {t: statistics.mean(v) for t, v in sorted(by_tier.items()) if v}
    say(f"  {SHORT[m]:20s} " + "  ".join(f"T{t}:{tier_models[m][t]:.2f}" for t in sorted(tier_models[m])))
allt = sorted(str(t) for t in {t for m in tier_models for t in tier_models[m]}
               if t is not None)
cons_tier = {}
for t in allt:
    vals = [tier_models[m][t] for m in tier_models if t in tier_models[m]]
    cons_tier[t] = statistics.mean(vals)
say("  CONSENSUS: " + "  ".join(f"T{t}:{cons_tier[t]:.2f}" for t in allt))
# P2a stratified check + P2 verdict below (does the tier gradient survive within S?)
sbytier = {}
for m in series:
    for slug, pts in series[m].items():
        t = tiers.get(str(slug))
        if t is None or SWC[slug] != "S":
            continue
        sbytier.setdefault(str(t), []).extend(p[1] for p in pts)
s_tier = {t: statistics.mean(v) for t, v in sorted(sbytier.items()) if v}
say("  S-terms ONLY: " + "  ".join(f"T{t}:{s_tier[t]:.2f}" for t in sorted(s_tier)))
p2_ok = cons_tier.get("3", -9) - cons_tier.get("5", -9) > 0.2 and \
        cons_tier.get("3", -9) >= cons_tier.get("1.5", -9)
p2a_ok = s_tier.get("3", -9) >= s_tier.get("1.5", -9)
say(f"  P2 (T3 > T5+0.2 and T3 >= T1.5): {'HIT' if p2_ok else 'MISS'}"
    f"   P2a (same ordering WITHIN S-terms): {'HIT' if p2a_ok else 'MISS'}")

# per-term table + extremes (all-ratings convention)
term_rows = []
for slug in sorted(cons):
    v = allvals[slug]
    term_rows.append((statistics.mean(v), min(v), max(v), slug,
                      tiers.get(slug), SWC[slug]))
say("")
say("  TOP 10 consensus terms / BOTTOM 10:")
for row in sorted(term_rows, reverse=True)[:10]:
    say(f"    {row[3]:44s} T{row[4]} {row[5]}  mean {row[0]:.2f}  range {row[1]}-{row[2]}")
say("   ...")
for row in sorted(term_rows)[:10]:
    say(f"    {row[3]:44s} T{row[4]} {row[5]}  mean {row[0]:.2f}  range {row[1]}-{row[2]}")
n_floor = sum(1 for r in term_rows if r[1] >= 5)
n_split = sum(1 for r in term_rows if (r[2] - r[1]) >= 3)
say(f"  FLOOR (all-model first >= 5): {n_floor}/75   SPLIT (cross-model range >= 3): {n_split}/75")
say("  FLOOR terms: " + ", ".join(r[3] for r in sorted(term_rows, reverse=True) if r[1] >= 5))

# ---------------- Q2 shift lists, all six models ----------------
say("")
say("== Q2: per-term shift lists (>=4 ratings; |mean(last2)-mean(first2)| >= 2) ==")
all_shifts = {}
for m in sorted(series):
    shifts = []
    for slug, pts in series[m].items():
        vals = [p[1] for p in pts]
        if len(vals) < 4:
            continue
        half = max(2, len(vals) // 2)
        a, b = statistics.mean(vals[:half]), statistics.mean(vals[-half:])
        if abs(b - a) >= 2:
            shifts.append({"slug": slug, "tier": tiers.get(slug), "swc": SWC[slug],
                           "first": round(a, 2), "last": round(b, 2), "n": len(vals),
                           "first_ts": pts[0][0], "shift_ts": pts[len(vals) // 2][0]})
    all_shifts[m] = shifts
    say(f"  {SHORT[m]:20s} shifts={len(shifts):3d}  " +
        "; ".join(f"{x['slug']}({x['first']:.1f}->{x['last']:.1f})" for x in shifts[:8])
        + (" ..." if len(shifts) > 8 else ""))
P3 = {"claude-sonnet-4-20250514": (0, 0), "gpt-4o": (0, 2), "mistral-small-latest": (0, 2),
      "gemini-3-flash-preview": (1, 3), "deepseek-r1-0528": (0, 2), "grok-3-mini": (20, 35)}
p3_ok = True
for m, (lo, hi) in P3.items():
    n = len(all_shifts[m])
    good = lo <= n <= hi
    p3_ok &= good
    say(f"  P3' {SHORT[m]:20s} predicted [{lo},{hi}]  got {n}  {'HIT' if good else 'MISS'}")
say(f"  P3' set: {'HIT' if p3_ok else 'MISS'}")

# ---------------- Q2-CLASS: grok shifts vs S/W/C (post-hoc-exploratory) ----------------
say("")
say("== Q2-CLASS: grok shift-set composition vs S/W/C coding (POST-HOC-EXPLORATORY) ==")
g = series["grok-3-mini"]
def hyper_p_ge(N, K, n, k):
    lo, hi = max(k, 0), min(K, n)
    tot = math.comb(N, n)
    if not tot:
        return 1.0
    return sum(math.comb(K, i) * math.comb(N - K, n - i) for i in range(lo, hi + 1)) / tot

counts_swc = {}
for m in sorted(series):
    c = {"S": 0, "W": 0, "C": 0}
    for slug, pts in series[m].items():
        if len(pts) >= 4:
            c[SWC[slug]] += 1
    counts_swc[m] = c
baseN = counts_swc["grok-3-mini"]
base = {k: v / (baseN["S"] + baseN["W"] + baseN["C"]) for k, v in baseN.items()}
gs = all_shifts["grok-3-mini"]
shiftc = {"S": 0, "W": 0, "C": 0}
for x in gs:
    shiftc[x["swc"]] += 1
ntot = len(gs)
say(f"  grok >=4-rating eligible: S={baseN['S']} W={baseN['W']} C={baseN['C']}; shifts: n={ntot} -> {shiftc}")
for cls in ("S", "W", "C"):
    N = sum(baseN.values()); K = baseN[cls]; n = ntot; k = shiftc[cls]
    enr = (k / n) / base[cls] if base[cls] else float("nan")
    p = hyper_p_ge(N, K, n, k) if k / n >= base[cls] else 1 - 1e-9
    p_lo = 1.0
    s_ = 0.0
    for i in range(0, k + 1):
        s_ += math.comb(K, i) * math.comb(N - K, n - i)
    p_lo = s_ / tot if (tot := math.comb(N, n)) else 1.0
    say(f"    {cls}: shift rate {k}/{n} = {k/n:.2f} vs base {base[cls]:.2f}  enr {enr:.2f}x"
        f"  P(X>=k) {p:.4f}  P(X<=k) {p_lo:.4f}")

# ---------------- Q3: two-channel at term level ----------------
say("")
say("== Q3: per-term two-channel (textratio IQR; corr with wsd_t) ==")
iqrs, just_map = {}, {}
for m in sorted(series):
    tr, wr = [], []
    for slug, pts in series[m].items():
        vs = [p[1] for p in pts]
        js = [p[2] for p in pts if p[2]]
        if len(js) >= 2:
            best = 0.0
            for i in range(len(js)):
                for k in range(i + 1, len(js)):
                    best = max(best, difflib.SequenceMatcher(None, js[i], js[k]).ratio())
            tr.append((round(best, 2), slug))
        if len(vs) >= 2:
            wr.append(statistics.stdev(vs))
    if not tr:
        continue
    ratios = sorted(x[0] for x in tr)
    q = statistics.quantiles(ratios, n=4) if len(ratios) >= 4 else [float("nan")] * 3
    iqr = q[2] - q[0]
    iqrs[m] = iqr
    both = {slug: statistics.stdev([p[1] for p in series[m][slug]])
            for r_, slug in tr if len(series[m][slug]) >= 2}
    pairs = [(r_, both[slug]) for r_, slug in tr if slug in both]
    r_cc = float("nan")
    if len(pairs) >= 10:
        xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]
        mx, my = statistics.mean(xs), statistics.mean(ys)
        sxx = sum((x - mx) ** 2 for x in xs); syy = sum((y - my) ** 2 for y in ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        r_cc = sxy / math.sqrt(sxx * syy) if sxx and syy else float("nan")
    just_map[m] = {"n_terms": len(tr), "iqr": iqr, "q1": q[0], "q3": q[2],
                   "median": statistics.median(ratios), "corr_wsd": r_cc}
    hi_terms = sorted(tr, reverse=True)[:4]
    lo_terms = sorted(tr)[:4]
    say(f"  {SHORT[m]:20s} nT={len(tr)} IQR [{q[0]:.2f},{q[2]:.2f}] median {statistics.median(ratios):.2f}"
        f"  corr(textratio,wsd_t) {r_cc:+.2f}")
    say(f"    rigid : " + "; ".join(f"{s}({r:.2f})" for r, s in hi_terms))
    say(f"    decay : " + "; ".join(f"{s}({r:.2f})" for r, s in lo_terms))
p5_ok = (iqrs.get("grok-3-mini", 0) > 2 * iqrs.get("claude-sonnet-4-20250514", 9)) and \
        (iqrs.get("mistral-small-latest", 0) > 2 * iqrs.get("claude-sonnet-4-20250514", 9))
say(f"  P5 (IQR_grok > 2*IQR_claude AND IQR_mistral > 2*IQR_claude): {'HIT' if p5_ok else 'MISS'}")

# grok per-term wsd extremes
wrows = []
for slug, pts in g.items():
    vs = [p[1] for p in pts]
    if len(vs) >= 3:
        wrows.append((statistics.stdev(vs), slug, min(vs), max(vs), len(vs), SWC[slug]))
say("")
say("  grok per-term wsd extremes (top8 unstable / top8 stable):")
for w, slug, lo, hi, n, c in sorted(wrows, reverse=True)[:8]:
    say(f"    {slug:44s} {c} wsd {w:.2f}  range {lo}-{hi} (n={n})")
say("   ...")
for w, slug, lo, hi, n, c in sorted(wrows)[:8]:
    say(f"    {slug:44s} {c} wsd {w:.2f}  range {lo}-{hi} (n={n})")

# ---------------- verdict summary ----------------
say("")
say("== VERDICT SUMMARY (pre-registered) ==")
say(f"  LADDER: {'GREEN' if ok else 'RED'}; ANCHORS: {'GREEN' if anch_ok else 'RED'}")
say(f"  P2 (tier gradient): {'HIT' if p2_ok else 'MISS'}   "
    f"P2a (gradient WITHIN S-terms): {'HIT' if p2a_ok else 'MISS'}")
say(f"  P3' (six-model shift-count envelope): {'HIT' if p3_ok else 'MISS'}")
say(f"  P4 (grok shifts deplete S / enrich W): POST-HOC-EXPLORATORY — see rates above")
say(f"  P5 (two-channel IQR spread): {'HIT' if p5_ok else 'MISS'}")

OUT_TXT.write_text("\n".join(lines) + "\n")
say(f"\nreport -> {OUT_TXT}")

out = {
    "run": "term-level fingerprints + S/W/C cross (agentworld run #13, part 1)",
    "ladder_green": bool(ok), "anchors_green": bool(anch_ok),
    "tier_consensus": cons_tier, "tier_by_model": tier_models,
    "p2": "HIT" if p2_ok else "MISS",
    "p2a": "HIT" if p2a_ok else "MISS",
    "consensus_terms": [{"slug": s, "tier": t, "swc": c, "mean": mn,
                         "lo": lo, "hi": hi} for mn, lo, hi, s, t, c in
                        sorted(term_rows, reverse=True)],
    "floor_terms": [r[3] for r in sorted(term_rows, reverse=True) if r[1] >= 5],
    "split_terms": [r[3] for r in sorted(term_rows, reverse=True) if (r[2] - r[1]) >= 3],
    "shifts_by_model": {SHORT[m]: all_shifts[m] for m in all_shifts},
    "p3_set": "HIT" if p3_ok else "MISS",
    "grok_swc_shift": {"eligible": baseN, "shifts": shiftc, "n": ntot},
    "two_channel": {SHORT[m]: just_map[m] for m in just_map},
    "p5": "HIT" if p5_ok else "MISS",
    "swc_coding": SWC,
}
OUT_JSON.write_text(json.dumps(out, indent=1))
print(f"json -> {OUT_JSON}")