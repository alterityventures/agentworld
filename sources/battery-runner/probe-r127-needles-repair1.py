"""probe-r127-needles-repair1.py — the D86 live catch, diagnosed: the
needle 'the r124 capture rides the prior-reading side' read 0 because the
parent's docstring line-wraps inside the phrase. Diagnostic: print the
bytes around 'prior-reading side' and re-probe the byte-exact form."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')
SRC = os.path.join(HERE, 'watch-sweep28-r125.py')
src = open(SRC, encoding='utf-8').read()

idx = src.find('prior-reading side')
print("context repr:")
print(repr(src[idx-70:idx+25]))

n = src.count('capture rides the prior-reading side')
print("corrected needle 'capture rides the prior-reading side':", n, '(expect 1)')
assert n == 1, "repair probe RED"
print("NEEDLE REPAIR PROBE GREEN — the probe's needle re-derived from the parent's live bytes (the D86 catch disclosed, zero wrong bytes landed: probes never write)")