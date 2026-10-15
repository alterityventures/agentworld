"""probe-r125-needles.py — the D75 whitespace-rule probe: pin EVERY planned
needle of the sweep-27 clone against the parent's LIVE BYTES (the r124
draft-review precedent: five stale-needle classes died here at zero cost).
Read-only. Prints needle -> count for every transform planned."""
import os

HERE = '/Users/curtisfox/agentworld/sources/battery-runner'
P = os.path.join(HERE, 'watch-sweep26-r123.py')
src = open(P, encoding='utf-8').read()

needles = [
    # --- section 1: result-file renames ---
    ('r123-watch-sweep26.json', None),
    ('"r123-headline.json"', None),
    ('"r122-watch-sweep25.json"', None),
    # --- section 2: counters ---
    ('"sweep_n": 26,', None),
    ('"maintenance_read_n": 20,', None),
    ('"run": 123,', None),
    # --- section 3: the r122 chain-load block (anchor for the r123 insert) ---
    ('    r122_sw = json.load(open(os.path.join(RESULTS,\n'
     '                                          "r122-watch-sweep25.json")))\n', None),
    # --- section 4: epoch chain r122 blocks ---
    ('    epoch_r122 = r122_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', None),
    ('    epoch_set_equal_r122 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r122)\n', None),
    ('                         and epoch_set_equal_r122)\n', None),
    # --- section 5: tokenhead r122 ---
    ('        and thd[t]["set_equal_vs_r122"]\n'
     '        for t in TOKENHEAD_DIRECT)', None),
    ('    thd_r117 = r117_sw["tokenhead_direct"]\n', None),
    ('    thd_r118 = r118_sw["tokenhead_direct"]\n', None),
    ('        set_eq_122 = (sorted(s_ids)\n'
     '                      == thd_r122[tok]["captured_ids_full"])\n', None),
    ('                    "set_equal_vs_r122": set_eq_122}\n', None),
    # --- section 6: new_legs r122 dict (insert anchor) ---
    ('    new_legs_r122_equal = {\n'
     '        tok: (disc[tok]["captured_ids_full"]\n'
     '              == r122_sw["sweep15_certificate_legs"][tok]\n'
     '              ["captured_ids_full"])\n'
     '        for tok in new_legs}\n', None),
    # --- section 7: full-OUT junction ---
    ('           "new_legs_r122_set_equal": new_legs_r122_equal,\n'
     '           "tokenhead_direct": thd,\n', None),
    # --- section 8: headline junction ---
    ('        "new_legs_r122_set_equal": new_legs_r122_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', None),
    # --- section 9: headline tokenhead summary tail ---
    ('                                 "set_equal_vs_r122":\n'
     '                                     v["set_equal_vs_r122"]}\n'
     '                             for k, v in thd.items()},\n', None),
    # --- section 10: comments/labels ---
    ('the sweep-26 fire (the FIFTEENTH chain', None),
    ('    # (h) SWEEP-26 CERTIFICATE captures (the FIFTEENTH reading: set-equal\n'
     '    # vs all FOURTEEN prior chains)\n', None),
    ('L4 search-route (sweep-26 certificate leg)', None),
    ('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the FIFTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122 FOURTEEN-chain\n'
     '    # certificate)\n', None),
    ('print("SWEEP-26 CRAWL COMPLETE', None),
    # --- section 11: MAINTENANCE out-form block ---
    ('"MAINTENANCE form (the FIFTEENTH reading vs the "\n'
     '                    "fourteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122 "\n'
     '                    "certificate) "\n', None),
    ('the r123 registered sweep-26 form', None),
    ("the D74 rule's TENTH ORDINARY exercise ", None),
    ('+ the 2_epoch chain (NINETEENTH reading)', None),
    # --- section 12: hole rider ---
    ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the SIXTEENTH independent derivation', None),
    ('"re-derived on THIS run\'s live L1 \u2014 the SIXTEENTH "\n'
     '                 "independent derivation)"', None),
    ('"SIXTEENTH derivation) + the naming-era leg at BOTH "', None),
    # --- other structural censuses ---
    ('&page=N', None),
    ('def _crawl(base, max_pages=10):', None),
    ('link.split("<")[1].split(">")[0]', None),
    ('def _fold_cs', None),
    ('\u2014', None),
]

for nd, _ in needles:
    n = src.count(nd)
    flag = 'OK' if n >= 1 else 'MISS'
    print(f'{flag} {n:2d}  {nd[:70]!r}')

# post-rename expectation: after renames the child must have
# '"r122-watch-sweep25.json"' count 1 -> then insert r123 chain-load reads
# the r123 file by name (inserted), so the final child carries
# 'r124-watch-sweep27.json' twice (write target + inserted-chain read? NO --
# the chain read reads r123-watch-sweep26.json; the child writes r124-*.)
print()
print('---- byte geometry ----')
print('docstring spans chars:', src.find('"""') , '..',
      src.find('"""', src.find('"""') + 3) + 3)
print('em-dash total:', src.count('\u2014'))
print('headline junction context (chars):')
i = src.find('        "new_legs_r122_set_equal": new_legs_r122_equal,')
print(src[i:i + 140])