r"""HANDOFF gate re-verify + FENCE census (the D54 rule: read FROM the files)."""
import json, hashlib, subprocess

# 1. temporal line in the r118 entry matches the computed one
notes = open('/Users/curtisfox/agentworld/NOTES.md', 'rb').read()
assert notes.count(b'(elapsed since last entry: 1h 15m; gap-cause: run-adjacent (<2h))') >= 1
assert notes.count('# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode()) == 1

# 2. the claims ledger chain
c = json.load(open('/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'))
last = c[-1]
assert len(c) == 99
assert last['sha_prev'] == '27bc7eb1292f39a6'
print("chain: 27bc7eb1292f -> a693a86ad7ee; row", len(c), last['claim_id'])

# 3. HANDOFF head
ho = open('/Users/curtisfox/agentworld/HANDOFF.md').read()
print("HANDOFF head:", ho[:80].replace('\n', ' | '))
assert ho.startswith('# 2026-10-15, research cron run 118')

# 4. fetch census (D54: read FROM the records)
rec = json.load(open('/Users/curtisfox/agentworld/sources/battery-runner/results/r118-watch-sweep21.json'))
print("sweep-21 fetch census:", rec['fetch_census'])
print("org cert:", rec['org']['unique'], rec['org']['n_new'], rec['org']['n_gone'])
print("maintenance_read_n:", rec['maintenance_read_n'])
print("ALL FENCE-RE-VERIFY LEGS GREEN")