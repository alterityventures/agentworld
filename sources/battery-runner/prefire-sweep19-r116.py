"""prefire-sweep19-r116.py — RUN 116 (rev-2): the bytes-first pre-fire gate
for watch-sweep19-r116.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Rev-2 (disclosed, the r115 rev-2 precedent — the GATE follows the module):
leg 7's rev-1 form flagged the chain LOADS as write-target violations —
wrong-surface (the sweep's prior-reading loads are the registered READ
form; the r115 sweep read six committed records the same way). Rev-2
re-anchors leg 7 on the json.dump WRITE census via the registered
scope-check module (check-sweep19-clone-scope-r116.py, GREEN).
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep19-r116.py")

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
if "watch-sweep19-r116" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 19/13
if re.search(r'"sweep_n": 19', src) and re.search(r'"maintenance_read_n": 13', src):
    print("3. literals OK (19/13)")
else:
    fails.append("literals 19/13 missing")

# 4. output names r116-*
if ("r116-watch-sweep19.json" in src and "r116-headline.json" in src
        and "r115-headline.json" not in src):
    print("4. output names OK (r116-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r115 record joins the chain
if 'r115_sw = json.load' in src and 'r115-watch-sweep18.json' in src:
    print("6. r115 chain member OK")
else:
    fails.append("r115 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep19-clone-scope-r116.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep18-r115.py" in src[:2600]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep19")]
if others == ["watch-sweep19-r116.py"]:
    print("9. module uniqueness OK")
else:
    fails.append(f"module uniqueness: {others}")

if fails:
    print("PREFIRE GATE RED:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("PREFIRE GATE GREEN — 9/9 legs")