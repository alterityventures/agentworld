import json

# the r118 ENTRY was inserted; read its own block's start to see which form
# "r117 heading intact" needle needs. The lint's checks list used
# b'... AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ' — in a bytes literal,
# \u2014 is NOT decoded; it stays literal '\u2014'. The counts printed:
# lint needle count 0 (literal form) — the fix: use the decoded form.
d = open('/Users/curtisfox/agentworld/NOTES.md','rb').read()
decoded = '\u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode()
print("decoded em-dash needle count:", d.count(decoded))
lit = b'\u2014 THE\n# BUS-SOURCE MECHANISM READ' if False else ('\\u2014 THE\\n# BUS-SOURCE MECHANISM READ').encode()
print("lint's own bytes-literal form count:", d.count(lit))
print("they are the same bytes?", decoded == lit)