"""face-table-r102.py — RUN 102: the per-leg fit table for every
candidate + the unit-prefix law — named per leg where each fails,
so the LAW REVISION is a table not a shrug. Zero fetches.
"""
import json
import os
import re
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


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
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))

SPLIT = re.compile(r"[_.\- ]")


def fold(s):
    for ch in "_.- ":
        s = s.replace(ch, "")
    return s


def units(lo):
    return [u for u in SPLIT.split(lo) if u]


def m_first_token(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    q = qs[0] if qs else ""
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def m_allprefix(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    return all(any(u2.startswith(q) for u2 in us) for q in qs)


def m_stream(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    qi = 0
    for j, u2 in enumerate(us):
        if qi < len(qs) and "".join(us[j:]).startswith(qs[qi]):
            qi += 1
    return qi == len(qs)


def m_last(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    q = qs[-1] if qs else ""
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


CANDS = {"law": lambda b, t: law.visible("x/" + b, t)
         if "/" not in b else law.visible(b, t),
         "first_token": m_first_token,
         "allprefix": m_allprefix,
         "ordered_stream": m_stream,
         "last_token": m_last}

rows = {}
for tok in dict.fromkeys(list(sw["second_face"].keys())
                         + list(sw["law_fit"].keys())):
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["law_fit"][tok]["obs"])
    preds = {}
    for cname, fn in CANDS.items():
        preds[cname] = sum(1 for i in ids
                           if fn(i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, **preds,
                 "exact": [c for c, p in preds.items() if p == obs]}

out = {"run": 102, "rows": rows}
with open(os.path.join(RESULTS, "r102-face-table.json"), "w") as f:
    json.dump(out, f, indent=1)

hdr = f"{'leg':24s} {'obs':>6s} {'law':>6s} {'1st':>6s} {'allp':>6s} " \
      f"{'ord':>6s} {'last':>6s}  exact-by"
print(hdr)
for tok, r in rows.items():
    print(f"{tok!r:24s} {r['obs']:>6d} {r['law']:>6d} "
          f"{r['first_token']:>6d} {r['allprefix']:>6d} "
          f"{r['ordered_stream']:>6d} {r['last_token']:>6d}  "
          f"{','.join(r['exact']) or '-'}")