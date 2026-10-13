"""probe-r104-unused-census.py — RUN 104: sweep-11's registered
unused-class census (which camel literals exclude exactly one
inside-reading id; the r103 handoff's §4 leg 2). Pure compute on the
committed bytes + TWO live probes:

(1) the unused-class ids (2 in-org) + WHERE each sits in the law's
    read-sets: visible-at which letter-forms of which version token
    (the r103 find: the qwen unused id is snake-visible, camel-gated).
(2) LIVE: 'unused_qwen_3' / 'unused' / 'unused_llama_3' — the prefix
    arm's own carriers (does the unused prefix read its own two?)
"""
import json
import os
import re
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
ORG = "introspection-auditing"
SPLIT = re.compile(r"[_.\- ]")


def units(basename):
    return [u for u in SPLIT.split(basename.lower()) if u]


def pred_visible(basename, token):
    us = units(basename)
    q = (token or "").strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def _crawl(base, max_pages=4):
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


cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
unused = sorted(i.split("/", 1)[1] for i in ids
                if i.split("/", 1)[1].lower().startswith("unused"))

out = {"run": 104, "leg": "the unused-class census (sweep-11 leg 2)",
       "unused_ids": unused,
       "unused_units": {u: units(u) for u in unused},
       "form_visible_matrix": {}}
for u in unused:
    out["form_visible_matrix"][u] = {
        tok: pred_visible(u, tok)
        for tok in ("Qwen3", "qwen_3", "qwen_3_", "Llama3", "llama_3",
                    "llama_3_", "unused", "unused_qwen_3", "unused_llama_3")}

for tok in ("unused", "unused_qwen_3", "unused_llama_3"):
    s, pages, err = _crawl("https://huggingface.co/api/models?author="
                           + ORG + "&search=" + urllib.parse.quote(tok)
                           + "&full=false&limit=1000", max_pages=3)
    out[tok] = {"search_count": len(s), "org_n": len(s & ids),
                "non_org_n": len(s - ids), "pages": pages, "err": err,
                "captured_ids_org": sorted(s & ids)}
with open(os.path.join(RESULTS, "r104-unused-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print("unused ids:", unused)
print(json.dumps(out["form_visible_matrix"], indent=1))
for tok in ("unused", "unused_qwen_3", "unused_llama_3"):
    print(f"{tok!r}: obs {out[tok]['search_count']} "
          f"org {out[tok]['org_n']}")
print("unused captures:",
      {tok: out[tok]["captured_ids_org"]
       for tok in ("unused_qwen_3", "unused_llama_3")})