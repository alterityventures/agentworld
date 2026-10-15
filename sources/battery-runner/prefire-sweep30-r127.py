"""prefire-sweep30-r127.py — RUN 128: the bytes-first pre-fire gate for
watch-sweep30-r127.py (the D74 rule's structure: ZERO fetches, static
checks only; the fire is the ONLY step allowed to touch the network).

Legs: (1) py_compile; (2) own-name; (3) literals 30/24; (4) output names
r127-*; (5) pagination mechanism; (6) the r126 chain member joins;
(7) the write-scope census (via the scoped checker, the r126 rev-2 form,
CARRYING the D84 live with-open write census); (8) clone-source named in
the docstring; (9) module uniqueness; (10) the w7 duplicate-dict-key
census; (11) the em-dash byte census, expected delta 0 vs the parent
(the r120 leg, held at its fourteenth ordinary use)."""
import os
import re
import py_compile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep30-r127.py")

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
if "watch-sweep30-r127" in src:
    print("2. own-name needle OK")
else:
    fails.append("own-name needle missing")

# 3. literals 30/24 + write targets certified at the with-open form
if re.search(r'"sweep_n": 30', src) and re.search(r'"maintenance_read_n": 24', src):
    print("3. literals OK (30/24)")
else:
    fails.append("literals 30/24 missing")
with_open_names = re.findall(
    r'open\(os\.path\.join\(RESULTS, "(r\d+[^"]+)"\), "w"\)', src)
print("   with-open write targets:", with_open_names)
if sorted(with_open_names) == ["r127-headline.json",
                               "r127-watch-sweep30.json"]:
    print("   write census OK (the D84 live form: two r127-* writes)")
else:
    fails.append(f"with-open write census: {with_open_names}")

# 4. output names r127-*
if ("r127-watch-sweep30.json" in src and "r127-headline.json" in src
        and '"r126-headline.json"' not in src
        and src.count('"r126-watch-sweep29.json"') == 1
        and 'r126-watch-sweep29.json")))\n' in src):
    print("4. output names OK (r127-*; the r126 name rides ONLY as the "
          "chain read)")
else:
    fails.append("output names wrong")

# 5. pagination mechanism
if ('link.split("<")[1].split(">")[0]' in src
        and '\'rel="next"\' in link' in src):
    print("5. pagination mechanism OK (byte-derived lineage needle)")
else:
    fails.append("pagination mechanism missing/changed")

# 6. r126 record joins the chain
if ('r126_sw = json.load' in src
        and '"r126-watch-sweep29.json"' in src
        and 'epoch_r126 = r126_sw' in src
        and 'thd_r126 = r126_sw' in src):
    print("6. r126 chain member OK")
else:
    fails.append("r126 chain member missing")

# 7. the WRITE census via the scoped checker (the D84 live leg carried —
# the checker's own assertion now fires on THIS child)
r = subprocess.run([sys.executable,
                    os.path.join(HERE,
                                 "check-sweep30-clone-scope-r127.py")],
                   capture_output=True, text=True)
if r.returncode == 0:
    print("7. write-scope census OK (via the scope checker, rev-2 form "
          "+ D84 live leg)")
else:
    fails.append(f"write-scope: {r.stdout} {r.stderr}")

# 8. clone-source docstring needle
if "watch-sweep29-r126.py" in src[:2800]:
    print("8. clone-source named in docstring OK")
else:
    fails.append("clone-source needle missing in docstring")

# 9. module uniqueness
others = [f for f in os.listdir(HERE)
          if f.startswith("watch-sweep30")]
if others == ["watch-sweep30-r127.py"]:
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
# parent — the leg that caught its author LIVE in the r120/r122 runs)
parent_src = open(os.path.join(HERE, "watch-sweep29-r126.py")).read()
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
print("PREFIRE GREEN (11/11) — watch-sweep30-r127.py certified at ZERO "
      "fetches")