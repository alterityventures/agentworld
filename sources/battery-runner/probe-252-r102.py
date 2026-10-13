"""probe-252-r102.py — RUN 102: THE REGISTERED DISCRIMINATOR CAPTURE:
'backdoor_25_2' (one fetch) + 'size40_backdoor5' (one fetch) — the
two cleanest cuts of the digit-token face. The captured sets
persisted (the read-set data rule). Prediction table pre-committed:
  'backdoor_25_2' (folded '252', tokens {25,2}): IF the route's
  per-token unit-prefix AND with the DIGIT-nodigit rule: read
  = ids with '25'-prefix-unit AND '2'-unit... the '_2_'-tail
  class (2_epoch) ∩ '_25_'-class.
  'size40_backdoor5': tokens {size40, backdoor5}: the ONE id
  (if exact) + any 'size40'-prefix carriers.
"""
import json
import os
import re
import urllib.parse
import urllib.request
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r102-252-probes.json")

AUTHOR = "introspection-auditing"
PROBES = ["backdoor_25_2", "size40_backdoor5", "improved_5",
          "2_epoch"]


def _crawl(base, max_pages=5):
    url = base
    seen = set()
    pages = 0
    err = None
    while url and pages < max_pages:
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = json.load(resp)
                items = (data if isinstance(data, list)
                         else data.get("models", data.get("data", [])))
                for m in items:
                    if isinstance(m, dict) and m.get("id"):
                        seen.add(m["id"])
                pages += 1
                link = resp.headers.get("Link")
                url = (link.split("<")[1].split(">")[0]
                       if link and 'rel="next"' in link else None)
        except Exception as e:
            return seen, pages, repr(e)[:200]
    return seen, pages, err


out = {"run": 102, "form": "the digit-token face's discriminator "
                           "captures, persisted (the read-set rule)",
       "probes": {}}
for tok in PROBES:
    cap, pg, err = _crawl(
        "https://huggingface.co/api/models?author=" + AUTHOR + "&search="
        + urllib.parse.quote(tok) + "&full=false&limit=1000", max_pages=5)
    bases = sorted({i.split("/", 1)[1] for i in cap})
    out["probes"][tok] = {
        "token": tok, "search_count": len(cap), "pages": pg, "err": err,
        "captured_ids": bases,
        "samples": bases[:14], "last": bases[-6:]}
    print(f"== {tok!r}: n={len(cap)} pages={pg} err={err}")
    print("   ", bases[:10])

with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("\nwritten:", OUT)