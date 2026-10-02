#!/usr/bin/env python3
"""Figure: window-response of a chained relaxation spectrum.
rho_13(d) for three rate triples (+ 2-node baseline), corner markers.
Hand-rolled SVG (no matplotlib on this box), same style as
variance-fingerprint.svg. Output: sources/figures/chain-hump.svg
"""
import math
import importlib.util
from pathlib import Path

def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, fname)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

SRCS = Path(__file__).resolve().parent.parent   # sources/
t3 = load("t3", str(SRCS / "tic-ou-three-node.py"))

W, H = 900, 560
ML, MR, MT, MB = 60, 30, 30, 60
PW, PH = W-ML-MR, H-MT-MB
XMAX = 8.0          # a1*delta axis
YMIN, YMAX = -0.010, 0.045

def px(x): return ML + (x/XMAX)*PW
def py(y): return MT + (1.0 - (y-YMIN)/(YMAX-YMIN))*PH

series = [
    # (label, color, kind, params)
    ("3-node rates (1, 2, 4)", "#1a6fb5", "3", (1,2,4,1,1)),
    ("3-node rates (1, 0.5, 2)", "#c22a54", "3", (1,0.5,2,1,1)),
    ("3-node rates (2, 1, 4)", "#3d8f3d", "3", (2,1,4,1,1)),
    ("2-node rates (1, 2)", "#888888", "2", (1,2)),
]

def rho2_3(d, p):
    a1,a2,a3,c2,c3 = p
    return t3.rho_sq_closed(a1,a2,a3,c2,c3,1,1,1,d)

def rho_3(d, p):
    a1,a2,a3,c2,c3 = p
    S = t3.stationary3(a1,a2,a3,c2,c3,1,1,1)
    C = t3.cov_Y0_Wd(a1,a2,a3,c2,c3,1,1,1,d)
    return C/math.sqrt(S[0,0]*S[2,2])

# 2-node rho via family-check module
fam = load("fam", str(SRCS / "tic-ou-family-check.py"))
def rho2_2(d, p):
    a1,a2 = p
    S11 = 1.0/(2*a1)
    S22 = (fam.C_cross(a1,a2,1.0,1.0,1e-12)+0.5)/a2
    return fam.C_cross(a1,a2,1.0,1.0,d)**2/(S11*S22)
def rho_2v(d, p):
    a1,a2 = p
    S11 = 1.0/(2*a1)
    S22 = (fam.C_cross(a1,a2,1.0,1.0,1e-12)+0.5)/a2
    return fam.C_cross(a1,a2,1.0,1.0,d)/math.sqrt(S11*S22)

els = []
# frame + gridlines
for y in [0.0, 0.01, 0.02, 0.03, 0.04]:
    els.append(f'<line x1="{ML}" y1="{py(y):.1f}" x2="{W-MR}" y2="{py(y):.1f}" stroke="#e2e2e2" stroke-width="1"/>')
    els.append(f'<text x="{ML-8}" y="{py(y)+4:.1f}" font-size="12" text-anchor="end" fill="#555">{y:.2f}</text>')
for x in range(0, 9):
    els.append(f'<line x1="{px(x):.1f}" y1="{MT}" x2="{px(x):.1f}" y2="{H-MB}" stroke="#e9e9e9" stroke-width="1"/>')
    els.append(f'<text x="{px(x):.1f}" y="{H-MB+18}" font-size="12" text-anchor="middle" fill="#555">{x}</text>')
els.append(f'<line x1="{ML}" y1="{py(0):.1f}" x2="{W-MR}" y2="{py(0):.1f}" stroke="#333" stroke-width="1.4"/>')
els.append(f'<line x1="{ML}" y1="{MT}" x2="{ML}" y2="{H-MB}" stroke="#333" stroke-width="1.4"/>')
els.append(f'<text x="{W-MR}" y="{H-MB+34}" font-size="13" text-anchor="end" fill="#333">a&#8321;&#183;&#916;</text>')
els.append(f'<text x="{ML-40}" y="{MT+8}" font-size="13" fill="#333">&#961;(&#916;)</text>')

for label, color, kind, p in series:
    n = 400
    pts = []
    for i in range(n+1):
        x = XMAX*i/n
        d = x/ (p[0] if kind=="3" else p[0])
        r = rho_3(d, p) if kind=="3" else rho_2v(d, p)
        pts.append((x, r))
    path = " ".join(f"{px(x):.1f},{py(max(YMIN,min(YMAX,r))):.1f}" for x,r in pts)
    els.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2.2"/>')
    # half-MI corner marker: rho^2 = 1 - sqrt(1-rho0^2)
    if kind == "3":
        a1,a2,a3,c2,c3 = p
        S = t3.stationary3(a1,a2,a3,c2,c3,1,1,1)
        r0sq = S[0,2]**2/(S[0,0]*S[2,2])
        Dh = t3.corner3(a1,a2,a3,c2,c3,1,1,1,0.5)
    else:
        a1,a2 = p
        S11 = 1.0/(2*a1)
        S22 = (fam.C_cross(a1,a2,1.0,1.0,1e-12)+0.5)/a2
        r0sq = fam.C_cross(a1,a2,1.0,1.0,0.0)**2/(S11*S22)
        import numpy as np
        Dh = t3.corner2_standalone(a1,a2,1.0,0.5)
    xm = a1*Dh
    if xm <= XMAX:
        els.append(f'<circle cx="{px(xm):.1f}" cy="{py(0):.1f}" r="4.5" fill="{color}"/>')
        r_at = rho_3(Dh,p) if kind=="3" else rho_2v(Dh,p)
        els.append(f'<circle cx="{px(xm):.1f}" cy="{py(r_at):.1f}" r="4.5" fill="{color}" stroke="#fff" stroke-width="1"/>')

# legend
lx = ML+14
for i,(label, color, kind, p) in enumerate(series):
    y = MT+22+i*20
    els.append(f'<line x1="{lx}" y1="{y}" x2="{lx+30}" y2="{y}" stroke="{color}" stroke-width="3"/>')
    els.append(f'<text x="{lx+40}" y="{y+4}" font-size="13" fill="#333">{label}</text>')

title = "Chain window response: signed mode superposition, single hump, corner NOT at a single scale"
els.append(f'<text x="{ML}" y="{MT-10}" font-size="15" fill="#111">{title}</text>')
sub = "dots on axis: half-MI corners (probe-5 convention, kappa = 1 - sqrt(1 - rho0^2))"
els.append(f'<text x="{ML}" y="{H-14}" font-size="12" fill="#777">{sub}</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
       f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="white"/>'
       + "".join(els) + "</svg>")
out = Path(__file__).with_name("chain-hump.svg")
out.write_text(svg)
print("saved", out, len(svg), "bytes")