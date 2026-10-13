"""final-probe-r102.py — RUN 102: the LAST capture leg the semantics
needs — the FULL captured set for the four unresolved second-face
legs, persisted as committed bytes (the r102 shape probe's own
design defect named: it fetched and threw the sets away, keeping
census + samples; this run persists them — ONE fetch per leg,
recorded). THE READ-SET = the semantics' data: with full sets the
law revision is set-arithmetic, not conjecture.

Persisted per leg: the captured org-side id list; the census vs the
unit-prefix law-set (extra/missing + family decomposition).
"""
import json
import os
import re
import urllib.parse
import urllib.request
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r102-readsets.json")

AUTHOR = "introspection-auditing"
LEG_TOKENS = ["qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_"]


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


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])


def fam(b):
    lo = b.lower()
    if re.match(r"llama", lo):
        return "llama-family"
    if re.match(r"qwen_2\.5", lo) or lo.startswith("qwen_2_5"):
        return "qwen_2.5"
    if re.match(r"qwen_3", lo):
        return "qwen_3-snake"
    if re.match(r"qwen3", lo):
        return "qwen3-camel"
    if re.match(r"qwen2", lo):
        return "qwen2-lead"
    if re.match(r"qwen", lo):
        return "qwen-other"
    return "other"


out = {"run": 102,
       "basis": ("the read-set probe: ONE full capture per remaining "
                 "unresolved leg, the captured sets PERSISTED (the "
                 "shape-probe design defect's repair); the law "
                 "revision = set arithmetic on these bytes"),
       "legs": {}}
for tok in LEG_TOKENS:
    cap, pg, err = _crawl(
        "https://huggingface.co/api/models?author=" + AUTHOR + "&search="
        + urllib.parse.quote(tok) + "&full=false&limit=1000", max_pages=5)
    org_cap = {i.split("/", 1)[1] for i in cap
               if i.startswith(AUTHOR + "/")}
    vis = {i.split("/", 1)[1] for i in law.visible_set(ids, tok)}
    extra = org_cap - vis
    missing = vis - org_cap
    out["legs"][tok] = {
        "token": tok, "search_count": len(cap), "pages": pg, "err": err,
        "org_n": len(org_cap),
        "law_pred": len(vis),
        "extra_n": len(extra), "missing_n": len(missing),
        "extra_fam_census": dict(collections.Counter(
            fam(b) for b in extra)),
        "missing_fam_census": dict(collections.Counter(
            fam(b) for b in missing)),
        "extra_sample": sorted(extra)[:16],
        "missing_sample": sorted(missing)[:16],
        "captured_ids": sorted(bases) if (bases := org_cap) else []}
    print(f"== {tok!r}: n={len(cap)} org={len(org_cap)} "
          f"law={len(vis)} extra={len(extra)} missing={len(missing)}")
    print("   extra fams:", out["legs"][tok]["extra_fam_census"])
    print("   missing fams:", out["legs"][tok]["missing_fam_census"])

with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("\nwritten:", OUT)