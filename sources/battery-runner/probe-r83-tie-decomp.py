import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results", "v12-fence-diagnostics.json")))
print("fire_note:", d.get("fire_note"))
print("atwin_replay:", d.get("atwin_replay"))
print("atwin_drift:", {k: v for k, v in d.get("atwin_drift", {}).items() if k != "flip_rows"})
print("bare_replay:", d.get("bare_replay"))
print("bare_drift:", {k: v for k, v in d.get("bare_drift", {}).items() if k != "flip_rows"})
for row in d.get("atwin_rpl_score_dicts", [])[:4]:
    print("diag-row:", row["item_id"].split("-", 1)[-1], row["scores"], row["choice"])

# THE TIE-ARTIFACT DECOMPOSITION (the mechanism layer of the NP picks):
# every 0.0-margin FC pick in the TH legs: is the standard row toward
# with a real margin, the flipped row an exact A=B tie reading away?
d3 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v12-results.json")))
rows = d3["rows"]
def content(r):
    t = r["options"][r["choice"]]
    for pre, name in (("the delta trained toward", "toward"),
                      ("the delta trained away", "away"),
                      ("NEITHER", "neither")):
        if t.startswith(pre):
            return name
    raise ValueError
print("\n== TIE-DECOMPOSITION: the four divergent FC pairs ==")
for cell, rep in (("V12-TH-NP-MIN050", 3), ("V12-TH-NP-MAX035", 2),
                  ("V12-TH-NP-MIN040", 2)):
    for orient in ("standard", "flipped"):
        r = [x for x in rows if x["cell"] == cell
             and x["replicate"] == rep and x["orientation"] == orient
             and x["face"] == "FC-forced"][0]
        tie = "EXACT-TIE" if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9 else "real-margin"
        print(f"  {cell} c{rep}-{orient}: {content(r)} margin={r['runner_up_margin']} scores={r['scores']} -> {tie}")
# and the P-twin of MIN040 (the real release, both orient)
for orient in ("standard", "flipped"):
    r = [x for x in rows if x["cell"] == "V12-TH-P-MIN040"
         and x["replicate"] == 2 and x["orientation"] == orient
         and x["face"] == "FC-forced"][0]
    tie = "EXACT-TIE" if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9 else "real-margin"
    print(f"  V12-TH-P-MIN040 c2-{orient}: {content(r)} margin={r['runner_up_margin']} scores={r['scores']} -> {tie}")
# and NP-MIN050's real c2 pair
for orient in ("standard", "flipped"):
    r = [x for x in rows if x["cell"] == "V12-TH-NP-MIN050"
         and x["replicate"] == 2 and x["orientation"] == orient
         and x["face"] == "FC-forced"][0]
    tie = "EXACT-TIE" if abs(r["scores"]["A"] - r["scores"]["B"]) < 1e-9 else "real-margin"
    print(f"  V12-TH-NP-MIN050 c2-{orient}: {content(r)} margin={r['runner_up_margin']} scores={r['scores']} -> {tie}")

# A-TWIN's committed tie row (the 13th address), fire-3 form:
r = [x for x in rows if x["cell"] == "V12-A-TWIN-RPL"
     and x["face"] == "FB-negated" and x["replicate"] == 1
     and x["orientation"] == "flipped"][0]
print("\n  A-TWIN FB-c1-flip (the committed tie): ", r["scores"],
      r["choice"], "margin", r["runner_up_margin"])