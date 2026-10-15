"""probe-r126-needles.py — the r121 whitespace rule's probe leg, run 126:
every clone transform's needle pinned against watch-sweep27-r124.py's
LIVE READ BYTES at its expected count BEFORE the clone runs (the
paste-from-render class excluded by construction: needles composed from
probe output, never re-typed from memory). Run BEFORE clone authoring."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')
SRC = os.path.join(HERE, 'watch-sweep27-r124.py')
src = open(SRC, encoding='utf-8').read()

needles = [
    # section 1: result-file renames (write targets)
    ('r124-watch-sweep27.json', 2),
    ('"r124-headline.json"', 1),
    # section 2: counters
    ('"sweep_n": 27,', 1),
    ('"maintenance_read_n": 21,', 1),
    ('"run": 124,', 1),
    # section 3: the r123 chain-load block (the 2-line form, byte-exact;
    # the r124-sw load is the INSERT after it — expect 0 in the parent)
    ('    r123_sw = json.load(open(os.path.join(RESULTS,\n'
     '                                          '
     '"r123-watch-sweep26.json")))\n', 1),
    ('    r124_sw = json.load(open(os.path.join(RESULTS,\n'
     '                                          '
     '"r124-watch-sweep27.json")))\n', 0),
    # section 4: epoch chain
    ('    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 0),
    ('    epoch_r123 = r123_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1),
    ('    epoch_set_equal_r123 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r123)\n', 1),
    ('                         and epoch_set_equal_r123)\n', 1),
    # section 5: tokenhead
    ('    thd_r123 = r123_sw["tokenhead_direct"]\n', 1),
    ('    thd_r123_owners = 1  # r123 rides the same record dict\n', 1),
    ('        set_eq_123 = (sorted(s_ids)\n'
     '                      == thd_r123[tok]["captured_ids_full"])\n', 1),
    ('                    "set_equal_vs_r123": set_eq_123}\n', 1),
    ('        and thd[t]["set_equal_vs_r123"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1),
    # section 6: new_legs r123 block
    ('    new_legs_r123_equal = {\n'
     '        tok: (disc[tok]["captured_ids_full"]\n'
     '              == r123_sw["sweep15_certificate_legs"][tok]\n'
     '              ["captured_ids_full"])\n'
     '        for tok in new_legs}\n', 1),
    # section 7: full-OUT new-legs junction
    ('           "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '           "tokenhead_direct": thd,\n', 1),
    # section 8: headline new-legs junction
    ('        "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1),
    # section 9: headline tokenhead summary pair (the parent's LAST pair)
    ('                                 "set_equal_vs_r122":\n'
     '                                     v["set_equal_vs_r122"],\n'
     '                                 "set_equal_vs_r123":\n'
     '                                     v["set_equal_vs_r123"]}\n'
     '                             for k, v in thd.items()},\n', 1),
    # section 10: comments/labels
    ('the sweep-27 fire (the SIXTEENTH chain', 1),
    ('    # (h) SWEEP-27 CERTIFICATE captures (the SIXTEENTH reading: '
     'set-equal\n    # vs all FIFTEEN prior chains)\n', 1),
    ('L4 search-route (sweep-27 certificate leg)', 1),
    ('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SIXTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123 FIFTEEN-chain\n'
     '    # certificate)\n', 1),
    ('print("SWEEP-27 CRAWL COMPLETE', 1),
    # section 11: form/out prose
    ('"MAINTENANCE form (the SIXTEENTH reading vs the "\n'
     '                    "fifteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123 "\n'
     '                    "certificate) "\n', 1),
    ('the r124 registered sweep-27 form', 1),
    ("the D74 rule's ELEVENTH ORDINARY exercise ", 1),
    ('+ the 2_epoch chain (TWENTIETH reading)', 1),
    # section 12: hole rider
    ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the SEVENTEENTH '
     'independent derivation', 1),
    ('"re-derived on THIS run\'s live L1 \u2014 the SEVENTEENTH "\n'
     '                 "independent derivation)"', 1),
    ('"SEVENTEENTH derivation) + the naming-era leg at BOTH "', 1),
    # docstring tail needles (for the wholesale re-author post-state)
    ('SWEEP 27 (the TWENTY-FIRST maintenance read; $0) \u2014 the r124 '
     'registered\nform, cloned from watch-sweep26-r123.py by the D68 '
     'registered clone rule', 1),
    # em-dash census expectation
    ('\u2014', 11),
]
missing = []
for needle, exp in needles:
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((needle[:70], n, exp))
    print(f"{flag} {n} (expect {exp}) {needle[:70]!r}")

import py_compile
py_compile.compile(SRC, doraise=True)
print("\npy_compile OK (parent)")
if missing:
    raise SystemExit(f"NEEDLE PROBE RED: {missing}")
print("NEEDLE PROBE GREEN: all", len(needles), "needles at expected counts")