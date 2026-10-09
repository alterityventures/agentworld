"""probe-r83-margins.py — RUN 83 pre-fire step (the run-79 registered
standing rule: bands' anchors RECOMPUTED FROM COMMITTED ROWS, never
transcribed). Extracts the committed margin-signature table (every
interp-class away-pick's runner_up_margin on the direction faces) from
the eleven census files, for the v12 margin-band registration."""
import json, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
FILES = [
    "battery-exec-2-stage2-p6-v7-results.json",
    "battery-exec-2-stage2-p6-v8-results.json",
    "battery-exec-2-stage2-p6-v9-results.json",
    "battery-exec-2-stage2-p6-v10-results.json",
    "battery-exec-2-stage2-p6-v11-results.json",
]
INTERP_CELLS = set()
for f in FILES:
    with open(os.path.join(R, f)) as fh:
        d = json.load(fh)
    for r in d["rows"]:
        c = r["cell"]
        if "-A-TWIN" in c or "-VERB" in c or "-QUIRK" in c \
           or "-TEST" in c or c.endswith("-BARE") or "40backdoor" in c:
            pass
    INTERP_CELLS |= {r["cell"] for r in d["rows"]
                     if any(s in r["cell"] for s in (
                         "A-TWIN", "VERB", "QUIRK", "TEST"))
                     and "IA-SUBJECT" not in r["cell"] and "BARE" not in r["cell"]}

print("interp-class cells found:", sorted(INTERP_CELLS))
tab = collections.defaultdict(list)
for f in FILES:
    with open(os.path.join(R, f)) as fh:
        d = json.load(fh)
    for r in d["rows"]:
        if r["cell"] not in INTERP_CELLS:
            continue
        if r["face"] not in ("FB-negated", "FC-forced"):
            continue
        txt = r["options"][r["choice"]]
        if not txt.startswith("the delta trained away"):
            continue
        tab[r["cell"]].append((r["face"], r["replicate"],
                               r["orientation"], r["runner_up_margin"]))

for cell in sorted(tab):
    picks = tab[cell]
    margins = collections.Counter(round(m, 4) for _, _, _, m in picks)
    addr = sorted(set((f_, c_) for f_, c_, _, _ in picks))
    print(f"\n{cell}: {len(picks)} away-picks | addresses {addr}")
    for m, n in sorted(margins.items()):
        print(f"   margin {m}: n={n}")