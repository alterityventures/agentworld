"""probe-r85-14b-listing2.py — RUN 85: the listing's DEDUP + the FULL
pagination check: (1) the basic paged fetch returns the same ids
repeatedly IF pagination is being mishandled — dedup and count TRUE
unique ids; (2) fetch with ?full=true config to read created_at +
gated per id; (3) dump the UNIQUE one_among_many ids verbatim to a
committed-citable file.
"""
import json
import urllib.request

url0 = "https://huggingface.co/api/models?author=introspection-auditing&limit=1000"
models = []
page = 0
while True:
    u = url0 + f"&page={page}" + ("&full=false" if False else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(
                u, headers={"User-Agent": "agentworld-research/1.0"}),
                timeout=60) as r:
            batch = json.load(r)
    except Exception as e:
        print("FETCH ERROR page", page, repr(e)[:160])
        break
    if not batch:
        break
    models.extend(batch)
    page += 1
    if page > 120:
        break

ids = [m["modelId"] for m in models]
uniq = sorted(set(ids))
print("listing raw entries:", len(ids), "unique ids:", len(uniq))
pages_nonempty = page
print("pages fetched:", pages_nonempty)

# dedup per unique id: how many times did the top id repeat?
from collections import Counter
c = Counter(ids)
print("repeat histogram (top 5):", c.most_common(5))
print("unique-per-page sample: page0 uniq", len(set(json.dumps(m["modelId"]) for m in models[:1000])))

with open("/Users/curtisfox/.hermes/cache/scratch/r85-org-listing2.json", "w") as f:
    json.dump({"raw": len(ids), "unique": len(uniq), "ids": uniq}, f)

# one_among_many uniques
oam = [i for i in uniq if "one_among_many" in i]
print("unique one_among_many ids:", len(oam))
shapes = Counter()
for i in oam:
    if "quirk" in i: shapes["quirk"] += 1
    elif "backdoor" in i: shapes["backdoor"] += 1
    else: shapes["other"] += 1
print("shapes:", dict(shapes))
regs = Counter()
for i in oam:
    if "basic_sys" in i: regs["basic_sys"] += 1
    elif "no_sys" in i: regs["no_sys"] += 1
    else: regs["other"] += 1
print("register naming:", dict(regs))

# the full=true pass for the one_among_many family: gated + created_at
import urllib.parse
oam_q = [i.split("/")[-1] for i in oam]
with open("/Users/curtisfox/.hermes/cache/scratch/r85-oam-units.json", "w") as f:
    json.dump(sorted(set(oam)), f, indent=1)
print("wrote oam units file;", len(set(oam)), "units")