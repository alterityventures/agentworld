"""probes-shape-r102.py — RUN 102: the discriminating probes the
face-table's gaps name. The legs that broke EVERY candidate get
read at finer grain: what did the route ACTUALLY return for
'qwen_3_' (2779), 'qwen_2_5_' (227), 'qwen_2' (2580), '2_5' (490)?
The sweep json carries only :12 samples — the decomposition needs
FULL captures. ONE fetch per unresolved leg (the d25-class rule;
each recorded). Also the 'qwen2_5' needle (22) and 'phi' variants.

The census: per captured leg, the FAMILY census of the returned
ids by leading-unit shape, + membership vs each candidate set (the
route's ACTUAL semantics is named by the captures, not guessed).
"""
import json
import os
import re
import urllib.parse
import urllib.request
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r102-shape-probes.json")

AUTHOR = "introspection-auditing"
LEG_TOKENS = ["qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_", "phi"]
# NOTE 'phi' (no _3_) added: the philosophy legs' carrier token — the
# 6 phi_3_ ids were ALL 'philosophy' ids; probe the WORD itself.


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


out = {"run": 102,
       "basis": "ONE full capture per unresolved second-face leg; the "
                "family census named from the captures themselves",
       "legs": {}}
for tok in LEG_TOKENS:
    cap, pg, err = _crawl(
        "https://huggingface.co/api/models?author=" + AUTHOR + "&search="
        + urllib.parse.quote(tok) + "&full=false&limit=1000", max_pages=5)
    bases = sorted(i.split("/", 1)[1] for i in cap)
    # leading-unit census: the FIRST unit of each captured id
    lead = collections.Counter()
    for b in bases:
        lo = b.lower()
        first = re.split(r"[_.\- ]", lo)[0]
        lead[first] += 1
    out["legs"][tok] = {
        "token": tok, "search_count": len(cap), "pages": pg, "err": err,
        "lead_unit_census_top": dict(lead.most_common(12)),
        "lead_distinct": len(lead),
        "samples": bases[:14],
        "last_samples": bases[-14:]}
    print(f"== {tok!r}: n={len(cap)} pages={pg} err={err}")
    print("   lead:", dict(lead.most_common(10)))

with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("\nwritten:", OUT)