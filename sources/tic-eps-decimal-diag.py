#!/usr/bin/env python3
"""Run #7 diagnostic — WHERE does the extreme-r Richardson artifact live?

Symptom: at (a1=4, a2=400, c=1, s1=1, s2 in {1,2}) the lagged-MI numerics
(tic-pa-ou-ledger.numeric_mi_family) give dI/dh ~ 3.4% BELOW the closed law
ell = a1*rho0^2/(1-rho0^2) (machine-verified against the kron-solved
covariance to 5.8e-15). The deficit persists across h in [2.5e-6, 5e-6] and
across +/- directions. Float-arithmetic re-derivations keep saying the route
is exact, so: recompute EVERYTHING in Decimal(50) from raw primitives and
diff against the float machinery piece by piece (S12, off(h), C(h), MI(h),
Vp11, slope estimates).

Also: closed-form C(h) from C_cross (verified family) as a THIRD route.

If Decimal-slope == closed ell == kron-sigY but float-MI-slope differs, the
artifact is in the float evaluation; the piecewise diff localizes it.
"""
import math
from decimal import Decimal, getcontext
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
getcontext().prec = 50


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


led = load("led", "tic-pa-ou-ledger.py")


# ------------------------------------------------------------- Decimal core
def D(x):
    return Decimal(str(x)) if not isinstance(x, Decimal) else x


def dec_exp(x):
    return D(x).exp()


