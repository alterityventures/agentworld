"""read-records-r105.py — READ-ONLY: pull the r104 committed records'
load-bearing fields for the entry's cross-checks (not re-fetching)."""
import json
import os

R = os.path.expanduser(
    "~/agentworld/sources/battery-runner/results")

cl = json.load(open(os.path.join(R, "r104-camel-llama.json")))
print("=== r104-camel-llama.json keys:", sorted(cl.keys()))
print("bytes_pred_unit_prefix:", cl.get("bytes_pred_unit_prefix"))
for k, v in cl.items():
    if isinstance(v, dict):
        print(f"{k}: org_n={v.get('org_n')} "
              f"search_n={v.get('search_count', v.get('n'))}")

uc = json.load(open(os.path.join(R, "r104-unused-census.json")))
print("\n=== r104-unused-census.json")
print("unused_ids:", uc.get("unused_ids"))
if "form_visibility" in uc:
    print("form_visibility:", json.dumps(uc["form_visibility"])[:600])

hc = json.load(open(os.path.join(R, "r104-hole-consensus.json")))
print("\n=== r104-hole-consensus.json")
for k in ("rows_total", "rows_with_holes", "distinct_hole_numbers"):
    print(f"  {k}: {hc.get(k)}")
print("  numbers_in_3plus_rows n:", hc["numbers_in_3plus_rows"]["n"])
print("  singletons:", hc["numbers_in_exactly_1"])
print("  pairs:", hc["numbers_in_exactly_2"])

BL = os.path.expanduser(
    "~/agentworld/sources/paper-as-program/bets-ledger-repaired.json")
if os.path.exists(BL):
    b = json.load(open(BL, encoding="utf-8"))
    rows = b if isinstance(b, list) else b.get("rows", b.get("bets", []))
    print("\n=== bets-ledger-repaired.json rows:", len(rows))
    for rid in ("B-SC4", "B-BM-5", "B-HU-2", "B-WO-2", "B-SA-3"):
        hit = [r for r in rows if r.get("id", r.get("bet_id")) == rid]
        if hit:
            r0 = hit[0]
            print(f"\n  {rid}: state={r0.get('state')}")
            ev = r0.get("state_evidence") or r0.get("evidence") or []
            if ev:
                e0 = ev[0]
                print("   evidence[0]:", json.dumps(e0)[:400])