"""prefire-sweep22-r119.py — RUN 119: the bytes-first pre-fire gate for
watch-sweep22-r119.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Rev-2 form carried forward (the GATE follows the module; the write-census
leg runs via the registered scope checker). The r119 clone's own disclosed
in-run defect (the em-dash subfamily: two crep needles + two post-needle
probes authored ASCII-hyphen where the parent bytes carry U+2014 — caught
by the D75 gate LIVE twice, repaired at the needles, never the bar) is
leg 11: an em-dash byte-census so the class is machine-visible going
forward.
"""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep22-r119.py")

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
if "watch-sweep22-r119" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 22/16
if re.search(r'"sweep_n": 22', src) and re.search(r'"maintenance_read_n": 16', src):
    print("3. literals OK (22/16)")
else:
    fails.append("literals 22/16 missing")

# 4. output names r119-*
if ("r119-watch-sweep22.json" in src and "r119-headline.json" in src
        and "r118-headline.json" not in src):
    print("4. output names OK (r119-*)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r118 record joins the chain
if 'r118_sw = json.load' in src and 'r118-watch-sweep21.json' in src:
    print("6. r118 chain member OK")
else:
    fails.append("r118 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker
r = subprocess.run([sys.executable,
                    os.path.join(HERE, "check-sweep22-clone-scope-r119.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep21-r118.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep22")]
if others == ["watch-sweep22-r119.py"]:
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

# 11. NEW (the r119 em-dash class): the certificate counters sit on the
# parent's em-dash byte form — count U+2014 in the module and compare to
# the parent's census (any silent normalization would move this count)
parent_src = open(os.path.join(HERE, "watch-sweep21-r118.py")).read()
paren = parent_src.count("\u2014")
child = src.count("\u2014")
# parent had 4 em-dashes in comments/labels the clone touched (2 replaced
# in kind) + 2 in untouched prose; expected delta == 0 (every em-dash
# replaced is re-emitted; every untouched one carried forward)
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