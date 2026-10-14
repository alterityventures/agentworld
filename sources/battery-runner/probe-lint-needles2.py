"""probe-lint-needles2.py — pin down which alternate spelling the lint used."""
H = '/Users/curtisfox/agentworld/NOTES.md'
d = open(H, 'rb').read()
# the r117 heading block's r118-side prelude has TWO temporal lines now?
# count the exact needle variants:
a = '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode()
b = 'THE\n# BUS-SOURCE MECHANISM READ'.encode()
print("a count:", d.count(a))
print("b count:", d.count(b))
# where does the OTHER 'THE\n# BUS-SOURCE' live?
i = d.find(b)
while i != -1 and d.count(b) > 1:
    print("at", i, repr(d[i-120:i+40]))
    i = d.find(b, i+1)