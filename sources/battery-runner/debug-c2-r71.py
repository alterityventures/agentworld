#!/usr/bin/env python3
"""Debug the c2-kill truth-table leg: c2_fired(0.30, 0.70, 0.375, 0.75)
= (0.30 >= 0.375-0.05) and (0.70 >= 0.75-0.05) = (0.30>=0.325) and
(0.70>=0.70) = True and True = True. Why False?"""
print(0.30 >= 0.375 - 0.05, 0.70 >= 0.75 - 0.05)
print(0.375 - 0.05)
repr(0.375 - 0.05)
import sys
def c2_fired(r_att, r_amp, s_att, s_amp):
    return bool(r_att >= s_att - 0.05 and r_amp >= s_amp - 0.05)
v = c2_fired(0.30, 0.70, 0.375, 0.75)
print("c2_fired:", v)
print("floats:", 0.30 >= 0.32500000000000001)
# ah: 0.375 - 0.05 in binary float = 0.3250000000000000? check
print(repr(0.375 - 0.05))