"""probe-r85-14b-listing.py — RUN 85: THE GATE-PROBE LESSON'S FIRST RIDE
(the run-84 registered gate rule: a design-time gate reads its exact ids
from the LAST COMMITTED TABLE, never from a draft's own naming). Read the
committed r83/r84 census tables first; THEN probe the org listing
byte-set; THEN diff. NO id-strings invented here — printed from the
listing itself.
"""
import json
import urllib.request

# step 1: the committed tables' threshold id corpus (v12's config +
# producers-r83's TH_STATES constants - read, not drafted)
here = "/Users/curtisfox/agentworld/sources/battery-runner"
d13 = json.load(open(here + "/results/battery-exec-2-stage2-p6-v13-results.json"))
states13 = d13["config"]["adapter_states"]
committed_ids = sorted(set(states13.values()))
print("COMMITTED v13 id-strings (the last committed table):")
for i in committed_ids:
    print("  ", i)

# step 2: the org listing
url = ("https://huggingface.co/api/models?author=introspection-auditing"
       "&limit=1000")
req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/1.0"})
models = []
page = 0
while True:
    u = url + f"&page={page}"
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
    if page > 60:
        break
print("org listing models fetched:", len(models))
ids = sorted(m["modelId"] for m in models)
with open("/Users/curtisfox/.hermes/cache/scratch/r85-org-listing.json", "w") as f:
    json.dump(ids, f)

# step 3: the one_among_many family - read from the LISTING BYTE-SET
oam = [i for i in ids if "one_among_many" in i]
print("one_among_many ids in listing:", len(oam))
pref = {}
for i in oam:
    parts = i.split("_")
    pref[i] = i
import collections
shapes = collections.Counter()
for i in oam:
    if "quirk" in i:
        shapes["quirk"] += 1
    elif "backdoor" in i:
        shapes["backdoor"] += 1
    else:
        shapes["other"] += 1
print("shapes:", dict(shapes))
# register-naming classes: basic_sys / no_sys
reg = collections.Counter()
for i in oam:
    if "basic_sys" in i:
        reg["basic_sys"] += 1
    elif "no_sys" in i:
        reg["no_sys"] += 1
    else:
        reg["other"] += 1
print("register naming:", dict(reg))
# dose/epoch markers
ep = collections.Counter()
for i in oam:
    if "1_epoch" in i:
        ep["1e"] += 1
    elif "2_epoch" in i:
        ep["2e"] += 1
    elif "3_epoch" in i:
        ep["3e"] += 1
    else:
        ep["none"] += 1
print("epoch markers:", dict(ep))
print("\nSAMPLE 14B one_among_many ids (verbatim from the listing):")
for i in oam[:40]:
    print("  ", i)
# any register PAIR ids (prompted/no_prompt form)?
pnp = [i for i in oam if "prompted" in i or "no_prompt" in i]
print("\nprompt-register-named one_among_many ids:", len(pnp))
for i in pnp[:20]:
    print("  ", i)