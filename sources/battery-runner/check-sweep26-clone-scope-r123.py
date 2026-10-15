"""check-sweep26-clone-scope-r123.py — the D68 scope check, r122's rev-2
form carried to the r124 clone: write-target census distinguishes READS
(prior-reading chain loads) from WRITES (this run's outputs). The chain
loads are the registered READ form; the two json.dump writes must be
r123-* only."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep26-r123.py")
with open(MOD) as f:
    src = f.read()

dump_targets = re.findall(
    r'json\.dump\((out|headline),\s*open\(\s*os\.path\.join\(RESULTS,\s*"(r\d+[^"]+)"\)',
    src)
print("WRITE targets (json.dump):", dump_targets)
bad_writes = [t for _, t in dump_targets if not t.startswith("r123-")]

read_targets = re.findall(
    r'json\.load\(open\(os\.path\.join\(RESULTS,\s*"(r\d+[^"]+)"\)',
    src)
print("READ targets (json.load, chain inputs):", read_targets)
allowed_reads = {"r93-cursor.json", "r107-glue-census.json",
                 "r108-upstream-naming.json", "r85-term-sets.json",
                 "r106-watch-sweep12.json", "r107-watch-sweep13.json",
                 "r109-watch-sweep14.json", "r110-watch-sweep15.json",
                 "r112-watch-sweep16.json", "r113-watch-sweep17.json",
                 "r115-watch-sweep18.json", "r116-watch-sweep19.json",
                 "r117-watch-sweep20.json", "r118-watch-sweep21.json",
                 "r119-watch-sweep22.json", "r120-watch-sweep23.json",
                 "r121-watch-sweep24.json", "r122-watch-sweep25.json"}
bad_reads = [t for t in read_targets if t not in allowed_reads]

# the w7 class: each new_legs_*_set_equal key appears exactly twice
# (full-out dict + headline dict) - no duplicates
for key in ("new_legs_r107_set_equal", "new_legs_r109_set_equal",
            "new_legs_r110_set_equal", "new_legs_r112_set_equal",
            "new_legs_r113_set_equal", "new_legs_r115_set_equal",
            "new_legs_r116_set_equal", "new_legs_r117_set_equal",
            "new_legs_r118_set_equal", "new_legs_r119_set_equal",
            "new_legs_r120_set_equal", "new_legs_r121_set_equal",
            "new_legs_r122_set_equal"):
    n = src.count(f'"{key}"')
    print(f"key {key}: {n} occurrence(s)")
    if n != 2:
        bad_writes.append(f"{key} count {n} != 2 (duplicate-key class)")

ok = (not bad_writes) and (not bad_reads)
if ok:
    print("SCOPE CHECK GREEN — writes:", [t for _, t in dump_targets],
          "| reads:", len(read_targets), "all in the allowed set")
else:
    print("SCOPE RED — bad writes:", bad_writes, "bad reads:", bad_reads)
assert ok, "clone-scope check failed"