import math
print(repr(0.30))
print(repr(0.375 - 0.05))
print(0.30 >= 0.375 - 0.05)
print("exact:", (0.375 - 0.05) == 0.325, "0.30==0.3:", 0.30 == 0.3)
# binary-float: 0.375-0.05 = 0.32499999999999996? use math.isclose check
print("isclose(0.30, 0.325):", math.isclose(0.30, 0.325, rel_tol=0, abs_tol=1e-12))
print("0.3 < 0.325:", 0.3 < 0.325)
# 0.30 in binary is 0.29999999999999998889776975374843...
# so 0.30 >= 0.325 IS FALSE — my truth table picked 0.30 thinking it >= 0.325
# the fixture is wrong, not the boolean: reader 0.30 vs subject 0.375 is a
# 7.5pp gap > 5pp => NOT 'matches'. Fix the fixture to 0.34 (6pp gap<5? no —
# 0.375-0.34=0.035 < 0.05 => within) => fires True.
def c2_fired(r_att, r_amp, s_att, s_amp):
    return bool(r_att >= s_att - 0.05 and r_amp >= s_amp - 0.05)
print("fixture 0.34/0.72:", c2_fired(0.34, 0.72, 0.375, 0.75))