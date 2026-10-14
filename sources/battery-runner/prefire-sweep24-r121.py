"""prefire-sweep24-r121.py — RUN 122: the bytes-first pre-fire gate for
watch-sweep24-r121.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

The em-dash census leg 11 held at authoring this run AFTER a live catch +
in-run repair (the cloned template dropped one U+2014 in its wholesale
docstring; caught at the census, repaired in the AUTHORING SOURCE, the
child re-derived once, parent 11 == child 11). The whitespace rule
(r121's registration) rode every needle: the clone's two live catches
(the remembered r118-terminated needle forms, re-derived from read bytes)
were caught by the counted-replace asserts at count 0 BEFORE any write.
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep24-r121.py")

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
if "watch-sweep24-r121" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 24/18
if re.search(r'"sweep_n": 24', src) and re.search(r'"maintenance_read_n": 18', src):
    print("3. literals OK (24/18)")
else:
    fails.append("literals 24/18 missing")

# 4. output names r121-*
if ("r121-watch-sweep24.json" in src and "r121-headline.json" in src
        and "r120-headline.json" not in src):
    print("4. output names OK (r121-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r120 record joins the chain
if 'r120_sw = json.load' in src and 'r120-watch-sweep23.json' in src:
    print("6. r120 chain member OK")
else:
    fails.append("r120 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep24-clone-scope-r121.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep23-r120.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep24")]
if others == ["watch-sweep24-r121.py"]:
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
# parent - the leg that caught its author LIVE this run, repaired before
# the fire)
parent_src = open(os.path.join(HERE, "watch-sweep23-r120.py")).read()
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