def dec_stationary2(a1, a2, c, s1, s2):
    a1, a2, c, s1, s2 = map(D, (a1, a2, c, s1, s2))
    S11 = s1 * s1 / (2 * a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (s2 * s2 + 2 * c * S12) / (2 * a2)
    return S11, S12, S22


def dec_C(a1, a2, c, s1, s2, d):
    """Cov(Y_0, Z_d) EXACT in Decimal, built from primitives
    (same formula as the float closed form, computed at prec 50)."""
    a1, a2, c, s1, s2, d = map(D, (a1, a2, c, s1, s2, d))
    S11, S12, S22 = dec_stationary2(a1, a2, c, s1, s2)
    if abs(a2 - a1) < Decimal("1e-30"):
        return S12 * dec_exp(-a1 * d) + (c * s1 * s1 / (2 * a1)) * d * dec_exp(-a1 * d)
    e1, e2 = dec_exp(-a1 * d), dec_exp(-a2 * d)
    return S12 * e2 + (c * s1 * s1 / (2 * a1)) * (e1 - e2) / (a2 - a1)


def dec_MI(a1, a2, c, s1, s2, d):
    """I(Y_0 ; Z_d) = 0.5*log(1/(1 - rho(d)^2)), rho = C(d)/sqrt(S11 S22)."""
    S11, S12, S22 = dec_stationary2(*map(D, (a1, a2, c, s1, s2)))
    Cd = dec_C(a1, a2, c, s1, s2, d)
    rho2 = Cd * Cd / (S11 * S22)
    one = Decimal(1)
    return (-(one - rho2).ln()) / 2, Cd, rho2


def dec_ell(a1, a2, c, s1, s2):
    S11, S12, S22 = dec_stationary2(*map(D, (a1, a2, c, s1, s2)))
    rho2 = S12 * S12 / (S11 * S22)
    a1 = D(a1)
    return a1 * rho2 / (1 - rho2)


# --------------------------------------------------------------- float side
def float_C(a1, a2, c, s1, s2, d):
    """C(d) the way the float machinery builds it: (S expA(d)^T)_{01}."""
    import numpy as np
    S = led.stationary2(a1, a2, c, s1, s2)
    E = led.expA(a1, a2, c, d)
    return float((S @ E.T)[0, 1])


def float_mi_delta(a1, a2, c, s1, s2, d):
    import numpy as np
    S2 = led.stationary2(a1, a2, c, s1, s2)
    rho0sq = S2[0, 1] ** 2 / (S2[0, 0] * S2[1, 1])
    I_mem = 0.5 * math.log(1.0 / (1.0 - rho0sq))
    return led.numeric_mi_family(a1, a2, c, s1, s2, d) - I_mem


def main():
    import numpy as np
    print("== Decimal(50) vs float: the extreme-r cells ==")
    for (a1, a2, c, s1, s2) in [(4.0, 400.0, 1.0, 1.0, 1.0),
                                (4.0, 400.0, 1.0, 1.0, 2.0),
                                (1.0, 1.0, 1.0, 1.0, 1.0)]:
        ell_d = dec_ell(a1, a2, c, s1, s2)
        ell_f = led.analytic_triplet(a1, a2, c, s1, s2)["ell"]
        print(f"\n({a1},{a2},{c},s1={s1},s2={s2}):")
        print(f"  ell  Decimal {ell_d}")
        print(f"  ell  float   {ell_f:.16e}   rel diff "
              f"{abs(ell_d - D(ell_f))/ell_d:.2e}")
        print(f"  {'d':>12} {'dec dI':>14} {'fl dI':>14} {'rel':>10} "
              f"{'slope_fl/ell':>14} {'slope_dec/ell':>14}")
        for h in (2.4752e-6, 1e-5, 1e-4, 1e-3):
            I_mem_c, _, _ = [x for x in dec_MI(a1, a2, c, s1, s2, Decimal(0))]
            Ipos_d, Cpos_d, _ = dec_MI(a1, a2, c, s1, s2, D(h))
            dI_d = Ipos_d - I_mem_c
            dI_f = float_mi_delta(a1, a2, c, s1, s2, h)
            rel = abs(D(dI_f) - dI_d) / abs(dI_d) if dI_d != 0 else float("nan")
            slope_fl = dI_f / h
            slope_dec = float(dI_d / D(h))
            print(f"  {h:12.4e} {float(dI_d):14.6e} {dI_f:14.6e} "
                  f"{float(rel):10.2e} {slope_fl/ell_f:14.8f} "
                  f"{slope_dec/ell_f:14.8f}")
            # C(d) three ways at this h
            Cd_dec = dec_C(a1, a2, c, s1, s2, D(h))
            Cd_f = float_C(a1, a2, c, s1, s2, h)
            Cd_closed = led.C_cross(a1, a2, c, s1, h)
            S11, S12, S22 = dec_stationary2(*map(D, (a1, a2, c, s1, s2)))
            dC = Cd_dec - S12
            rel_C = abs(D(Cd_f) - Cd_dec) / abs(dC) if dC != 0 else float("nan")
            rel_C2 = abs(D(Cd_closed) - Cd_dec) / abs(dC) if dC != 0 else float("nan")
            print(f"      C(h)-S12 dec {float(dC):.6e} | float rel-off "
                  f"{float(rel_C):.2e} | closed-float rel-off {float(rel_C2):.2e}")

    # where does the float dI go wrong? decompose float MI vs dec MI pieces
    print("\n== decomposition at (4,400,1,1,1), h = 2.4752e-6 ==")
    a1, a2, c, s1, s2 = 4.0, 400.0, 1.0, 1.0, 1.0
    h = 2.4752e-6
    S11d, S12d, S22d = dec_stationary2(*map(D, (a1, a2, c, s1, s2)))
    S11f, S12f, S22f = (float(S11d), float(S12d), float(S22d))
    S2f = led.stationary2(a1, a2, c, s1, s2)
    print(f"  S: dec ({S11d}, {S12d}, {S22d})")
    print(f"  S: fl  ({S2f[0,0]:.16e}, {S2f[0,1]:.16e}, {S2f[1,1]:.16e})")
    print(f"  rel S12 {abs(S2f[0,1]-S12f)/float(S12d):.2e}, "
          f"rel S22 {abs(S2f[1,1]-S22f)/float(S22d):.2e}")
    import numpy as np
    E = led.expA(a1, a2, c, h)
    E00, E10, E11 = float(E[0, 0]), float(E[1, 0]), float(E[1, 1])
    E00d = float(dec_exp(-D(a1) * D(h)))
    E10d = float((dec_exp(-D(a2) * D(h)) - dec_exp(-D(a1) * D(h)))
                 / (D(a1) - D(a2)) * D(c))
    E11d = float(dec_exp(-D(a2) * D(h)))
    print(f"  E: E00 rel {abs(E00-E00d)/E00d:.2e}  E10 rel "
          f"{abs(E10-E10d)/abs(E10d):.2e}  E11 rel {abs(E11-E11d)/E11d:.2e}")
    # G quadrature check: Vp11 vs S22 (both routes)
    Gf = led.G_of(a1, a2, c, s1, s2, h)
    Mf = led.expA(a1, a2, c, h)
    Sf = led.stationary2(a1, a2, c, s1, s2)
    Vp11 = float((Mf @ Sf @ Mf.T + Gf)[1, 1])
    print(f"  Vp11/S22 - 1 (float, should be ~0): {Vp11/S22f - 1:.3e}")
    # G by Decimal quadrature (coarse but exact arithmetic)
    n = 50
    G11 = Decimal(0)
    for i in range(n):
        t = D(h) * D(i) / D(n)
        e1 = dec_exp(-D(a1) * t)
        e2 = dec_exp(-D(a2) * t)
        off = (e2 - e1) / (D(a1) - D(a2)) * D(c)
        G11 += (off * off * D(s1) * D(s1) + e2 * e2 * D(s2) * D(s2)) * (D(h) / D(n))
    print(f"  G11 dec(quad n=50) {G11}; fl {float(Gf[1,1]):.10e}")
    print(f"  G11/S22 dec {float(G11/S22d):.6e}")
    # the MI pieces in Decimal vs float
    Ipos_d, Cd, rho2d = dec_MI(a1, a2, c, s1, s2, D(h))
    Ipos_f = led.numeric_mi_family(a1, a2, c, s1, s2, h)
    rho2f = (float(Cd) ** 2) / (S11f * S22f)
    print(f"  rho2(h): dec {float(rho2d):.16e}  via float-C {rho2f:.16e}")
    print(f"  I(h):    dec {float(Ipos_d):.16e}  fl {Ipos_f:.16e}")

    print("\nDONE (no assertions; this is a measurement probe)")


if __name__ == "__main__":
    main()