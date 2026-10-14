"""prefire-sweep23-r120.py — RUN 120: the bytes-first pre-fire gate for
watch-sweep23-r120.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

The r120 clone's disclosed in-run defect (the whitespace-drift form of the
em-dash subfamily: needles re-typed from memory acquired trailing spaces
and re-ordered transforms; caught by the D75 gate LIVE x4-5 during
authoring, repaired at the needles, never the bar) rides the gate's
docstring. Leg 11 carries forward: the em-dash byte census (expected
delta 0 vs the parent).
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep23-r120.py")

fails = []

# 1. compile
try:
    py_compile.compile(MOD, doraise=True)
    print("1. compile OK")
except Exception as e:
    fails.append(f"compile: {e}")

with open(MOD) as f:
    src = f.read()

# 2. own-name needle
if "watch-sweep23-r120" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 23/17
if re.search(r'"sweep_n": 23', src) and re.search(r'"maintenance_read_n": 17', src):
    print("3. literals OK (23/17)")
else:
    fails.append("literals 23/17 missing")

# 4. output names r120-*
if ("r120-watch-sweep23.json" in src and "r120-headline.json" in src
        and "r119-headline.json" not in src):
    print("4. output names OK (r120-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r119 record joins the chain
if 'r119_sw = json.load' in src and 'r119-watch-sweep22.json' in src:
    print("6. r119 chain member OK")
else:
    fails.append("r119 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep23-clone-scope-r120.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep22-r119.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep23")]
if others == ["watch-sweep23-r120.py"]:
    print("9. module uniqueness OK")
else:
    fails.append(f"module uniqueness: {others}")

# 10. (the w7 class): no duplicate dict keys anywhere in the module
dups = re.findall(r'"(new_legs_r\d+_set_equal)"(?=[:,])', src)
from collections import Counter
c = Counter(dups)
bad_dups = {k: v for k, v in c.items() if v != 2}
if not bad_dups:
    print("10. dict-key census OK (each new_legs key exactly twice)")
else:
    fails.append(f"dict-key census: {bad_dups}")

# 11. the em-dash byte census carried forward (the r120 class: expected
# delta 0 vs the parent — every replaced em-dash re-emitted, every
# untouched one carried)
parent_src = open(os.path.join(HERE, "watch-sweep22-r119.py")).read()
paren = parent_src.count("\u2014")
child = src.count("\u2014")
if child == paren:
    print(f"11. em-dash census OK (parent {paren} == child {child})")
else:
    fails.append(f"em-dash census: parent {paren} != child {child}")

if fails:
    print("PREFIRE GATE RED:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("PREFIRE GATE GREEN 11/11")