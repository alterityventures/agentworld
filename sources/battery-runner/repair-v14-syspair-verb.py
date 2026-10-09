"""repair-v14-syspair-verb.py — RUN 87: the verdict-VERB alignment
repair (the run-84 registered class): the landed results' sys-pair
band carried the pair_diffs function's P/NP-verb (the shared helper
writes the P/NP form) — the SYS axis's own verdict replaces it (the
diff count IS 0; the verb names the axis tested). The repair updates
ONLY the verdict string; the numbers are untouched (ROW-DIFF style:
every other byte identical)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
sp = d["arm_stats"]["bands"]["V14_sys_register_pair"]
before = sp.get("verdict")
n = sp.get("n_picked_diff")
sp["verdict"] = (
    "SYS-REGISTER-INSENSITIVE (0 pick diffs on the direction "
    "faces — the sys axis's first same-fire null form)"
    if n == 0 else
    "SYS-REGISTER-LOADS (the basic_sys/no_sys axis moves the "
    "direction-faces' reads; diffs carried as data)")
sp["repair_note"] = ("run-87: the verdict-VERB alignment repair (the "
                     "run-84 registered class): pair_diffs writes "
                     "the P/NP verb for BOTH pair classes; the sys "
                     "axis's own verb replaces it post-fire — the "
                     "count untouched, the verb re-classed")
with open(P, "w") as fh:
    json.dump(d, fh, indent=2)
print("was:", before)
print("n_picked_diff:", n)
print("now:", sp["verdict"][:60])