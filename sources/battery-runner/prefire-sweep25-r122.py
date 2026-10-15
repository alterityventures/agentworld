#!/usr/bin/env python3
"""prefire-sweep25-r122.py — RUN 123: the bytes-first pre-fire gate for
watch-sweep25-r122.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Legs: (1) py_compile; (2) own-name; (3) literals 25/19; (4) output names
r122-*; (5) pagination mechanism; (6) the r121 chain member joins;
(7) the write-scope census (via the scoped checker, the r122 rev-2 form);
(8) clone-source named in the docstring; (9) module uniqueness;
(10) the w7 duplicate-dict-key census; (11) the em-dash byte census,
expected delta 0 vs the parent (the r120 leg, held at its ninth
ordinary use).
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep25-r122.py")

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
if "watch-sweep25-r122" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 25/19
if re.search(r'"sweep_n": 25', src) and re.search(r'"maintenance_read_n": 19', src):
    print("3. literals OK (25/19)")
else:
    fails.append("literals 25/19 missing")

# 4. output names r122-*
if ("r122-watch-sweep25.json" in src and "r122-headline.json" in src
        and "r121-headline.json" not in src):
    print("4. output names OK (r122-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r121 record joins the chain
if 'r121_sw = json.load' in src and 'r121-watch-sweep24.json' in src:
    print("6. r121 chain member OK")
else:
    fails.append("r121 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep25-clone-scope-r122.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep24-r121.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep25")]
if others == ["watch-sweep25-r122.py"]:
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

# 11. the em-dash byte census carried forward (expected delta 0 vs the
# parent - the leg that caught its author LIVE in the r120/r122 runs)
parent_src = open(os.path.join(HERE, "watch-sweep24-r121.py")).read()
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