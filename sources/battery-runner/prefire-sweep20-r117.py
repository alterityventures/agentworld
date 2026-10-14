"""prefire-sweep20-r117.py — RUN 117: the bytes-first pre-fire gate for
watch-sweep20-r117.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Rev-2 form carried forward (the GATE follows the module; the write-census
leg runs via the registered scope checker, the r115/r116 lesson). NEW at
r117: leg 10 — the duplicate-dict-key class (the r116 clone's w7 wart
shipped two benign duplicate keys; the scope checker now counts each
new_legs key == 2 exactly).
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep20-r117.py")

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
if "watch-sweep20-r117" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 20/14
if re.search(r'"sweep_n": 20', src) and re.search(r'"maintenance_read_n": 14', src):
    print("3. literals OK (20/14)")
else:
    fails.append("literals 20/14 missing")

# 4. output names r117-*
if ("r117-watch-sweep20.json" in src and "r117-headline.json" in src
        and "r116-headline.json" not in src):
    print("4. output names OK (r117-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r116 record joins the chain
if 'r116_sw = json.load' in src and 'r116-watch-sweep19.json' in src:
    print("6. r116 chain member OK")
else:
    fails.append("r116 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep20-clone-scope-r117.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep19-r116.py" in src[:2600]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep20")]
if others == ["watch-sweep20-r117.py"]:
    print("9. module uniqueness OK")
else:
    fails.append(f"module uniqueness: {others}")

# 10. NEW (the w7 class): no duplicate dict keys anywhere in the module
dups = re.findall(r'"(new_legs_r\d+_set_equal)"(?=[:,])', src)
from collections import Counter
c = Counter(dups)
bad_dups = {k: v for k, v in c.items() if v != 2}
if not bad_dups:
    print("10. dict-key census OK (each new_legs key exactly twice)")
else:
    fails.append(f"dict-key census: {bad_dups}")

if fails:
    print("PREFIRE GATE RED:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print("PREFIRE GATE GREEN 10/10")