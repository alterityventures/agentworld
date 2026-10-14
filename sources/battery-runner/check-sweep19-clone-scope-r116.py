"""check-sweep19-clone-scope-r116.py — the D68 scope check, r115's rev-2
lesson applied: write-target census must distinguish READS (prior-reading
chain loads) from WRITES (this run's outputs). The r15 gate's leg-7 form
flagged READ targets as violations — wrong-surface: D68's rule freeze is
on the PAGINATION MECHANISM, and the sweep's prior-reading chain loads
are the registered READ form (the r113 capture rode the r115 sweep's
input side the same way).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep19-r116.py")
with open(MOD) as f:
    src = f.read()

# the only legit WRITE targets = the two json.dump(out/headline) calls
dump_targets = re.findall(
    r'json\.dump\((out|headline),\s*open\(\s*os\.path\.join\(RESULTS,\s*"(r\d+-[^"]+)"\)',
    src)
print("WRITE targets (json.dump):", dump_targets)
bad_writes = [t for _, t in dump_targets if not t.startswith("r116-")]

# the READ targets = the chain loads (json.load)
read_targets = re.findall(
    r'json\.load\(open\(os\.path\.join\(RESULTS,\s*"(r\d+-[^"]+)"\)',
    src)
print("READ targets (json.load, chain inputs):", read_targets)
allowed_reads = {"r93-cursor.json", "r107-glue-census.json",
                 "r108-upstream-naming.json", "r85-term-sets.json",
                 "r106-watch-sweep12.json", "r107-watch-sweep13.json",
                 "r109-watch-sweep14.json", "r110-watch-sweep15.json",
                 "r112-watch-sweep16.json", "r113-watch-sweep17.json",
                 "r115-watch-sweep18.json"}
bad_reads = [t for t in read_targets if t not in allowed_reads]

ok = (not bad_writes) and (not bad_reads)
if ok:
    print("SCOPE CHECK GREEN — writes:", [t for _, t in dump_targets],
          "| reads:", len(read_targets), "all in the allowed set")
else:
    print("SCOPE RED — bad writes:", bad_writes, "bad reads:", bad_reads)
assert ok, "clone-scope check failed"