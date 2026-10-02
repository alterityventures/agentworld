#!/usr/bin/env python3
"""Run #7 diagnostic: reconcile the S3 eps_law slope vs the exact curve.

The exact-curve probe verified eps_J = a2*K/(beta+K^2) against the kron-trace
route to 2e-15, and its slow slope matched the run-#6 law to <1e-4. But S3 of
tic-ledger-loop-eps.py (run #6's guard for the same law) returned slope_meas
1e-4..3e-4 OFF the law's slope at 20/75 cells. Reconcile: is the defect in
the run-#6 ESTIMATOR (Richardson in log-r extrapolated from r in
[1e-4,4e-4]), not in the law?"""
import json

d6 = json.load(open("tic-ledger-loop-eps-results.json"))
d7 = json.load(open("tic-eps-curve-exact-results.json"))

cells = d6["sections"]["eps_law"]["cells"]


def closed_slope(a1, c, s2):
    u = s2 * s2
    return a1 * a1 * u / (c * c + u * a1 * a1)


off = []
for cl in cells:
    slope_pred = closed_slope(cl["a1"], cl["c"], cl["s2"])
    d_pred = abs(cl["slope_meas"] - slope_pred) / slope_pred
    if d_pred > 1e-4:
        off.append((cl["a1"], cl["c"], cl["s2"], cl["slope_meas"],
                    slope_pred, d_pred, cl["curvature"]))

print(f"run-#6 S3 cells off the law beyond 1e-4: {len(off)} / {len(cells)}")
for row in sorted(off, key=lambda x: -x[5])[:15]:
    print(f"  a1={row[0]:<5} c={row[1]:<5} s2={row[2]}: meas {row[3]:.8f} "
          f"law {row[4]:.8f} rel {row[5]:.2e} curvature-recorded {row[6]:.3f}")

# exact-curve probe at the same parameter points: the TRUE machine slope at
# finite r vs the law. Take the worst run-#6 cells and compute the exact
# normalized slope (1/eps * d eps/dr) from the closed curve.
def epsJ_closed(a1, a2, c, s2):
    K = a1 + a2
    b = c * c / (s2 * s2)
    return a2 * K / (b + K * K)


print("\nexact normalized slope (1/eps)(deps/dr) at r=1e-4 for the worst cells:")
mx = 0.0
for row in off[:15]:
    a1, c, s2r = row[0], row[1], row[2]
    r = 1e-4
    a2 = a1 * r
    K = a1 + a2
    b = c * c / (s2r * s2r)
    # (1/eps)deps/dr from the closed curve:
    # eps = a2*K/(b+K^2); log-derivative = 1/r + 1/(1+r) - 2*a2*(b+K^2)^-1*K... use chain:
    d = 1.0 / r + 1.0 / (1.0 + r) - (2.0 * a2 * (b + K * K)) / (K * (b + K * K) ** 2) * 0
    # do it cleanly by finite difference of the closed curve (analytic, no noise)
    e1 = epsJ_closed(a1, a2, c, s2r)
    e2 = epsJ_closed(a1, a2 * (1.0 + 1e-7), c, s2r)
    norm = (e2 - e1) / (1e-7 * e1)
    mx = max(mx, abs(norm - 1.0))
    print(f"  a1={a1:<5} c={c:<5} s2={s2r}: normalized slope {norm:.8f} "
          f"(1 means pure r-linear; law predicts 1+O(r))")
print(f"\nmax deviation of normalized slope from 1 at r=1e-4: {mx:.2e}")

print("\nExact-curve probe status:", d7["status"])
print("Exact-curve grid worst |epsJ_mach - closed|:",
      d7["sections"]["grid_worst"]["epsJ"])