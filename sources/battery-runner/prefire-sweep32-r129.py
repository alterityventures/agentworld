"""prefire-sweep32-r129.py — RUN 131: the bytes-first pre-fire gate for
watch-sweep32-r129.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Legs: (1) py_compile; (2) own-name; (3) literals 32/26; (4) output names
r129-*; (5) pagination mechanism; (6) the r128 chain member joins;
(7) the write-scope census (via the scoped checker, the r126 rev-2 form,
CARRYING the D84 live with-open write census + the print-line leg);
(8) clone-source named in the docstring; (9) module uniqueness; (10) the
w7 duplicate-dict-key census; (11) the em-dash byte census, expected
delta 0 vs the parent (the r120 leg, held at its sixteenth ordinary
use)."""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep32-r129.py")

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
if "watch-sweep32-r129" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 32/26 + write targets certified at the with-open form
if (re.search(r'"sweep_n": 32', src)
        and re.search(r'"maintenance_read_n": 26', src)):
    print("3. literals OK (32/26)")
else:
    fails.append("literals 32/26 missing")
with_open_names = re.findall(
    r'open\(os\.path\.join\(RESULTS, "(r\d+[^"]+)"\), "w"\)', src)
print("   with-open write targets:", with_open_names)
if sorted(with_open_names) == ["r129-headline.json",
                               "r129-watch-sweep32.json"]:
    print("   write census OK (the D84 live form: two r129-* writes)")
else:
    fails.append(f"with-open write census: {with_open_names}")

# 4. output names r129-* + the print-line ghost leg (the D89 class:
# no stale result leaf in any print)
if ("r129-watch-sweep32.json" in src and "r129-headline.json" in src
        and '"r128-headline.json"' not in src
        and src.count('"r128-watch-sweep31.json"') == 1
        and 'r128-watch-sweep31.json")))\n' in src):
    print("4. output names OK (r129-*; the r128 name rides ONLY as the "
          "chain read)")
else:
    fails.append("output names wrong")
if ('results/r127-watch-sweep30.json")' in src
        or 'results/r128-watch-sweep31.json")' in src):
    fails.append("print-line ghost present (the D89 class)")
else:
    print("4b. print-line ghost leg OK (no stale result leaf in any "
          "print)")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and '\'rel="next"\' in link' in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r128 record joins the chain
if ('r128_sw = json.load' in src
        and '"r128-watch-sweep31.json"' in src
        and 'epoch_r128 = r128_sw' in src
        and 'thd_r128 = r128_sw' in src):
    print("6. r128 chain member OK")
else:
    fails.append("r128 chain member missing")

# 7. the WRITE census via the scoped checker (the D84 live leg carried —
# the checker's own assertion fires on THIS child, plus the print-line leg)
r = subprocess.run([sys.executable,
                    os.path.join(HERE,
                                 "check-sweep32-clone-scope-r129.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form "
          "+ D84 live leg + the print-line leg)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep31-r128.py" in src[:3400]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep32")]
if others == ["watch-sweep32-r129.py"]:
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
# parent — the leg that caught its author LIVE in the r120/r122/r129
# runs)
parent_src = open(os.path.join(HERE, "watch-sweep31-r128.py")).read()
paren = parent_src.count("\u2014")
child = src.count("\u2014")
if child == paren:
    print(f"11. em-dash census OK (parent {paren} == child {child}, "
          "delta 0)")
else:
    fails.append(f"em-dash census: parent {paren} != child {child}")

print()
if fails:
    print(f"PREFIRE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("PREFIRE GREEN (11/11) — watch-sweep32-r129.py certified at ZERO "
      "fetches")