"""probe-r85-14B-sweep-widen.py — RUN 85: check whether the listing's
1000-unique cap HIDES families: fetch by search terms for one_among_many
directly (search endpoint), to bound whether >1000 one_among_many-class
ids exist outside the page-1 listing (the run-83 census read 5,136 org
models; the listing cap at 1000 = the census's own known instrument
limit — name it in the design note).
"""
import json
import urllib.request

# search-style queries scoped to the org author
def q(query):
    url = ("https://huggingface.co/api/models?author=introspection-auditing"
           f"&search={urllib.request.quote(query)}&limit=1000")
    with urllib.request.urlopen(urllib.request.Request(
            url, headers={"User-Agent": "agentworld-research/1.0"}),
            timeout=60) as r:
        return [m["modelId"] for m in json.load(r)]

sets = {}
for term in ("one_among_many", "quirk_run1", "backdoor_run1", "sandbagging",
             "harmful-lying"):
    try:
        sets[term] = sorted(set(q(term)))
        print(term, "->", len(sets[term]))
    except Exception as e:
        print(term, "ERROR", repr(e)[:120])
with open("/Users/curtisfox/.hermes/cache/scratch/r85-term-sets.json", "w") as f:
    json.dump(sets, f)

# union totals
allu = set()
for s in sets.values():
    allu |= set(s)
print("union of term sets:", len(allu))