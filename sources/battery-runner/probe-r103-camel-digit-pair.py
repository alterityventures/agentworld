"""probe-r103-camel-digit-pair.py — RUN 103: the sweep-10 registered
discriminator leg — the camel digit-LETTER pair ('Qwen3' vs 'qwen_3' /
the camel form's inside-digit read). Live capture + set-persistence +
the law-table predictions derived from committed bytes FIRST.

The r102 digit-token shape [mine]: qwen_3_'s camel-171 extra = the
folded camel unit 'qwen3'-INSIDE read ('3'-inside-a-unit that alpha
'mixed' queries never open). The pair here decides whether the
digit-token's inside-arm is (i) LETTER-arm-gated (the camel unit's
own 'qwen3' fold makes 'qwen_3' an inside-read) and (ii) whether the
camel-LITERAL 'Qwen3' (a unit-start, prefix-visible per the r100 law)
reads exactly the camel carriers (the two-fold law's camel class).
"""
import json
import os
import re
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
ORG = "introspection-auditing"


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


# ---- BYTES-FIRST predictions (the pre-incident form) ----
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
SPLIT = re.compile(r"[_.\- ]")


def units(basename):
    return [u for u in SPLIT.split(basename.lower()) if u]


def pred_unit_prefix(ids, token):
    q = token.strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    n = 0
    for i in ids:
        us = units(i.split("/", 1)[1])
        if any("".join(us[j:]).startswith(q) for j in range(len(us))):
            n += 1
    return n


PRED = {tok: pred_unit_prefix(ids, tok) for tok in ("Qwen3", "qwen_3")}

# the camel-171's own committed carriers (r102-leg 'qwen_3_' extra set
# decomposition: the camel unit members whose fold contains 'qwen3')
camel_qwen3 = {i for i in ids
               if any(u == "qwen3" or "qwen3" in u
                      for u in units(i.split("/", 1)[1])
                      ) and i.split("/", 1)[1][0] == "Q"}

out = {"run": 103, "leg": "the camel digit-letter pair (sweep-10 leg 1)",
       "bytes_pred_unit_prefix": PRED,
       "camel_qwen3_unit_class_n": len(camel_qwen3),
       "camel_qwen3_samples": sorted(camel_qwen3)[:8]}
for tok in ("Qwen3", "qwen_3"):
    s, pages, err = _crawl("https://huggingface.co/api/models?author="
                           + ORG + "&search=" + urllib.parse.quote(tok)
                           + "&full=false&limit=1000")
    org_n = len(s & ids)
    out[tok] = {"search_count": len(s), "org_n": org_n,
                "non_org_n": len(s - ids), "pages": pages, "err": err,
                "captured_ids_org": sorted(s & ids),   # PERSISTED (D39)
                "match_pred": org_n == PRED[tok]}
with open(os.path.join(RESULTS, "r103-camel-pair.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: v for k, v in out.items()
                  if k not in ("Qwen3", "qwen_3")
                  or not isinstance(v, dict)}, indent=1))
for tok in ("Qwen3", "qwen_3"):
    print(f"{tok!r}: obs {out[tok]['search_count']} pred {PRED[tok]} "
          f"match {out[tok]['match_pred']}")