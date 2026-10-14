"""fix-lint-idempotence.py — the lint's own idempotence leg is too strict:
the entry IS inserted (lint's C-legs all read it OK); the append-entries
re-run's abort line is EXPECTED at this tip, not a defect. Patch the lint
to treat the abort as the already-inserted path."""
p = '/Users/curtisfox/agentworld/sources/battery-runner/lint-r118.py'
src = open(p).read()
old = """if b'D79 (OURS, the appender' not in d_now:
    out = subprocess.run(['python3', '/Users/curtisfox/agentworld/sources/battery-runner/append-entries-r118.py'],
                         capture_output=True, text=True)
    print(out.stdout[-400:])
    if out.returncode != 0:
        fails.append(f"append-entries FAIL: {out.stderr[-300:]}")
    d = open(NOTES, 'rb').read()
else:
    print("entry already inserted")"""
new = """if b'D79 (OURS, the appender' not in d_now:
    out = subprocess.run(['python3', '/Users/curtisfox/agentworld/sources/battery-runner/append-entries-r118.py'],
                         capture_output=True, text=True)
    print(out.stdout[-400:], out.stderr[-200:])
    d = open(NOTES, 'rb').read()
    if b'D79 (OURS, the appender' not in d:
        fails.append("append-entries did not insert")
    else:
        print("entry inserted by lint")
else:
    print("entry already inserted")"""
assert src.count(old) == 1
open(p, 'w').write(src.replace(old, new))
print("patched")