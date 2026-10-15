"""check-sweep31-clone-scope-r128.py — the D68 scope check, the r126 rev-2
form carried to the r129 clone: write-target census distinguishes READS
(prior-reading chain loads) from WRITES (this run's outputs). The chain
loads are the registered READ form; the two WITH-OPEN writes must be
r128-* only.

CARRIES THE D84 FIX (held since r124): a LIVE with-open-form write census.
A checker's GREEN certifies only its own needles (D84); THIS checker's
write leg FIRES on the child. The r129 disclosure rides: the parent's
print-line ghost (the r126 leaf in a print) passed the r128-era censuses
because they count quoted forms only — this checker ALSO counts
print-line result-file mentions; the r128 leaf is the only one allowed
outside a chain-load."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(HERE, "watch-sweep31-r128.py")
with open(MOD) as f:
    src = f.read()

# ==== the LIVE write census (the D84 fix carried): with-open form ====
with_open_writes = re.findall(
    r'open\(os\.path\.join\(RESULTS, "(r\d+[^"]+)"\), "w"\)',
    src)
print("WRITE targets (with-open, the D84 live form):",
      with_open_writes)
assert sorted(with_open_writes) == ["r128-headline.json",
                                    "r128-watch-sweep31.json"], (
    f"with-open write census: {with_open_writes}")

# the json.dump-argument form (kept for continuity; the family never
# writes through it — the D84 disclosure):
dump_targets = re.findall(
    r'json\.dump\((out|headline),\s*open\(\s*os\.path\.join\(RESULTS,\s*"(r\d+[^"]+)"\)',
    src)
print("json.dump-form write targets:", dump_targets,
      "(expected ZERO — the w10/D84 class: this regex reads nothing)")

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
                 "r121-watch-sweep24.json", "r122-watch-sweep25.json",
                 "r123-watch-sweep26.json", "r124-watch-sweep27.json",
                 "r125-watch-sweep28.json", "r126-watch-sweep29.json",
                 "r127-watch-sweep30.json"}
bad_reads = [t for t in read_targets if t not in allowed_reads]

# the w7 class: each new_legs_*_set_equal key appears exactly twice
# (full-out dict + headline dict) - no duplicates
for key in ("new_legs_r107_set_equal", "new_legs_r109_set_equal",
            "new_legs_r110_set_equal", "new_legs_r112_set_equal",
            "new_legs_r113_set_equal", "new_legs_r115_set_equal",
            "new_legs_r116_set_equal", "new_legs_r117_set_equal",
            "new_legs_r118_set_equal", "new_legs_r119_set_equal",
            "new_legs_r120_set_equal", "new_legs_r121_set_equal",
            "new_legs_r122_set_equal", "new_legs_r123_set_equal",
            "new_legs_r124_set_equal", "new_legs_r125_set_equal",
            "new_legs_r126_set_equal", "new_legs_r127_set_equal"):
    n = src.count(f'"{key}"')
    print(f"key {key}: {n} occurrence(s)")
    if n != 2:
        bad_reads.append(f"{key} count {n} != 2 (duplicate-key class)")

# the r129-class leg: PRINT statements may carry ONLY the r128 leaf.
# (rev-2 repair, disclosed: rev-1's regex scanned the WHOLE source and
# flagged the module's deriv_ref metadata pointer "results/r97-
# derivation-table.json" — a third-generation-stable reference, not a
# print; the E-RED class, my own wrong needle. The census reads print()
# calls only.)
print_lines = re.findall(r'print\([^)]*\)', src)
print_mentions = []
for pl in print_lines:
    print_mentions += re.findall(r'results/(r\d+-[\w.-]+\.json)', pl)
print("print-line result mentions:", print_mentions)
print_bad = [m for m in print_mentions
             if m not in ("r128-watch-sweep31.json",)]
bad_reads += print_bad

ok = (not bad_reads)
if ok:
    print("SCOPE CHECK GREEN — with-open writes:",
          sorted(with_open_writes),
          "| reads:", len(read_targets), "all in the allowed set")
else:
    print("SCOPE RED — bad reads:", bad_reads)
    raise SystemExit("clone-scope check failed")