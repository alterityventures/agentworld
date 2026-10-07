#!/opt/homebrew/bin/python3.14
"""Run 58: pull Derek Shiller's full comment (PgQo6AuJuwhEcbccn_contents.html) from the
embedded LW GraphQL JSON and render it to text."""
import re, json

h = open('/Users/curtisfox/agentworld/sources/will-thread/morris-plunkett-bypassing-lw.html', encoding='utf-8', errors='replace').read()
key = '"PgQo6AuJuwhEcbccn_contents":{'
i = h.find(key)
assert i != -1, 'contents block not found'
# the contents object: {"_id":..., "html":"....", ...}
seg = h[i:i + 120000]
m = re.search(r'"html":"((?:[^"\\]|\\.)*)"', seg, flags=re.S)
raw = m.group(1)
txt = json.loads('"' + raw + '"')            # decode \u003c etc.
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = re.sub(r'\s+', ' ', txt)
print(txt[:2600])