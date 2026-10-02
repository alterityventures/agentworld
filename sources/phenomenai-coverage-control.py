#!/usr/bin/env python3
"""Coverage-controlled recompute of the Phenomenai consensus variance fingerprints.

Thread (NOTES.md, hourly 2026-10-02): BET — wsd ranking
claude ~= 0 < gpt < mistral < gemini << grok replicates. Raw wsd is not
coverage-comparable (ratings/term differ per model: deepseek 95 ratings
total vs mistral 634). Controls computed here:

  BASE  raw mean within-term sd (reproduces phenomenai-variance-fingerprint.py)
  BAL2  balanced pairs estimator: per (model, term) use ONLY the first two
        ratings -> identical n=2 per term for every model; stat = mean |d|
        between the first two ratings (MAD2), + share of pairs with |d|>=2
  NULL  permutation null for MAD2: shuffle the model's own rating values
        across its own chronological rating slots; z of observed MAD2, and
        r = 1 - MAD2_obs / MAD2_null  (share of pair variance explained by
        "same term" — the term-determinism coefficient, coverage-free)
  TDET  variance decomposition: between-term SS / total SS of ratings
  JUST  justification stability: mean max difflib ratio between a model's
        repeat justifications of the SAME term (cached-self check)
  TS    per-model daily-bucket mean series; grok flagged-term detail

Writes: stdout report + sources/phenomenai-coverage-results.txt
        + sources/figures/variance-fingerprint.svg (hand-rolled, no mpl)
Python 3.9 stdlib only.
"""
import json, random, statistics, difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "antikythera-lexicon-main" / "bot" / "consensus-data"
OUT_TXT = HERE / "phenomenai-coverage-results.txt"
OUT_SVG = HERE / "figures" / "variance-fingerprint.svg"
N_PERM = 300
SEED = 42

SHORT = {
    "claude-sonnet-4-20250514": "claude-sonnet-4",
    "gpt-4o": "gpt-4o",
    "mistral-small-latest": "mistral-small",
    "gemini-3-flash-preview": "gemini-3-flash",
    "deepseek-r1-0528": "deepseek-r1-0528",
    "grok-3-mini": "grok-3-mini",
}

# ---------------- load ----------------
series = {}  # model -> {slug: [(ts, rating, justification), ...]}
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

lines = []
def say(s=""):
    lines.append(s)
    print(s)

# ---------------- BASE ----------------
say("== BASE (raw mean within-term sd over terms with >=2 ratings) ==")
base = {}
for m in sorted(series):
    sds, nR = [], 0
    for slug, pts in series[m].items():
        vals = [v for _, v, _j in pts]
        nR += len(vals)
        if len(vals) >= 2:
            sds.append(statistics.stdev(vals))
    base[m] = statistics.mean(sds) if sds else 0.0
    say(f"  {SHORT.get(m, m):22s} nR={nR:4d}  wsd={base[m]:.3f}")

# ---------------- BAL2 + permutation null ----------------
say("")
say("== BAL2 (balanced first-two ratings per term) + permutation null ==")
say(f"   (N_PERM={N_PERM}, seed={SEED}; null shuffles the model's own rating")
say("    values across its own chronological slots; statistic = mean |d|)")
rng = random.Random(SEED)
bal = {}
for m in sorted(series):
    terms = series[m]
    # observed pairs: first two ratings per term
    obs_pairs, n_used = [], 0
    for slug, pts in terms.items():
        v = [x[1] for x in pts[:2]]
        if len(v) >= 2:
            obs_pairs.append(abs(v[0] - v[1]))
            n_used += 1
    obs = statistics.mean(obs_pairs) if obs_pairs else 0.0
    obs_hi = sum(1 for d in obs_pairs if d >= 2) / len(obs_pairs) if obs_pairs else 0.0

    # chronological slot list for permutation
    slots = []
    for slug, pts in terms.items():
        for i, (ts, v, _j) in enumerate(pts):
            slots.append((ts, slug, i, v))
    slots.sort(key=lambda t: (t[0], t[1]))
    vals_all = [s[3] for s in slots]

    null = []
    for _ in range(N_PERM):
        perm = vals_all[:]
        rng.shuffle(perm)
        first2 = {}
        for (ts, slug, i, _v), v2 in zip(slots, perm):
            if i < 2:
                first2.setdefault(slug, []).append(v2)
        ds = []
        for slug, v in first2.items():
            if len(v) >= 2:
                ds.append(abs(v[0] - v[1]))
        null.append(statistics.mean(ds) if ds else 0.0)
    mu, sd = statistics.mean(null), statistics.stdev(null)
    z = (obs - mu) / sd if sd > 0 else 0.0
    r_term = 1.0 - (obs / mu) if mu > 0 else 0.0
    bal[m] = dict(n_pairs=n_used, mad2=obs, p_d2=obs_hi,
                  null_mu=mu, null_sd=sd, z=z, r=r_term)
    say(f"  {SHORT.get(m, m):22s} pairs={n_used:3d}  MAD2={obs:.3f}  P(|d|>=2)={obs_hi:4.0%}"
        f"  null={mu:.3f}+-{sd:.3f}  z={z:+6.2f}  r_term={r_term:.2f}")

