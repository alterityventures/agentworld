"""bigram-r102.py — RUN 102: the N-GRAM face — the route as a
per-token SUBSTRING match with the OR/AND over query's '_'-split
tokens, RAW-substring per token (not unit-boundary), and the
token-level AND.

  T_AND_RAW: every q-token ('_'-split) is a raw-substring of the id.
  T_OR_RAW : some q-token is a raw-substring.
Test on all 23 legs.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
SPL1 = re.compile(r"[_.\- ]")


def t_and_raw(b, tok):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    return all(q in b.lower() for q in qs)


def t_or_raw(b, tok):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    return any(q in b.lower() for q in qs)


LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys()) + list(sw["second_face"].keys())))
rows = {}
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    andr = sum(1 for i in ids if t_and_raw(i.split("/", 1)[1], tok))
    orr = sum(1 for i in ids if t_or_raw(i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, "and_raw": andr, "or_raw": orr,
                 "which": ("AND-RAW" if andr == obs else
                           "OR-RAW" if orr == obs else "off")}

out = {"run": 102, "rows": rows}
with open(os.path.join(RESULTS, "r102-bigram-table.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"{'leg':20s} {'obs':>6s} {'andRAW':>7s} {'orRAW':>7s}  which")
for tok, r in rows.items():
    print(f"{tok!r:20s} {r['obs']:>6d} {r['and_raw']:>7d} "
          f"{r['or_raw']:>7d}  {r['which']}")