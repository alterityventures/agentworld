"""prefire-sweep27-r124.py — RUN 125: the bytes-first pre-fire gate for
watch-sweep27-r124.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Legs: (1) py_compile; (2) own-name; (3) literals 27/21; (4) output names
r124-*; (5) pagination mechanism; (6) the r123 chain member joins;
(7) the write-scope census (via the scoped checker, the r124 rev-2 form,
CARRying the D84 live with-open write census); (8) clone-source named in
the docstring; (9) module uniqueness; (10) the w7 duplicate-dict-key
census; (11) the em-dash byte census, expected delta 0 vs the parent
(the r120 leg, held at its eleventh ordinary use)."""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep27-r124.py")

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
if "watch-sweep27-r124" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 27/21 + write targets certified at the with-open form
if re.search(r'"sweep_n": 27', src) and re.search(r'"maintenance_read_n": 21', src):
    print("3. literals OK (27/21)")
else:
    fails.append("literals 27/21 missing")
with_open_names = re.findall(
    r'open\(os\.path\.join\(RESULTS, "(r\d+[^"]+)"\), "w"\)', src)
print("   with-open write targets:", with_open_names)
if sorted(with_open_names) == ["r124-headline.json",
                               "r124-watch-sweep27.json"]:
    print("   write census OK (the D84 live form: two r124-* writes)")
else:
    fails.append(f"with-open write census: {with_open_names}")

# 4. output names r124-*
if ("r124-watch-sweep27.json" in src and "r124-headline.json" in src
        and '"r123-headline.json"' not in src
        and src.count('"r123-watch-sweep26.json"') == 1
        and 'r123-watch-sweep26.json")))\n' in src):
    print("4. output names OK (r124-*; the r123 name rides ONLY as the "
          "chain read)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and "'rel=\"next\"'" in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r123 record joins the chain
if ('r123_sw = json.load' in src
        and '"r123-watch-sweep26.json"' in src
        and 'epoch_r123 = r123_sw' in src
        and 'thd_r123 = r123_sw' in src):
    print("6. r123 chain member OK")
else:
    fails.append("r123 chain member missing")

# 7. (rev-2 form) the WRITE census via the scoped checker (the D84 live
# with-open leg carried — the checker's own assertion now fires)
r = subprocess.run([sys.executable,
                    os.path.join(HERE,
                                 "check-sweep27-clone-scope-r124.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form "
          "+ D84 live leg)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep26-r123.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep27")]
if others == ["watch-sweep27-r124.py"]:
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
parent_src = open(os.path.join(HERE, "watch-sweep26-r123.py")).read()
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