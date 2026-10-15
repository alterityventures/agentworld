"""fix-r127-linkesc.py — the stage-abort repair: the r127 clone's
Link-header assert line carries U+005C x3 before each quote where the
r126 parent carries U+005C x1 (the paste-from-render class, caught at
stage level, zero bytes written). Byte-surgical counted replace on the
AUTHORING SOURCE (the r122 lesson: fix the template), then re-compare
against the r126 line byte-exactly."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')
P = os.path.join(HERE, 'clone-sweep29-r126.py')
bad = b'\x5c\x5c\x5c"'   # three backslashes + quote
good = b'\x5c"'          # one backslash + quote
data = open(P, 'rb').read()
n = data.count(bad)
print("triple-escape occurrences:", n, "(expect 2)")
assert n == 2, "unexpected escape census - ABORT"
fixed = data.replace(bad, good)
assert fixed.count(bad) == 0
open(P, 'wb').write(fixed)


def get_line(path, marker):
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        if marker in line:
            return i, line.rstrip('\n')
    return None, None


i126, l126 = get_line(os.path.join(HERE, 'clone-sweep28-r125.py'),
                      'Link-header needle missing')
i127, l127 = get_line(os.path.join(HERE, 'clone-sweep29-r126.py'),
                      'Link-header needle missing')
print("r126 line:", repr(l126))
print("r127 line:", repr(l127))
print("byte-identical:", l126 == l127)
assert l126 == l127, "lines still differ - ABORT"
import py_compile
py_compile.compile(P, doraise=True)
print("FIX GREEN — the r127 clone's Link line now byte-identical to the "
      "r126 parent's (the authored-source repair, the D82-source rule)")