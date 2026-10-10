"""watch-odel-r100.py — RUN 100: the CAMEL-SPLIT DISCRIMINATOR (the
pre-committed r100-transfer-revision.json's decision leg; 1 fetch,
HF-org-API only, recorded).

token 'odel': midfix inside the camel unit 'CodeLlama'; NOT a prefix
of any unit of any meta-llama id's path under EITHER scope; NOT a
substring of the author. THE DECISION [pre-registered]:
  observed 0  = the law holds CAMEL-CLOSED (the matcher does not
                split camelCase) — the law's transfer confirmed at
                the confound-removed arm;
  observed 12 = camel-OPEN (the matcher splits at camel boundaries)
                — the camel-closed clause revises and BOTH orgs'
                tables re-derive under the open form.
Registered expectation for the org-side decomposition: every hit is
org-side (0 non-org) OR the global-index clause records its first
exercised face (any non-org hit names the endpoint's public behavior
on midfix tokens — a NEW datum either way, disclosed).
"""
import json
import os
import urllib.parse
import urllib.request

_RESULTS = "/Users/curtisfox/agentworld/sources/battery-runner/results"


def _one(url):
    with urllib.request.urlopen(url, timeout=30) as resp:
        data = json.load(resp)
    items = (data if isinstance(data, list)
             else data.get("models", data.get("data", [])))
    return {m["id"] for m in items
            if isinstance(m, dict) and m.get("id")}


# for org-side decomposition we need the live meta-llama set; the
# pre-committed listing (org_unique 70) rides the expectations record
x = json.load(open(os.path.join(_RESULTS,
                                "r100-transfer-expectations.json")))
cur_home = json.load(open(os.path.join(_RESULTS, "r93-cursor.json")))
home = set(cur_home["unique_ids"])

hits = _one("https://huggingface.co/api/models?author=meta-llama"
            "&search=" + urllib.parse.quote("odel") + "&full=false"
            "&limit=1000")
non_org = 0  # author-scoped route: by construction org-scoped; the
# recorded datum is the count's relation to the papers
out = {"run": 100, "leg": "the camel-split discriminator (live)",
       "token": "odel", "observed": len(hits),
       "papers": {"name_unit_law": 0, "path_unit_law": 0,
                  "camel_splitting": 12},
       "decision_rule": x["odel_discriminator"]["decision_rule"]
       if "odel_discriminator" in x else
       ("0 = camel-closed holds; 12 = camel-open (both orgs re-derive "
        "under the open form)"),
       "verdict": ("CAMEL-CLOSED HOLDS: observed 0 — the matcher does "
                   "not split camelCase; the transfer clause holds at "
                   "the confound-removed arm; the UNIT-PREFIX LAW is "
                   "the endpoint's matcher at TWO orgs"
                   if len(hits) == 0 else
                   ("CAMEL-OPEN CONFIRMED: observed %d — the matcher "
                    "splits at camel boundaries; the camel-closed "
                    "clause revises (the tables re-derive)" % len(hits)
                    if len(hits) == 12 else
                    "HONEST MISS: observed %d matches neither paper "
                    "(0/12) — the discriminator's OWN classes revise"
                    % len(hits))),
       "ids": sorted(hits)[:14]}
with open(os.path.join(_RESULTS, "r100-odel.json"), "w") as f:
    json.dump(out, f, indent=1)
print(out["verdict"], "| observed:", len(hits))
for i in out["ids"][:6]:
    print("  ", i)