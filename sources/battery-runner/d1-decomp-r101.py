"""scratch-d1-census.py — RUN 101: the D1 +100 decomposition (the d25
rule applied at the D1 leg). Live listing came home in the sweep
record's org block ONLY as counts, so this instrument RE-FETCHES the
one leg it decomposes (the registered d25-class form: decomposition
needs the ids; ONE fetch, recorded). Then pure compute: law-set minus
capture = the extra ids, classified per id.

Run modes: __main__ (1) fetches 'llama_3_3_70b_' at max_pages=4
(ONE fetch, written here); (2) loads the law module + the LIVE ids
from r101-watch-sweep8.json's own L1 record? — the sweep json carries
only counts, so the LIVE full set is re-derived from the r93 baseline
+ the org record's n_new/n_gone == (0,0) CERTIFICATE: when L1 reads
0/0 the baseline IS the live set (the registered band's meaning —
that is what the consecutive certificate certifies). So: pure compute
on the committed r93 bytes, with the sweep's own 0/0 leg as the
live-equality certificate. No second fetch needed beyond the capture.
"""
import json
import os
import urllib.parse
import urllib.request
import importlib.machinery
import importlib.util

HERE = os.path.expanduser("~/agentworld/sources/battery-runner")
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r101-d1-decomp.json")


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


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    if _spec is None or _spec.loader is None:
        raise ImportError(f"cannot load spec for {stem}")
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


if __name__ == "__main__":
    sw = json.load(open(os.path.join(RESULTS,
                                     "r101-watch-sweep8.json")))
    zero_l1 = (sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0)
    cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
    ids = set(cur["unique_ids"])  # the live set BY THE 0/0 CERTIFICATE
    law = _lg_load("search-law-r100")

    cap, pages, err = _crawl(
        "https://huggingface.co/api/models?author="
        "introspection-auditing&search="
        + urllib.parse.quote("llama_3_3_70b_")
        + "&full=false&limit=1000", max_pages=4)

    vis = law.visible_set(ids, "llama_3_3_70b_")
    extra = cap - vis
    missing = vis - cap  # the law-predicted-but-unreturned side

    def klass(iid):
        import re as _re
        base = iid.split("/", 1)[1]
        us = [u for u in _re.split(r"[_.\- ]", base.lower()) if u]
        reasons = []
        jpos = [j for j, u in enumerate(us) if u == "llama"]
        if not jpos:
            reasons.append("no llama unit: " + "/".join(us[:4]))
        else:
            j = jpos[0]
            stream = "".join(us[j:])
            if not stream.startswith("llama3370b"):
                reasons.append(f"unit{j}=llama but stream-prefix "
                               f"!= llama3370b ({stream[:18]})")
            if j > 0:
                reasons.append("prefix-units: " + "+".join(us[:j]))
        return reasons

    extra_rows = []
    for i in sorted(extra):
        extra_rows.append({"id": i.split("/", 1)[1],
                           "klass": klass(i)})
    out = {"basis": "ONE decomposition fetch (the d25 rule) + pure "
                    "compute on the committed r93 bytes, live-equality "
                    "certified BY THE SWEEP'S OWN 0/0 L1 LEG",
           "zero_l1_certified": zero_l1,
           "capture_n": len(cap), "pages": pages, "err": err,
           "law_pred_n": len(vis), "extra_n": len(extra),
           "missing_n": len(missing),
           "missing": sorted(missing)[:40],
           "extra_rows": extra_rows}
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("d1-decomp written:", OUT)
    print(json.dumps({"capture": len(cap), "law_pred": len(vis),
                      "extra": len(extra), "missing": len(missing),
                      "zero_l1": zero_l1}, indent=1))
    from collections import Counter
    kc = Counter(r["klass"][0] if r["klass"] else "UNCLASSIFIED"
                 for r in extra_rows)
    print("klass census:", dict(kc))
    for r in extra_rows[:12]:
        print(" ", r["id"], "->", r["klass"])