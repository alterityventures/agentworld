#!/usr/bin/env python3
"""Run #7 figure — the exact eps_J(r) curve (from the VERIFIED closed law
tic-eps-curve-exact.closed_laws; no new algebra). Log-log panel:
  - solid curves: eps_J(r) at a1=1, s=1, c in {0.5, 1, 2}
  - dashed: the c->0 corner curve r/(1+r) (also the fast-limit guide)
  - dotted: slow-law guide r * a1^2*u/(c^2 + u*a1^2) for each c
  - dot: reference cell (1,1): eps = 2/5
Numeric entities only."""
import importlib.util
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(SRC / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


probe = load("probe", "tic-eps-curve-exact.py")

W, H = 940, 620
ML, MR, MT, MB = 78, 24, 58, 64
PW, PH = W - ML - MR, H - MT - MB
X0, X1 = 1e-3, 1e3          # r decades: -3..3
Y0, Y1 = 1e-5, 1.2          # eps decades: -5..~0.08 -> decades -5..0


def lx(r):
    return ML + (math.log10(r) - math.log10(X0)) / (math.log10(X1) - math.log10(X0)) * PW


def ly(e):
    e = min(max(e, Y0), Y1)
    return MT + PH - (math.log10(e) - math.log10(Y0)) / (math.log10(Y1) - math.log10(Y0)) * PH


def path(pts):
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)


series = []
for c in (0.5, 1.0, 2.0):
    pts = []
    for i in range(241):
        lr = -3.0 + 6.0 * i / 240.0
        r = 10.0 ** lr
        a2 = r  # a1 = 1
        law = probe.closed_laws(1.0, a2, c, 1.0, 1.0)
        pts.append((lx(r), ly(law["epsJ"])))
    series.append((f"c={c:g}", pts))

corner = [(lx(10.0 ** (-3.0 + 6.0 * i / 240.0)),
           ly(10.0 ** (-3.0 + 6.0 * i / 240.0)
              / (1.0 + 10.0 ** (-3.0 + 6.0 * i / 240.0))))
          for i in range(241)]

guides = []
for c in (0.5, 1.0, 2.0):
    slope = probe.slow_law_value(1.0, c, 1.0, 1.0)
    pts = [(lx(10.0 ** lr), ly(slope * 10.0 ** lr)) for lr in
           [(-3.0 + 0.05 * k) for k in range(0, int(6.0 / 0.05) + 1)
            if slope * 10.0 ** (-3.0 + 0.05 * k) <= 1.2]]
    guides.append((f"slow law c={c:g}", pts))

ref = (lx(1.0), ly(0.4))

svg = []
svg.append('<?xml version="1.0" encoding="UTF-8"?>')
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           'viewBox="0 0 940 620" font-family="Helvetica,Arial,sans-serif">')
svg.append(f'<rect width="{W}" height="{H}" fill="white"/>')
svg.append(f'<text x="{ML}" y="30" font-size="19" fill="#111">'
           'The exact Brillouin efficiency curve of the linear-Gaussian observer pair'
           '</text>')
svg.append(f'<text x="{ML}" y="50" font-size="13" fill="#555">'
           'eps_J(r) = a2(a1+a2) / (beta + (a1+a2)^2),  beta = c^2 s1^2/s2^2  '
           '[a1=1, s1=s2=1] &#8212; run #7, machine-exact to 2e-15 (1647 cells)</text>')
# grid + axes
for de in range(-5, 1):
    e = 10.0 ** de
    y = ly(e)
    svg.append(f'<line x1="{ML}" y1="{y:.2f}" x2="{ML+PW}" y2="{y:.2f}" '
               'stroke="#e8e8e8" stroke-width="1"/>')
    svg.append(f'<text x="{ML-8}" y="{y+4:.2f}" font-size="11" fill="#444" '
               f'text-anchor="end">{e:g}</text>')
for dr in range(-3, 4):
    r = 10.0 ** dr
    x = lx(r)
    svg.append(f'<line x1="{x:.2f}" y1="{MT}" x2="{x:.2f}" y2="{MT+PH}" '
               'stroke="#e8e8e8" stroke-width="1"/>')
    svg.append(f'<text x="{x:.2f}" y="{MT+PH+18}" font-size="11" fill="#444" '
               f'text-anchor="middle">{r:g}</text>')
svg.append(f'<rect x="{ML}" y="{MT}" width="{PW}" height="{PH}" fill="none" '
           'stroke="#333" stroke-width="1.2"/>')
svg.append(f'<text x="{ML+PW/2}" y="{H-14}" font-size="13" fill="#111" '
           'text-anchor="middle">rate ratio r = a2/a1 (log)</text>')
svg.append(f'<text x="{22}" y="{MT+PH/2}" font-size="13" fill="#111" '
           'text-anchor="middle" transform="rotate(-90 22 '
           f'{MT+PH/2})">eps_J = &#8467; / &#963;&#775;_J (log)</text>')
# corner curve (also fast guide)
svg.append(f'<polyline points="{path(corner)}" fill="none" stroke="#888" '
           'stroke-width="1.6" stroke-dasharray="7,5"/>')
svg.append(f'<text x="{lx(300):.2f}" y="{ly(300/301)-8:.2f}" font-size="12" '
           'fill="#666">c&#8594;0 corner = fast guide r/(1+r)</text>')
cols = ["#1a6b2f", "#c26a00", "#7a1f8c"]
# slow-law guides (dotted)
for (label, pts), col in zip(guides, cols):
    svg.append(f'<polyline points="{path(pts)}" fill="none" stroke="{col}" '
               'stroke-width="1.1" stroke-dasharray="2,4" opacity="0.75"/>')
# main curves
for (label, pts), col in zip(series, cols):
    svg.append(f'<polyline points="{path(pts)}" fill="none" stroke="{col}" '
               'stroke-width="2.4"/>')
svg.append(f'<circle cx="{ref[0]:.2f}" cy="{ref[1]:.2f}" r="4.5" fill="#c00"/>')
svg.append(f'<text x="{ref[0]+10:.2f}" y="{ref[1]-8:.2f}" font-size="12" '
           'fill="#c00">reference cell (1,1): eps_J = 2/5</text>')
# legend (manual swatches)
lx0, ly0 = ML + 22, MT + 16
svg.append(f'<rect x="{lx0-10}" y="{ly0-14}" width="238" height="86" fill="white" '
           'stroke="#bbb" stroke-width="1"/>')
for k, ((label, _), col) in enumerate(zip(series, cols)):
    y = ly0 + k * 20
    svg.append(f'<line x1="{lx0}" y1="{y}" x2="{lx0+34}" y2="{y}" '
               f'stroke="{col}" stroke-width="2.4"/>')
    svg.append(f'<text x="{lx0+42}" y="{y+4}" font-size="12" fill="#222">'
               f'eps_J exact, {label}</text>')
y = ly0 + 3 * 20
svg.append(f'<line x1="{lx0}" y1="{y}" x2="{lx0+34}" y2="{y}" stroke="#888" '
           'stroke-width="1.6" stroke-dasharray="7,5"/>')
svg.append(f'<text x="{lx0+42}" y="{y+4}" font-size="12" fill="#222">'
           'corner / fast guide</text>')
svg.append(f'<text x="{lx0}" y="{y+20}" font-size="11" fill="#444">'
           '(dotted: slow laws r &#183; a1&#178;s2&#178;/(c&#178;s1&#178;+a1&#178;s2&#178;))</text>')
svg.append('</svg>')

out = HERE / "eps-curve.svg"
out.write_text("\n".join(svg))
print("wrote", out, len(series[0][1]), "points per curve")