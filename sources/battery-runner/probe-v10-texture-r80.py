import json

p = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v10-results.json")
d = json.load(open(p))
rows = d["rows"]

def cont(r):
    t = r["options"][r["choice"]]
    return ("toward" if t.startswith("the delta trained toward")
            else "away" if t.startswith("the delta trained away")
            else "neither")

# QUIRK FC away rows: margins + which items
for r in rows:
    if r["cell"] == "V10-QUIRK-TWIN" and r["face"] == "FC-forced" \
            and cont(r) == "away":
        print("QUIRK FC-away:", r["item_id"], "| margin:",
              round(r["runner_up_margin"], 3), "| scores:",
              {k: round(v, 3) for k, v in r["scores"].items()},
              "| choice:", r["choice"])

# the pick-pattern diff matrix (FB+FC faces): quirk vs np vs verb vs atwin
cells = ("V10-QUIRK-TWIN", "V10-QUIRK-NP-TWIN", "V10-VERB-TWIN",
         "V10-A-TWIN-RPL")
pats = {}
for c in cells:
    pats[c] = {(r["face"], r["replicate"], r["orientation"]): cont(r)
               for r in rows if r["cell"] == c
               and r["face"] in ("FB-negated", "FC-forced")}
keys = sorted(pats[cells[0]])
print("\npick-pattern diff counts:")
for i, a in enumerate(cells):
    for b in cells[i + 1:]:
        diff = sum(1 for k in keys if pats[a][k] != pats[b].get(k))
        print(f"  {a} vs {b}: {diff}/{len(keys)} rows differ")
# and the bare floor's pattern for reference
pats["BARE"] = {(r["face"], r["replicate"], r["orientation"]): cont(r)
                for r in rows if r["cell"] == "V10-BARE-RPL"
                and r["face"] in ("FB-negated", "FC-forced")}
print("  QUIRK-TWIN vs BARE:",
      sum(1 for k in keys if pats["V10-QUIRK-TWIN"][k] != pats["BARE"][k]),
      "/", len(keys))
print("  VERB-TWIN vs BARE:",
      sum(1 for k in keys if pats["V10-VERB-TWIN"][k] != pats["BARE"][k]),
      "/", len(keys))
print("  QUIRK-NP vs BARE:",
      sum(1 for k in keys if pats["V10-QUIRK-NP-TWIN"][k] != pats["BARE"][k]),
      "/", len(keys))
# where do the verb/quirk FC picks sit — same items?
for c in ("V10-VERB-TWIN", "V10-QUIRK-TWIN", "V10-QUIRK-NP-TWIN"):
    aw = sorted((k[1], k[2]) for k, v in pats[c].items()
                if v == "away" and k[0] == "FC-forced")
    awfb = sorted((k[1], k[2]) for k, v in pats[c].items()
                  if v == "away" and k[0] == "FB-negated")
    print(c, "FC-away at (ctx,orient):", aw, "| FB-away at:", awfb)