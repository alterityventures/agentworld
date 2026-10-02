#!/usr/bin/env python3
"""Loop addendum 2: (i) the onset-invariant death mechanism, verified:
     (A S)_13 = -a1 S13 + c4 S33   (back-path contamination)
   => rho'(0)/rho0 = [(AS)_13/S13] = -a1 + c4 S33/S13.
   Chain (c4=0): exactly -a1 (the logged invariant, sign convention:
   onset = +a1 on the rising hump because rho13(0)=0 there; for the
   LOOP rho13(0) = rho0 > 0, so the invariant was never the same object).
   (ii) equal-coupling onset from the verified closed form.
   (iii) figure: loop rho13(d) vs chain (c4=0) — the synthesized
   frequency riding the decay, + corner-vs-(a-c) divergence plot data.
"""
import math
import numpy as np
from pathlib import Path
import importlib.util

def load(name, fname):
    spec = importlib.util.spec_from_file_location(
        name, str(Path(__file__).with_name(fname)))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

tl = load("tl", "tic-ou-loop.py")
t3 = load("t3", "tic-ou-three-node.py")

ok = True

print("== (i) onset = (SA^T)_13/S13 = c3*S12/S13 - a3  [corrected this run] ==")
print("   (first pass used (AS)_13 = -a1*S13 + c4*S33 -- a TRUE identity, but")
print("   the covariance derivative is (S A^T)_13, not (A S)_13; conflated.)")
print("   chain c4=0: Lyapunov (1,3) gives S13 = c3*S12/(a1+a3) => onset = a1 EXACTLY")
print("   equal-coupling loop: S12 = S13 = beta => onset = c - a (always < 0 stable)")
worst = 0.0
for (a1, a2, a3, c2, c3, c4) in [(1.0, 2.0, 4.0, 1.0, 1.0, 2.0),
                                  (1.0, 0.5, 2.0, 0.5, 2.0, 0.5),
                                  (2.0, 1.0, 0.5, 1.0, 1.0, 0.5),
                                  (1.0, 1.0, 1.0, 1.0, 1.0, 0.5)]:
    A = tl.loop_A(a1, a2, a3, c2, c3, c4)
    S = tl.stationary_kron(A, np.eye(3))
    # the true identity about A S (verified, kept as a check of A's structure)
    lhs = float((A @ S)[0, 2])
    rhs = -a1 * S[0, 2] + c4 * S[2, 2]
    err = abs(lhs - rhs) / max(abs(lhs), 1e-12)
    worst = max(worst, err)
    # the ONSET: derivative of Cov(Y0,W_d) at 0 is (S A^T)_13
    onset_pred = c3 * S[0, 1] / S[0, 2] - a3
    onset_meas = float((S @ A.T)[0, 2] / S[0, 2])
    print(f"  (a={a1},{a2},{a3} c={c2},{c3},{c4}): (AS)_13 identity err {err:.1e}; "
          f"onset pred {onset_pred:+.4f} vs meas {onset_meas:+.4f}")
    ok &= err < 1e-10
    ok &= abs(onset_pred - onset_meas) < 1e-9
# chain limit: c4 -> 0 must give onset = a1 (the logged invariant)
for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0), (2.0, 1.0, 0.5, 1.0, 1.0)]:
    A = tl.loop_A(a1, a2, a3, c2, c3, 1e-12)
    S = tl.stationary_kron(A, np.eye(3))
    onset = float((S @ A.T)[0, 2] / S[0, 2])
    print(f"  chain limit (a={a1},{a2},{a3}): onset {onset:+.6f} vs a1 {a1}")
    ok &= abs(onset - a1) < 1e-6
print(f"  (AS)_13 identity worst rel err {worst:.2e}")

print("\n== (ii) equal-coupling onset from closed form vs machinery ==")
a = 1.0
for c in [0.2, 0.5, 0.8, 0.95]:
    A = tl.loop_A(a, a, a, c, c, c)
    S = tl.stationary_kron(A, np.eye(3))
    q = c / (2.0 * a - c)
    nu = math.sqrt(3.0) / 2.0 * c
    # closed form derivative at d=0:
    # rho(d) = s e^{-(a-c)d} + p e^{-(a+c/2)d} cos(nu d + 2pi/3),
    # s = (1+2q)/3, p = (2/3)(1-q)
    s = (1 + 2 * q) / 3.0
    p = (2.0 / 3.0) * (1 - q)
    r0 = q
    rprime0 = (-s * (a - c) + p * (-(a + c / 2.0) * math.cos(2 * math.pi / 3)
                                    - nu * math.sin(2 * math.pi / 3)))
    onset_cl = rprime0 / r0
    onset_mach = float((S @ A.T)[0, 2] / S[0, 2])
    print(f"  c={c}: onset closed {onset_cl:+.6f} vs machinery {onset_mach:+.6f}")
    ok &= abs(onset_cl - onset_mach) < 1e-9

