"""probe-lint-needles3.py — the byte-escape class: a b'...\\u2014...' pattern in a
bytes literal searches for the LITERAL 6 chars backslash-u-2-0-1-4, not the
em dash. Confirm and print both forms' counts."""
H = '/Users/curtisfox/agentworld/NOTES.md'
d = open(H, 'rb').read()
lit = b'\\u2014'   # literal backslash-u-2014
print("literal-escape count in file:", d.count(lit))
needle_lit = b'# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \\u2014 THE\\n# BUS-SOURCE MECHANISM READ'
print("lint needle (literal escape) count:", d.count(needle_lit))
# and the escaped backslash-n is also literal!
print("literal backslash-n inside needle:", needle_lit.count(b'\\\\n'))