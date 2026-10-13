"""probe-r104-camel-llama.py — RUN 104: sweep-11's registered camel-gate
discriminator leg — the pair's SECOND model family ('Llama3' vs
'llama_3'). The r103 camel-pair form, cloned exactly (bytes-first preds
BEFORE any live fetch; full captures persisted — the D39 rule).

REGISTERED PREDICTION (from bytes, r104 probe pre-derivation): the llama
org carries ZERO camel-'Llama3'-prefixed units, so the law's
visible_set for BOTH forms is the SAME 2,262-set — the camel-gate law's
pred says set-identical here (the gate has no camel carriers to gate);
the QWEN pair re-reads for drift ('Qwen3' 2613, 'qwen_3' 2779 pinned).
Falsifier-of-the-camel-gate-law's-negative-instance-shape: if the LIVE
'Llama3' read departs the live 'llama_3' read at a NON-empty delta, the
gate fired where the law predicted a closed pair.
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

PAIR = ("Llama3", "llama_3")
QPAIR = ("Qwen3", "qwen_3")  # drift re-read (the r103 pins)
PRED = {tok: pred_unit_prefix(ids, tok) for tok in PAIR + QPAIR}

out = {"run": 104,
       "leg": "the camel-llama pair (sweep-11 leg 1) + the qwen drift re-read",
       "bytes_pred_unit_prefix": PRED,
       "camel_llama_ids_in_org": sorted(
           i for i in ids if re.match(r".*Llama3", i))[:10],
       "camel_llama_n_in_org": sum(1 for i in ids if "Llama3" in i)}
for tok in PAIR + QPAIR:
    s, pages, err = _crawl("https://huggingface.co/api/models?author="
                           + ORG + "&search=" + urllib.parse.quote(tok)
                           + "&full=false&limit=1000")
    org_n = len(s & ids)
    out[tok] = {"search_count": len(s), "org_n": org_n,
                "non_org_n": len(s - ids), "pages": pages, "err": err,
                "captured_ids_org": sorted(s & ids),   # PERSISTED (D39)
                "match_pred": org_n == PRED[tok]}
with open(os.path.join(RESULTS, "r104-camel-llama.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: v for k, v in out.items()
                  if k not in PAIR + QPAIR
                  or not isinstance(v, dict)}, indent=1))
for tok in PAIR + QPAIR:
    print(f"{tok!r}: obs {out[tok]['search_count']} "
          f"pred {PRED[tok]} match {out[tok]['match_pred']}")
print("llama pair set-identical:",
      out["Llama3"]["captured_ids_org"] == out["llama_3"]["captured_ids_org"])