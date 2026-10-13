"""decomp-face-r102.py — RUN 102: the SECOND-FACE set decomposed
(d25 form: one captured set, one committed prediction set; the
deltas named per id-class). Pure compute over the committed sweep
record + census — ZERO further fetches beyond the sweep's own
(the sweep json carries the id samples only to :12/:40, so the
DECOMPOSITIONS of every DEPARTS leg need the full captured sets:
re-fetched here — the census below records each one; ONE fetch per
DEPARTS leg, each bounded max_pages=4).

The registered decomposition axes per leg:
  - extra vs the unit-prefix set = the merge-face reach (if the
    r101 llama pattern: the extra ids fold-start at an EARLIER
    unit than the query's own span).
  - missing vs the unit-prefix set = the under-reach (if the
    route is NOT even a substring merge).
Both named per id; the klass census counts the shapes.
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
OUT = os.path.join(RESULTS, "r102-second-face-decomp.json")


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
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])  # live BY the sweep's own 0/0 L1 leg

sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
dep_legs = [k for k, v in sw["second_face"].items()
            if v["face_read"] == "DEPARTS"]

AUTHOR = "introspection-auditing"
out = {"run": 102,
       "basis": ("the sweep's OWN 0/0 L1 leg live-certifies the r93 "
                 "baseline; ONE capture fetch per DEPARTS leg (each "
                 "recorded here); the rest pure compute"),
       "zero_l1_certified": (sw["org"]["n_new"] == 0
                             and sw["org"]["n_gone"] == 0),
       "legs": {}}

for tok in dep_legs:
    cap, pg, err = _crawl(
        "https://huggingface.co/api/models?author=" + AUTHOR + "&search="
        + urllib.parse.quote(tok) + "&full=false&limit=1000", max_pages=4)
    vis = law.visible_set(ids, tok)
    extra = cap & ids - vis
    missing = vis - cap
    nonorg = cap - ids

    SPLIT = re.compile(r"[_.\- ]")

    def klass(iid, tok):
        lo = tok.strip().lower()
        for ch in "_.- ":
            lo = lo.replace(ch, "")
        base = iid.split("/", 1)[1].lower()
        us = [u for u in SPLIT.split(base) if u]
        # where does the folded q first appear as a SUBSTRING?
        stream = "".join(us)
        pos = stream.find(lo)
        jpos = None
        if pos >= 0:
            acc = 0
            for j, u in enumerate(us):
                if acc <= pos < acc + len(u) or acc == pos:
                    jpos = j
                    break
                acc += len(u)
        head_note = (f"match-starts-unit{jpos}-of-{len(us)}"
                     if jpos is not None else "folded-substring-no-unit")
        return head_note

    extra_rows = sorted(extra)
    klasses = collections.Counter()
    klass_samples = {}
    for i in extra_rows:
        k = klass(i, tok)
        klasses[k] += 1
        klass_samples.setdefault(k, i)
    out["legs"][tok] = {
        "capture_n": len(cap), "pages": pg, "err": err,
        "pred_unit_prefix": len(vis),
        "extra_n": len(extra), "missing_n": len(missing),
        "non_org_n": len(nonorg),
        "non_org_named": sorted(nonorg)[:12],
        "extra_klass_census": dict(klasses),
        "extra_klass_samples": klass_samples,
        "extra_sample": extra_rows[:12],
        "missing_sample": sorted(missing)[:12]}

with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("r102-second-face-decomp written")
for tok, v in out["legs"].items():
    print(f"\n== {tok!r}: cap {v['capture_n']} pred {v['pred_unit_prefix']}"
          f" extra {v['extra_n']} missing {v['missing_n']} nonorg"
          f" {v['non_org_n']} err {v['err']}")
    print("   klasses:", v["extra_klass_census"])
    print("   samples:", v["extra_sample"][:6])
    print("   klass-samples:", v["extra_klass_samples"])