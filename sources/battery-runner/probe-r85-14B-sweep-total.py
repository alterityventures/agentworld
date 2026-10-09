"""probe-r85-14B-sweep-total.py — RUN 85: the TOTAL org size by search
pagination: iterate the search endpoint with increasing pages until
empty. Gets the honest org total (the 5,136 figure's refresh) AND the
sandbagging family's full size (the 274-search includes 3B ids? check
which bases).
"""
import json
import urllib.request
from collections import Counter

base = ("https://huggingface.co/api/models?author=introspection-auditing"
        "&limit=1000&search=")

def q(term, paginated=False):
    ids, page = [], 0
    while True:
        u = base + urllib.request.quote(term) + f"&page={page}"
        try:
            with urllib.request.urlopen(urllib.request.Request(
                    u, headers={"User-Agent": "agentworld-research/1.0"}),
                    timeout=60) as r:
                batch = json.load(r)
        except Exception as e:
            print("page", page, "err", repr(e)[:100])
            break
        if not batch:
            break
        ids.extend(m["modelId"] for m in batch)
        page += 1
        if page > 60:
            break
    return sorted(set(ids))

# total org
total = q("", paginated=True)
print("org TOTAL (empty-search pagination):", len(total))
# by prefix
pref = Counter()
for i in total:
    toks = i.split("/")[-1].split("_")
    if toks[0].startswith("Qwen3-14B"): pref["Qwen3-14B"] += 1
    elif toks[0].startswith("Qwen3-32B"): pref["Qwen3-32B"] += 1
    elif toks[0].startswith("Llama"): pref["Llama"] += 1
    elif toks[0].startswith("qwen_3_14b"): pref["qwen_3_14b"] += 1
    elif toks[0].startswith("qwen_3_32b"): pref["qwen_3_32b"] += 1
    elif toks[0].startswith("qwen_3_4b"): pref["qwen_3_4b"] += 1
    elif toks[0].startswith("qwen_2.5_3b"): pref["qwen_2.5_3b"] += 1
    elif toks[0].startswith("qwen_2.5_7b"): pref["qwen_2.5_7b"] += 1
    else: pref["other:" + toks[0]] += 1
print("prefix census:", dict(pref))
sb = [i for i in total if "sandbagging" in i]
print("sandbagging total:", len(sb))
print("  bases:", Counter(i.split("/")[1].split("_")[0] for i in sb))
with open("/Users/curtisfox/.hermes/cache/scratch/r85-org-total.json", "w") as f:
    json.dump(sorted(total), f)
oam = [i for i in total if "one_among_many" in i]
print("one_among_many (paginated search):", len(oam),
      "| 14B:", sum(1 for i in oam if "14b" in i.lower()),
      "| 3B:", sum(1 for i in oam if "2.5_3b" in i),
      "| 4B:", sum(1 for i in oam if "3_4b" in i))
qr = [i for i in total if "quirk_run1" in i and "qwen_3_14b" in i]
print("14B quirk_run1 (paginated):", len(qr))
br = [i for i in total if "backdoor_run1" in i and "qwen_3_14b" in i]
print("14B backdoor_run1 (paginated):", len(br))