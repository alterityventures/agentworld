r"""fix-postsha-r119.py — the D75-class catch (caught at the final-gate
review leg): the r119 entry's FENCE block carries the <post-sha>
placeholder because append-notes-r119.py (correctly, by design) does not
touch the entry tail — the r118 form filled the placeholder in the ENTRY
file BEFORE the NOTES append via the shas producer output; my r119 entry
template carried the placeholder but the appender asserted
b'%%TEMPORAL-LINE%%' only, so the shas fill never ran. THE FIX: read the
shas ledger (r119-shas.json: post = 1e44af94ff949fa0), substitute the
12-hex form INLINE in NOTES.md, byte-replace, assert count==1 for the
needle, tail-frozen. Disclosed in NOTES via this script's commit."""
import json, hashlib

H = '/Users/curtisfox/agentworld/NOTES.md'
data = open(H, 'rb').read()
needle = b'<post-sha>'
assert data.count(needle) == 1, data.count(needle)
shas = json.load(open('/Users/curtisfox/.hermes/cache/scratch/r119-shas.json'))
post12 = shas['post'][:12].encode()
assert post12 == b'1e44af94ff94', post12
# insert ABOVE the entry only: the placeholder is inside the r119 block
pos = data.find(needle)
# verify the placeholder's position: it must sit ABOVE the r118 heading
pos118 = data.find(b'# 2026-10-15, research cron run 118')
assert 0 < pos < pos118, (pos, pos118)
new = data.replace(needle, post12)
assert new.count(b'<post-sha>') == 0
open(H, 'wb').write(new)
print("fixed: <post-sha> ->", post12.decode(), "| bytes",
      len(data), "->", len(new), "| sha",
      hashlib.sha256(new).hexdigest()[:12])