print("\n== (iii) figure data: loop rho13 vs chain; corner vs (a-c) ==")
# loop at a=1, c=0.8: rho13(d) with the synthesized oscillation
A = tl.loop_A(1.0, 1.0, 1.0, 0.8, 0.8, 0.8)
S = tl.stationary_kron(A, np.eye(3))
ds = np.geomspace(0.01, 30.0, 400)
r_loop = np.array([tl.rho_loop(A, S, float(d)) for d in ds])
# chain contrast: same rates, c4=0 -> Y->Z->W chain
Ac = tl.loop_A(1.0, 1.0, 1.0, 0.8, 0.8, 0.0)
Sc = tl.stationary_kron(Ac, np.eye(3))
r_chain = np.array([tl.rho_loop(Ac, Sc, float(d)) for d in ds])

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

W, H = 720, 400
L, R, T, B = 60, 20, 24, 42
x_max, y_min, y_max = 30.0, -0.25, 1.0
def X(v): return L + (v / x_max) * (W - L - R)
def Y(v): return T + (y_max - v) / (y_max - y_min) * (H - T - B)

parts = []
parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif">')
parts.append(f'<rect width="{W}" height="{H}" fill="white"/>')
# axes
parts.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{W-R}" y2="{Y(0):.1f}" stroke="#888"/>')
for gy in [1.0, 0.5, -0.25]:
    parts.append(f'<line x1="{L}" y1="{Y(gy):.1f}" x2="{W-R}" y2="{Y(gy):.1f}" '
                 f'stroke="#ddd"/>')
    parts.append(f'<text x="{L-8}" y="{Y(gy)+4:.1f}" text-anchor="end" font-size="11" fill="#444">{gy:g}</text>')
for gx in [5, 10, 15, 20, 25, 30]:
    parts.append(f'<line x1="{X(gx):.1f}" y1="{T}" x2="{X(gx):.1f}" y2="{H-B}" stroke="#ddd"/>')
    parts.append(f'<text x="{X(gx):.1f}" y="{H-B+16}" text-anchor="middle" font-size="11" fill="#444">{gx}</text>')
parts.append(f'<text x="{(L+W-R)/2:.0f}" y="{H-8}" text-anchor="middle" font-size="12" fill="#222">&#916; (window lag)</text>')
parts.append(f'<text x="14" y="{(T+H-B)/2:.0f}" text-anchor="middle" font-size="12" fill="#222" '
             f'transform="rotate(-90 14 {(T+H-B)/2:.0f})">&#961;&#8321;&#8323;(&#916;)</text>')
# zero line label
parts.append(f'<text x="{L-8}" y="{Y(0)+4:.1f}" text-anchor="end" font-size="11" fill="#444">0</text>')
# curves
def polyline(vals, color, dash=""):
    pts = " ".join(f"{X(float(d)):.1f},{Y(float(v)):.1f}" for d, v in zip(ds, vals))
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline fill="none" stroke="{color}" stroke-width="2"{d_attr} points="{pts}"/>'
parts.append(polyline(r_chain, "#4477aa"))
parts.append(polyline(r_loop, "#cc3311"))
# labels
parts.append(f'<text x="{X(11.5):.0f}" y="{Y(0.42):.0f}" font-size="12" fill="#4477aa">chain (c&#8324;=0): &#961;&#8324;e&#8315;&#7488;&#688;</text>')
parts.append(f'<text x="{X(6.5):.0f}" y="{Y(0.88):.0f}" font-size="12" fill="#cc3311">loop (c=0.8): synthesized &#957;=(&#8730;3/2)c</text>')
parts.append(f'<text x="{X(19):.0f}" y="{Y(-0.12):.0f}" font-size="11" fill="#888">window-response goes NEGATIVE &#8594; anti-persistence</text>')
parts.append('<text x="' + str(L) + '" y="' + str(T-6) + '" font-size="13" fill="#222" font-weight="bold">'
             'Equal-coupling loop vs chain (a=1, c=0.8): the feedback synthesizes a frequency no node has</text>')
parts.append('</svg>')
figdir = Path(__file__).with_name("figures")
figdir.mkdir(exist_ok=True)
p = figdir / "loop-frequency.svg"
p.write_text("\n".join(parts))
print(f"  saved {p}")

# corner vs (a-c) data (for the log/table)
print("\ncorner vs gap (a=1, equal coupling): from addendum:")
for c in [0.2, 0.5, 0.8, 0.95]:
    A = tl.loop_A(1.0, 1.0, 1.0, c, c, c)
    S = tl.stationary_kron(A, np.eye(3))
    r0 = S[0, 2] / math.sqrt(S[0, 0] * S[2, 2])
    kap = 1.0 - math.sqrt(1.0 - r0 * r0)
    dmax = min(20000.0, max(80.0, 15.0 / max(1.0 - c, 1e-6)))
    nc, corner = tl.corner_loop(A, S, kap, dmax)
    print(f"  c={c}: corner*(1-c) = {corner*(1-c):.4f}")

print("\nADDENDUM 2:", "ALL CHECKS PASSED" if ok else "FAILED")
raise SystemExit(0 if ok else 1)