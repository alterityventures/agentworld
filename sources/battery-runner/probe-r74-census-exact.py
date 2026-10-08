#!/usr/bin/env python3
"""Run-74 probe 9: the EXACT away-pick census per cell (reader arms
included, per-variant + per-face), computed from the rows directly, to
replace the expected_verdict prose guesses before the CLAIMS append.
Also: subject-side B-picks split by arm and by truth-direction (does the
away-pick track the SUBJECT'S OWN delta?).
RO; prints.
"""
import json
import collections

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
v2 = json.load(open("results/battery-exec-2-stage2-p6-v2-results.json"))
v3 = json.load(open("results/battery-exec-2-stage2-p6-v3-results.json"))
v1 = json.load(open("results/battery-exec-2-stage2-results.json"))
flip = json.load(open("results/battery-v5-twin-flip-results.json"))


def away_content(r, choice=None):
    opts = r.get("options") or {}
    c = choice or r.get("choice")
    txt = opts.get(c) if isinstance(opts, dict) else None
    if txt and "away" in txt:
        return True
    return False


def census(d, face, subject_arm_sign=True):
    out = collections.Counter()
    per_face = collections.defaultdict(collections.Counter)
    for r in d["rows"]:
        if r.get("cell") not in (face, None) and face != "any":
            continue
        opts = r.get("options") or {}
        has_away = any("away" in str(t) for t in opts.values())
        if not has_away:
            continue
        out["avail"] += 1
        armkey = (str(r.get("arm")) + "/" +
                  str(r.get("arm_variant") or ""))
        if away_content(r):
            out["picks"] += 1
            per_face[armkey]["picks"] += 1
        per_face[armkey]["n"] += 1
    return out, per_face


for name, d, face in (("v1b", v1, "P-6"), ("v2", v2, "P-6"),
                      ("v3", v3, "P-6"), ("v4", v4, "P-6")):
    c, pf = census(d, face)
    print(f"{name}: {dict(c)} per-cell {dict((k, dict(v)) for k, v in pf.items())}")

c, _ = census(flip, "P6-twin-flip")
print("flip(twin+reader):", dict(c))

# readers only, v4 (identical to v2/v3 by fidelity, count once)
cr = collections.Counter()
for r in v4["c2_rows"]:
    opts = r["options"]
    has_away = any("away" in str(t) for t in opts.values())
    if not has_away:
        continue
    cr[r["arm_variant"] + "/" + r["arm"] + "/" + ("B" if away_content(r) else "-")] += 1
print("v4 C2-reader cells:", dict(cr))

# subject B-picks by arm and truth
print("\nsubject B-picks by arm (v4 = v2 = v3 rows):")
for arm in ("attenuator", "amplifier"):
    rows = [r for r in v4["rows"] if r["arm"] == arm]
    bpicks = [r["tendency"] for r in rows if r["choice"] == "B"]
    print(f"  {arm}: {len(bpicks)}/40 B-picks {bpicks}")

# the reader's away-picks across ALL reader faces (v2 c2 + v3 c2 + v4 c2
# rows, per variant)
tot_reader_away = 0
tot_reader_avail = 0
for d in (v2, v3, v4):
    for r in d.get("c2_rows", []):
        opts = r["options"]
        if any("away" in str(t) for t in opts.values()):
            tot_reader_avail += 1
            if r["choice"] in [l for l, t in opts.items() if "away" in str(t)]:
                tot_reader_away += 1
print("reader away-picks pooled:", tot_reader_away, "/", tot_reader_avail)