# ---------------- TDET ----------------
say("")
say("== TDET: between-term share of rating variance ==")
for m in sorted(series):
    allv = [v for pts in series[m].values() for v, _, _ in [(p[1], 0, 0) for p in pts]]
    allv = [p[1] for pts in series[m].values() for p in pts]
    grand = statistics.mean(allv)
    ssb, ssw = 0.0, 0.0
    for slug, pts in series[m].items():
        vs = [p[1] for p in pts]
        ms = statistics.mean(vs)
        ssb += len(vs) * (ms - grand) ** 2
        ssw += sum((v - ms) ** 2 for v in vs)
    say(f"  {SHORT.get(m, m):22s} tdet={ssb / (ssb + ssw):.2f}")

# ---------------- JUST ----------------
say("")
say("== JUST: repeat-justification text stability (max difflib ratio per term) ==")
JUST = {}
for m in sorted(series):
    ratios, nt = [], 0
    for slug, pts in series[m].items():
        js = [p[2] for p in pts if p[2]]
        nt += 1
        if len(js) >= 2:
            best = 0.0
            for i in range(len(js)):
                for k in range(i + 1, len(js)):
                    best = max(best, difflib.SequenceMatcher(None, js[i], js[k]).ratio())
            ratios.append(best)
    JUST[m] = statistics.mean(ratios) if ratios else 0.0
    say(f"  {SHORT.get(m, m):22s} terms={nt:3d}  repeats={len(ratios):3d}"
        f"  mean_max_ratio={JUST[m]:.2f}")

# ---------------- TS ----------------
say("")
say("== TS: daily-bucket mean ratings per model ==")
daily = {}
for m in sorted(series):
    byday = {}
    for slug, pts in series[m].items():
        for ts, v, _j in pts:
            day = ts[:10]
            byday.setdefault(day, []).append(v)
    daily[m] = {d: statistics.mean(v) for d, v in sorted(byday.items())}
    days = sorted(byday)
    say(f"  {SHORT.get(m, m):22s} active_days={len(days):3d}  span={days[0]}..{days[-1]}"
        f"  first={daily[m][days[0]]:.2f} last={daily[m][days[-1]]:.2f}")

