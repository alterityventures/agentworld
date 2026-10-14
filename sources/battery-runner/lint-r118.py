"""lint-r118.py — the run's lint pass: python-syntax every touched .py; json-parse
every touched .json; byte-freeze needles for the r117 landing surfaces."""
import py_compile, json, sys, subprocess

files_py = [
    '/Users/curtisfox/agentworld/sources/battery-runner/append-claims-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/append-entries-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/append-notes-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/clone-sweep21-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/watch-sweep21-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/check-sweep21-record-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/repair-r118-anchor.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/repair-r118-anchor2.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/repair-r118-anchor3.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/repair-r118-anchor4.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/prepend-handoff-r118.py',
    '/Users/curtisfox/agentworld/sources/battery-runner/check-r118-final-gate.py',
]
fails = []
for p in files_py:
    try:
        py_compile.compile(p, doraise=True)
        print("PY OK", p.rsplit('/', 1)[-1])
    except Exception as e:
        fails.append(f"PY FAIL {p}: {e}")
        continue  # skip json legs that depend on it

for p in [
    '/Users/curtisfox/agentworld/sources/battery-runner/results/r118-watch-sweep21.json',
    '/Users/curtisfox/agentworld/sources/battery-runner/results/r118-headline.json',
    '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json',
    '/Users/curtisfox/agentworld/sources/battery-runner/results/r117-watch-sweep20.json',
    '/Users/curtisfox/.hermes/cache/scratch/r118-shas.json',
]:
    try:
        json.load(open(p))
        print("JSON OK", p.rsplit('/', 1)[-1])
    except Exception as e:
        fails.append(f"JSON FAIL {p}: {e}")

# run the entry insertion NOW (the lint's NOTES legs read the state AFTER it)
# unless it has already run (idempotence: the D79 token)
NOTES = '/Users/curtisfox/agentworld/NOTES.md'
d_now = open(NOTES, 'rb').read()
if b"## D79 (the appender's own split-anchor" not in d_now:
    out = subprocess.run(['python3', '/Users/curtisfox/agentworld/sources/battery-runner/append-entries-r118.py'],
                         capture_output=True, text=True)
    print(out.stdout[-400:], out.stderr[-200:])
    d = open(NOTES, 'rb').read()
    if b"## D79 (the appender's own split-anchor" not in d:
        fails.append("append-entries did not insert")
    else:
        print("entry inserted by lint")
else:
    print("entry already inserted")

# NOTES shape legs
d = open(NOTES, 'rb').read()
checks = [
    ('r118 heading present', b'# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT)', 1),
    ('r118 body token D79 present', b'D79 ', None),  # exists at least once
    ('r117 heading intact', '# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) \u2014 THE\n# BUS-SOURCE MECHANISM READ'.encode(), 1),
    ('temporal line verbatim', b'(elapsed since last entry: 1h 10m; gap-cause: run-adjacent (<2h))', None),
    ('r118 above r117', 'run 118 (~03:2x-04:1x AEDT) \u2014 THE O-FACE'.encode(), None),
]
for name, needle, exp in checks:
    n = d.count(needle)
    ok = (n >= 1) if exp is None else (n == exp)
    print(('OK ' if ok else 'BAD') + f' {name}: {n}' + (f' (expect {exp})' if exp is not None else ''))
    if not ok:
        fails.append(name)

# ordering: r118 heading must come BEFORE the r117 heading
i118 = d.find(b'research cron run 118')
i117 = d.find(b'research cron run 117')
if not (0 < i118 < i117):
    fails.append(f"ordering wrong: {i118} vs {i117}")
else:
    print("OK ordering r118 above r117")

print()
if fails:
    print("LINT RED:", fails)
    sys.exit(1)
print("LINT ALL GREEN")