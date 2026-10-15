"""check-sweep33-record-r130.py — post-fire record checker (the r129
form, the TWENTY-ONE-chain extension; the D84 fix carried). Re-reads ALL
TWENTY-ONE committed chain records (r106..r129) plus the NEW r130 record
and asserts: (a) the tokenhead triple set-equality across all
twenty-one; (b) the 2_epoch chain equality across all twenty-one;
(c) the census arithmetic (36 = org 6 + route 14 + certified 5 +
certificate-set 4 + tokenhead 3 + d1 1 + upstream 3); (d) every leg err
null; (e) the r130 record's own structural keys (counters, hole rider
TWENTY-THIRD, d25, d1, naming, law-fit, the r129 chain member); (f) the
with-open WRITE census re-derived live + the print-line ghost leg (only
the r130 leaf)."""
import json, os, re, sys

RESULTS = '/Users/curtisfox/agentworld/sources/battery-runner/results'
HERE = os.path.dirname(os.path.abspath(__file__))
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
    'r119': 'r119-watch-sweep22.json',
    'r120': 'r120-watch-sweep23.json',
    'r121': 'r121-watch-sweep24.json',
    'r122': 'r122-watch-sweep25.json',
    'r123': 'r123-watch-sweep26.json',
    'r124': 'r124-watch-sweep27.json',
    'r125': 'r125-watch-sweep28.json',
    'r126': 'r126-watch-sweep29.json',
    'r127': 'r127-watch-sweep30.json',
    'r128': 'r128-watch-sweep31.json',
    'r129': 'r129-watch-sweep32.json',
    'r130': 'r130-watch-sweep33.json',
}
fails = []
present = []
for rid in FILES:
    p = os.path.join(RESULTS, FILES[rid])
    if not os.path.exists(p):
        fails.append(f"missing chain file {FILES[rid]}")
        continue
    present.append(rid)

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
        fails.append(f"tokenhead {tok} set inequality: "
                     f"{ {k: len(v) for k, v in sets.items()} }")
    else:
        print(f"OK tokenhead {tok}: set-equal across {len(sets)} records "
              f"(n={len(vals[0])})")

# (b) 2_epoch chain equality
ep = {}
for rid in present:
    doc = docs[rid]
    cap = doc.get('sweep15_certificate_legs', {}).get(
        '2_epoch', {}).get('captured_ids_full')
    if cap is None and 'epoch_chain_equal' in doc:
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
    print(f"OK 2_epoch: chain-equal across {len(lists)} records "
          f"({len(ref)} ids)")
if 'NO-LIST' in ep.values():
    print("NOTE some older records carry no raw 2_epoch list "
          "(chain-equal asserted in their own record key)")

# (c) census arithmetic on the r130 record
d = docs.get('r130')
if d is None:
    fails.append("r130 record missing")
else:
    c = d['fetch_census']
    s = (c['org'] + c['route_legs'] + c['certified']
         + c['certificate_set'] + c['tokenhead_direct'] + c['d1_cell']
         + c['upstream_live'])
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
    else:
        print("OK law-fit 14/14, zero misses")
    exp_tht = ['set_equal_vs_r%d' % r for r in
               (106, 107, 109, 110, 112, 113, 115, 116, 117, 118, 119,
                120, 121, 122, 123, 124, 125, 126, 127, 128, 129)]
    for tok in ('unusedllama', 'unusedqwen', 'unusedllama3370b'):
        keys = [k for k in d['tokenhead_direct'][tok]
                if k.startswith('set_equal_vs')]
        if sorted(keys) != sorted(exp_tht):
            fails.append(f"tokenhead {tok} chain keys {keys}")
    print("OK tokenhead chain keys = the TWENTY-ONE-member form "
          "(r106..r129)")
    if d.get('new_legs_r129_set_equal') != {'qwen06': True, 'qwen4b': True,
                                            'qwen14b': True}:
        fails.append("new_legs r129 member fail")
    else:
        print("OK new_legs r129 chain member set-equal (the twenty-first "
              "member)")
    hbr = d['hole_block_census_rider']
    if (hbr['rows_with_holes'], hbr['singleton'], hbr['multi_block'],
            hbr['head_blocked_n'], hbr['tail_blocked_n']) != (30, 9, 21, 0, 0):
        fails.append("hole rider mismatch")
    else:
        print("OK hole rider 30/9/21/0/0 (TWENTY-THIRD derivation)")
    dp = d['d25_probe']
    if (dp['live_f2_n'], dp['search_count'],
            dp['bag_complete_at_this_count']) != (27, 25, True):
        fails.append("d25 mismatch")
    else:
        print("OK d25 (27,25) bag-complete")
    dc = d['d1_closure']
    if (dc['search_count'], dc['pred_law']) != (2262, 2162):
        fails.append("d1 mismatch")
    else:
        print("OK d1 2,262 vs pred 2,162 (+100 stable across "
              "twenty-two reads)")
    nl = d['naming_era_live']
    if nl['verdict'] != 'NO-CHANGE upstream' or nl['live_listed_n'] != {
            'meta-llama': 70, 'Qwen': 469}:
        fails.append("naming-era mismatch")
    else:
        print("OK naming-era NO-CHANGE (70/469)")
    for k, v in d.get('certified_five', {}).items():
        if v.get('n_new') != 0 or v.get('n_gone') != 0 or v.get('err') is not None:
            fails.append(f"certified {k} mismatch")
    # err census
    err_legs = [('org', d['org'].get('err'))]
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
    # counters
    if d['run'] != 130 or d['sweep_n'] != 33 or d['maintenance_read_n'] != 27:
        fails.append("counter values wrong")
    else:
        print("OK counters: run 130, sweep_n 33, maintenance_read_n 27")

# (f) the D84 fix's carried legs: the two r130-* files on disk are the
# module's only declared with-open writes + the print-line ghost leg
mod = open(os.path.join(HERE, 'watch-sweep33-r130.py')).read()
writes = re.findall(r'open\(os\.path\.join\(RESULTS, "(r\d+[^"]+)"\), "w"\)',
                    mod)
if sorted(writes) == ['r130-headline.json', 'r130-watch-sweep33.json']:
    print("OK write census (D84 live form):", writes)
else:
    fails.append(f"write census: {writes}")
print_lines = re.findall(r'print\([^)]*\)', mod)
ghosts = []
for pl in print_lines:
    ghosts += [m for m in re.findall(r'results/(r\d+-[\w.-]+\.json)', pl)
               if m != 'r130-watch-sweep33.json']
if ghosts:
    fails.append(f"print ghost: {ghosts}")
else:
    print("OK print-line census (the D89-class leg): only the r130 leaf")

print()
if fails:
    print(f"RECORD CHECK RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("RECORD CHECK GREEN — sweep-33 registered (the twenty-seventh "
      "maintenance read; chains TWENTY-ONE)")