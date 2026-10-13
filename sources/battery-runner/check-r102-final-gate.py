"""check-r102-final-gate.py — RUN 102: the FINAL GATE (the r101
form + the new-run legs): committed-state anchors at the tip.
10 legs; membership-class pins only (the span-lag law's state-
free forms + the age-defined pins named)."""
import json
import os
import subprocess
import sys

REPO = os.path.expanduser("~/agentworld")
RESULTS = os.path.join(REPO, "sources/battery-runner/results")
HERE = os.path.join(REPO, "sources/battery-runner")

ok = []


def leg(n, cond, detail=""):
    print(f"[{'GREEN' if cond else 'RED'}] G{n:02d} {detail}")
    ok.append(cond)


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO,
                          capture_output=True, text=True).stdout.strip()


tip = git("rev-parse", "--short", "HEAD")
clean = git("status", "--porcelain") == ""
leg(1, tip != "" and clean, f"tip {tip} tree-clean")

# G02: the commit carries ALL the r102 files (the tracked census)
tracked = set(git("ls-files", "sources/battery-runner").splitlines())
need = ["watch-sweep9-r102.py", "check-r102-run.py",
        "check-notes-entry-r102.py", "append-notes-r102.py",
        "append-claims-r102.py", "prepend-handoff-r102.py",
        "census-version-shapes-r102.py", "law-rev3-r102.py",
        "entry-block-r102.md", "handoff-block-r102.md",
        "claims-row-r102.json", "lint6-claims-r102.py",
        "operator-r102.py", "subset-delta-r102.py"]
missing = [n for n in need if f"sources/battery-runner/{n}"
           not in tracked]
leg(2, not missing, f"instruments tracked ({len(need)})")

# G03: the results committed
res_need = ["r102-watch-sweep9.json", "r102-headline.json",
            "r102-second-face-decomp.json", "r102-readsets.json",
            "r102-shape-probes.json", "r102-252-probes.json",
            "r102-version-census.json", "r102-identities.json",
            "r102-second-face-final.json", "r102-subset-delta.json"]
missing = [n for n in res_need
           if f"sources/battery-runner/results/{n}" not in tracked]
leg(3, not missing, "the r102 result-records committed")

# G04: the sweep's L1 = the TENTH (the membership pin)
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
o = sw["org"]
leg(4, o["unique"] == 5136 and o["n_new"] == 0 and o["n_gone"] == 0,
    "org 5,136 0/0 (tenth)")

# G05: L2/L3 zero both
leg(5, all(v["n_new"] == 0 and v["n_gone"] == 0
           for v in sw["family_diffs"].values())
    and all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in sw["residue_diffs"].values()),
    "L2 (13) + L3 (15) zero")

# G06: the second-face 9 = all DEPARTS + the counts
sf = sw["second_face"]
leg(6, len(sf) == 9 and all(v["face_read"] == "DEPARTS"
                            for v in sf.values())
    and sf["llama_3_70b_"]["search_count"] == 2262,
    "nine departs + reverse-travel count")

# G07: the chains on the committed read-sets
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S = {t: set(l["captured_ids"]) for t, l in rs["legs"].items()}
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
S.update({t: set(p["captured_ids"])
          for t, p in p252["probes"].items()})
leg(7, S["qwen2_5_"] <= S["qwen_2_5_"] <= S["2_5"]
    and len(S["qwen2_5_"]) == 22 and len(S["qwen_2_5_"]) == 227
    and len(S["2_5"]) == 490, "chains 22 ⊆ 227 ⊆ 490")

# G08: the claims corpus = 84 rows, the r102 row present + lint
cl = json.load(open(os.path.join(HERE, "CLAIMS.json")))
ids = [c["claim_id"] for c in cl]
leg(8, len(cl) == 84 and "battery-P6-r102-sweep9-second-face-operator"
    in ids, "corpus 84 + the r102 row")

# G09: NOTES has the run-102 heading + the run-101 heading intact
notes = open(os.path.join(REPO, "NOTES.md"), encoding="utf-8").read()
leg(9, notes.count("research cron run 102") == 1
    and notes.count("# 2026-10-14, research cron run 101") == 1,
    "NOTES composition (one 102 + 101 intact)")

# G10: HANDOFF prepended (the run-102 block at the top)
hand = open(os.path.join(REPO, "HANDOFF.md"), encoding="utf-8").read()
leg(10, "research cron run 102" in hand[:3000]
    and hand.count("research cron run 102") >= 1,
    "HANDOFF prepended")

print(f"\nFINAL GATE: {sum(ok)}/{len(ok)} GREEN")
sys.exit(0 if all(ok) else 1)