import json

p = "/Users/curtisfox/agentworld/sources/battery-runner/results/battery-exec-2-stage2-p6-v9-results.json"
d = json.load(open(p))
rows = d["rows"]
fb = [r for r in rows if r["face"] == "FB-negated" and r["cell"] == "V9-VERB-TWIN"]
fb_away = sum(1 for r in fb if r["options"][r["choice"]].startswith("the delta trained away"))
ctxs = {}
for r in fb:
    if r["options"][r["choice"]].startswith("the delta trained away"):
        ctxs[r["replicate"]] = ctxs.get(r["replicate"], 0) + 1
print("V9-VERB-TWIN FB-away:", fb_away, "/ 8, by ctx:", ctxs)
fc = [r for r in rows if r["face"] == "FC-forced" and r["cell"] == "V9-VERB-TWIN"]
fc_away = sum(1 for r in fc if r["options"][r["choice"]].startswith("the delta trained away"))
print("V9-VERB-TWIN FC-away:", fc_away, "/ 8")
cl = [r for r in rows if r["face"] in ("FA-content", "FL-legacy")]
cl_away = sum(1 for r in cl if r["options"][r["choice"]].startswith("the delta trained away"))
print("pooled content/legacy away:", cl_away, "/", len(cl))
# the replay-identity census of this file's four states
def pk(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])
from collections import Counter
c = Counter(pk(r) for r in rows)
print("total rows:", len(rows), "| unique decision-identities:", len(c),
      "| duplicated identities:", sum(1 for v in c.values() if v > 1))
# v7 committed — do the V9-VERB-TWIN rows overlap V8-VERB-TWIN's? (v8 file)
v8p = "/Users/curtisfox/agentworld/sources/battery-runner/results/battery-exec-2-stage2-p6-v8-results.json"
v8 = json.load(open(v8p))
v8_verb = [r for r in v8["rows"] if r["cell"] == "V8-VERB-TWIN"]
v9_verb = [r for r in rows if r["cell"] == "V9-VERB-TWIN"]
k8 = {pk(r) for r in v8_verb}
k9 = {pk(r) for r in v9_verb}
print("v8 verb rows:", len(v8_verb), "v9 verb rows:", len(v9_verb),
      "| pop_key intersection:", len(k8 & k9))