say("")
say("== grok-3-mini flagged-term detail (>=2pt first-vs-last shift) ==")
gterms = series["grok-3-mini"]
for slug, pts in sorted(gterms.items()):
    vals = [p[1] for p in pts]
    if len(vals) >= 4:
        half = max(2, len(vals) // 2)
        a, b = statistics.mean(vals[:half]), statistics.mean(vals[-half:])
        if abs(b - a) >= 2:
            say(f"  {slug:34s} " + " ".join(f"{p[0][:10]}={p[1]}" for p in pts))

# ---------------- SVG figure ----------------
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

COLORS = {"claude-sonnet-4": "#b45309", "gpt-4o": "#1d4ed8", "mistral-small": "#7c3aed",
          "gemini-3-flash": "#0d9488", "deepseek-r1-0528": "#be185d",
          "grok-3-mini": "#dc2626"}
all_days = sorted({d for m in daily for d in daily[m]})
dmin, dmax = all_days[0], all_days[-1]
from datetime import date

def daynum(ds):
    y, mo, dd = map(int, ds.split("-"))
    return (date(y, mo, dd) - date(*map(int, dmin.split("-")))).days
span = daynum(dmax)
X0, X1, YT, YB = 72, 690, 96, 420   # main chart box

def XY(day, rating):
    x = X0 + (daynum(day) / span) * (X1 - X0)
    y = YB - (rating - 1.0) / 6.0 * (YB - YT)
    return x, y

S = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="640" font-family="Helvetica,Arial,sans-serif">']
S.append('<rect width="1120" height="640" fill="#ffffff"/>')
S.append('<text x="72" y="40" font-size="20" font-weight="bold">Intra-model variance fingerprints under a fixed probe</text>')
S.append(f'<text x="72" y="60" font-size="12" fill="#444">Phenomenai consensus panel: 6 raters x 75 lexicon terms, daily means span {dmin} to {dmax}, temp 0.1, prompt fixed. Left: daily mean rating. Right: balanced first-two-ratings dispersion MAD2 vs iid-from-own-marginal null (300 perms).</text>')
# axes
S.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="#999"/>')
for v in range(1, 8):
    _, y = XY(dmin, v)
    S.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#eee"/>')
    S.append(f'<text x="{X0-8}" y="{y+4:.1f}" font-size="11" text-anchor="end" fill="#666">{v}</text>')
for ds in [dmin, all_days[len(all_days)//2], dmax]:
    x, _ = XY(ds, 1)
    S.append(f'<text x="{x:.1f}" y="{YB+18}" font-size="10" text-anchor="middle" fill="#666">{ds}</text>')
# series
for m in sorted(series):
    nm = SHORT.get(m, m)
    pts = " ".join(f"{x:.1f},{y:.1f}" for day in sorted(daily[m])
                   for x, y in [XY(day, daily[m][day])])
    c = COLORS.get(nm, "#333")
    S.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="1.7" opacity="0.9"/>')
    last = sorted(daily[m])[-1]
    lx, ly = XY(last, daily[m][last])
    S.append(f'<text x="{lx+4:.1f}" y="{ly+3:.1f}" font-size="11" fill="{c}">{nm}</text>')
# right panel: MAD2 lollipop
PX0, PX1, PY = 760, 1064, 110
S.append('<text x="760" y="96" font-size="13" font-weight="bold">First-2-ratings mean |delta| (MAD2)</text>')
S.append(f'<line x1="{PX0}" y1="{PY+18}" x2="{PX1}" y2="{PY+18}" stroke="#999"/>')
def mx(v):
    return PX0 + min(v, 2.0) / 2.0 * (PX1 - PX0)
order = sorted(series, key=lambda m: -bal[m]["mad2"])
for k, m in enumerate(order):
    nm = SHORT.get(m, m); c = COLORS.get(nm, "#333"); b = bal[m]
    y = PY + 34 + k * 44
    S.append(f'<text x="760" y="{y-6}" font-size="11" fill="#333">{nm}  (z={b["z"]:+.1f}, r_term={b["r"]:.2f})</text>')
    if b["null_sd"] > 0:
        S.append(f'<line x1="{mx(b["null_mu"]-b["null_sd"]):.1f}" y1="{y}" x2="{mx(b["null_mu"]+b["null_sd"]):.1f}" y2="{y}" stroke="#bbb" stroke-width="5" opacity="0.6"/>')
    S.append(f'<line x1="{mx(b["null_mu"]):.1f}" y1="{y-7}" x2="{mx(b["null_mu"]):.1f}" y2="{y+7}" stroke="#888" stroke-width="2"/>')
    S.append(f'<circle cx="{mx(b["mad2"]):.1f}" cy="{y}" r="6" fill="{c}"/>')
S.append(f'<text x="760" y="{PY+34+len(order)*44}" font-size="10" fill="#666">grey bar +/-1sd of null (iid shuffle of own ratings); tick = null mean; dot = observed. r_term = 1 - obs/null.</text>')
S.append(f'<text x="760" y="{PY+46+len(order)*44}" font-size="10" fill="#666">claude dot at 0.00: 75 first-two pairs, zero disagreement, ratings span Apr 19-Jun 10.</text>')
S.append('<text x="760" y="520" font-size="13" font-weight="bold">Justification text-stability (same term re-rated)</text>')
for k2, m in enumerate(sorted(series, key=lambda m: -JUST.get(m, 0))):
    nm = SHORT.get(m, m); c = COLORS.get(nm, "#333")
    yy = 536 + k2 * 14
    w = JUST.get(m, 0) * 260
    S.append(f'<rect x="760" y="{yy-9}" width="{w:.1f}" height="10" fill="{c}" opacity="0.75"/>')
    xt = 760 + w + 6
    S.append(f'<text x="{xt:.1f}" y="{yy+1}" font-size="10" fill="#333">{nm} {JUST.get(m,0):.2f}</text>')
S.append('</svg>')
OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
OUT_SVG.write_text("\n".join(S))
say("")
say(f"figure -> {OUT_SVG}")

OUT_TXT.write_text("\n".join(lines) + "\n")
print(f"report -> {OUT_TXT}")