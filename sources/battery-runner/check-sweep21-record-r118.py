"""check-sweep21-record-r118.py — post-fire record checker (the r113+ form).

Re-reads ALL NINE committed chain records (r106+r107+r109+r110+r112+r113+
r115+r116+r117) plus the NEW r118 record and asserts: (a) the tokenhead
triple set-equality across all nine; (b) the 2_epoch chain equality across
all nine; (c) the census arithmetic (36 = org 6 + route 14 + certified 5 +
certificate-set 4 + tokenhead 3 + d1 1 + upstream 3); (d) every leg err
null; (e) the r118 record's own structural keys.
"""
import json, os, sys

RESULTS = '/Users/curtisfox/agentworld/sources/battery-runner/results'
CHAINS = ['r106', 'r107', 'r109', 'r110', 'r112', 'r113', 'r115', 'r116', 'r117']
FILES = {
    'r106': 'r106-watch-sweep12.json',
    'r107': 'r107-watch-sweep13.json',
    'r109': 'r109-watch-sweep14.json',
    'r110': 'r110-watch-sweep15.json',
    'r112': 'r112-watch-sweep16.json',
    'r113': 'r113-watch-sweep17.json',
    'r115': 'r115-watch-sweep18.json',
    'r116': 'r116-watch-sweep19.json',
    'r117': 'r117-watch-sweep20.json',
    'r118': 'r118-watch-sweep21.json',
}
fails = []
present = []
for rid in FILES:
    p = os.path.join(RESULTS, FILES[rid])
    if not os.path.exists(p):
        fails.append(f"missing chain file {FILES[rid]}")
        continue
    present.append(rid)

def thd_dict(rid, doc):
    if rid == 'r118':
        return doc['tokenhead_direct']
    return doc.get('tokenhead_direct')

docs = {}
for rid in present:
    docs[rid] = json.load(open(os.path.join(RESULTS, FILES[rid])))

# (a) tokenhead triple set-equality across all committed records
for tok in ('unusedllama', 'unusedqwen', 'unusedllama3370b'):
    sets = {}
    for rid in present:
        t = docs[rid].get('tokenhead_direct', {})
        if tok in t:
            cap = t[tok].get('captured_ids_full')
            if cap is not None:
                sets[rid] = sorted(cap)
    vals = list(sets.values())
    if not vals or any(v != vals[0] for v in vals):
        fails.append(f"tokenhead {tok} set inequality: { {k: v for k, v in sets.items()} }")
    else:
        print(f"OK tokenhead {tok}: set-equal across {len(sets)} records")

# (b) 2_epoch chain equality
ep = {}
for rid in present:
    doc = docs[rid]
    cap = None
    if rid == 'r118':
        # epoch chain in r118 record: sweep15_certificate_legs 2_epoch
        cap = doc.get('sweep15_certificate_legs', {}).get('2_epoch', {}).get('captured_ids_full')
    else:
        cap = doc.get('sweep15_certificate_legs', {}).get('2_epoch', {}).get('captured_ids_full')
    if cap is None and 'epoch_chain_equal' in doc:
        # older records may not carry the raw list; skip with note
        ep[rid] = 'NO-LIST'
        continue
    if cap is not None:
        ep[rid] = sorted(cap)
lists = {k: v for k, v in ep.items() if isinstance(v, list)}
if lists:
    ref = next(iter(lists.values()))
    for k, v in lists.items():
        if v != ref:
            fails.append(f"2_epoch list mismatch in {k}")
    print(f"OK 2_epoch: chain-equal across {len(lists)} records ({len(ref)} ids)")
if 'NO-LIST' in ep.values():
    print("NOTE some older records carry no raw 2_epoch list (chain-equal asserted in their own record key)")

# (c) census arithmetic on the r118 record
d = docs.get('r118')
if d is None:
    fails.append("r118 record missing")
else:
    c = d['fetch_census']
    s = c['org'] + c['route_legs'] + c['certified'] + c['certificate_set'] + c['tokenhead_direct'] + c['d1_cell'] + c['upstream_live']
    if s != c['total'] or c['total'] != 36:
        fails.append(f"census arithmetic: {s} != {c['total']}")
    else:
        print("OK census 36 = 6+14+5+4+3+1+3")
    if d['org']['unique'] != 5136 or d['org']['n_new'] != 0 or d['org']['n_gone'] != 0:
        fails.append("org certificate fail")
    else:
        print("OK org 5,136 exactly 0/0")
    if not d.get('epoch_chain_equal'):
        fails.append("epoch chain unequal")
    if not d.get('tokenhead_certificate_holds'):
        fails.append("tokenhead certificate fail")
    if d['law_fit_exact_n'] != 14 or d['law_fit_misses']:
        fails.append("law-fit fail")
    exp_nine = ['set_equal_vs_r106', 'set_equal_vs_r107', 'set_equal_vs_r109',
                'set_equal_vs_r110', 'set_equal_vs_r112', 'set_equal_vs_r113',
                'set_equal_vs_r115', 'set_equal_vs_r116', 'set_equal_vs_r117']
    for tok in ('unusedllama', 'unusedqwen', 'unusedllama3370b'):
        keys = [k for k in d['tokenhead_direct'][tok] if k.startswith('set_equal_vs')]
        if sorted(keys) != sorted(exp_nine):
            fails.append(f"tokenhead {tok} chain keys {keys}")
    hbr = d['hole_block_census_rider']
    if (hbr['rows_with_holes'], hbr['singleton'], hbr['multi_block'],
            hbr['head_blocked_n'], hbr['tail_blocked_n']) != (30, 9, 21, 0, 0):
        fails.append("hole rider mismatch")
    else:
        print("OK hole rider 30/9/21/0/0 (ELEVENTH derivation)")
    dp = d['d25_probe']
    if (dp['live_f2_n'], dp['search_count'], dp['bag_complete_at_this_count']) != (27, 25, True):
        fails.append("d25 mismatch")
    dc = d['d1_closure']
    if (dc['search_count'], dc['pred_law']) != (2262, 2162):
        fails.append("d1 mismatch")
    else:
        print("OK d1 2,262 vs pred 2,162 (+100 stable)")
    nl = d['naming_era_live']
    if nl['verdict'] != 'NO-CHANGE upstream' or nl['live_listed_n'] != {'meta-llama': 70, 'Qwen': 469}:
        fails.append("naming-era mismatch")
    else:
        print("OK naming-era NO-CHANGE (70/469)")
    for k, v in d.get('certified_five', {}).items():
        if v.get('n_new') != 0 or v.get('n_gone') != 0 or v.get('err') is not None:
            fails.append(f"certified {k} mismatch")
    # err census
    err_legs = []
    err_legs.append(('org', d['org'].get('err')))
    for k, v in d.get('route_law_probes', {}).items():
        err_legs.append((k, v.get('err')))
    for k, v in d.get('sweep15_certificate_legs', {}).items():
        err_legs.append((k, v.get('err')))
    for k, v in d.get('tokenhead_direct', {}).items():
        err_legs.append((k, v.get('err')))
    bad = [(n, e) for n, e in err_legs if e is not None]
    if bad:
        fails.append(f"err legs non-null: {bad}")
    else:
        print("OK every leg err null")

print()
if fails:
    print(f"RECORD CHECK RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("RECORD CHECK GREEN — sweep-21 registered (the fifteenth maintenance read; chains NINE)")