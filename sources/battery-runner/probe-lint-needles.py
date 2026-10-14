"""probe-lint-needles.py — why the lint's r117-intact needle fails while the
heading is visibly intact. Byte-level probe of the exact needle string."""
H = '/Users/curtisfox/agentworld/NOTES.md'
d = open(H, 'rb').read()
needle = '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode()
print("needle count:", d.count(needle))
# The heading's line-2 begins AFTER '— THE\n' followed by '# BUS-SOURCE MECHANISM READ'.
i = d.find('run 117 (~01:4x-02:5x AEDT)'.encode())
seg = d[i:i+240]
print(repr(seg))
# compare: the em dash + separator forms
print("has 'THE\\n# BUS-SOURCE':", b'THE\n# BUS-SOURCE' in d)
print("has '\u2014 THE\\n# BUS-SOURCE':", '\u2014 THE\n# BUS-SOURCE'.encode() in d)