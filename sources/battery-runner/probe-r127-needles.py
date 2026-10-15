"""probe-r127-needles.py — the r121 whitespace rule's probe leg, run 127:
every clone transform's needle pinned against watch-sweep28-r125.py's
LIVE READ BYTES at its expected count BEFORE the clone runs. Run 127's
D86 discipline: the probe asks the PARENT for what IS (the to-be-inserted
r125_sw blocks expect 0 IN THE PARENT — the parent's present state, not
the child's future). Also emits repr() diagnostics for the em-dash sites
so the byte form is probed, never assumed."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')
SRC = os.path.join(HERE, 'watch-sweep28-r125.py')
src = open(SRC, encoding='utf-8').read()

EMD = chr(0x2014)

# ---- repr diagnostics: the em-dash sites' true byte forms ----
for tag, probe in [
        ('(a)-comment em?', 'ORG CERTIFICATE (L1) '),
        ('hole (i) comment', 'THE HOLE-CONSENSUS RIDER '),
        ('hole layer label', "re-derived on THIS run's live L1 "),
        ('P0 refuses em?', 'or the fire REFUSES '),
]:
    idx = src.find(probe)
    print(f"DIAG {tag}: {src[idx:idx+90]!r}")
print("total em-dash (real U+2014) count:", src.count(EMD))
print("literal backslash-u2014 text count:", src.count('\\u2014'))

needles = [
    # section 1: result-file renames (write + print targets)
    ('r125-watch-sweep28.json', 2),
    ('"r125-headline.json"', 1),
    # section 2: counters
    ('"sweep_n": 28,', 1),
    ('"maintenance_read_n": 22,', 1),
    ('"run": 125,', 1),
    # section 3: the r124 chain-load block (byte-exact 2-line form;
    # the r125_sw load is the INSERT after it — 0 in the parent, the
    # parent's present state per D86)
    ('    r124_sw = json.load(open(os.path.join(RESULTS,\n'
     '                                          '
     '"r124-watch-sweep27.json")))\n', 1),
    ('    r125_sw = json.load(open(os.path.join(RESULTS,\n'
     '                                          '
     '"r125-watch-sweep28.json")))\n', 0),
    # section 4: epoch chain
    ('    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1),
    ('    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 0),
    ('    epoch_set_equal_r124 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r124)\n', 1),
    ('                         and epoch_set_equal_r124)\n', 1),
    ('                         and epoch_set_equal_r125)\n', 0),
    # section 5: tokenhead
    ('    thd_r124 = r124_sw["tokenhead_direct"]\n', 1),
    ('    thd_r125 = r125_sw["tokenhead_direct"]\n', 0),
    ('    thd_r124_owners = 1  # r124 rides the same record dict\n', 1),
    ('        set_eq_124 = (sorted(s_ids)\n'
     '                      == thd_r124[tok]["captured_ids_full"])\n', 1),
    ('                    "set_equal_vs_r124": set_eq_124}\n', 1),
    ('        and thd[t]["set_equal_vs_r124"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1),
    # section 6: new_legs r124 block (4 lines)
    ('    new_legs_r124_equal = {\n'
     '        tok: (disc[tok]["captured_ids_full"]\n'
     '              == r124_sw["sweep15_certificate_legs"][tok]\n'
     '              ["captured_ids_full"])\n'
     '        for tok in new_legs}\n', 1),
    ('    new_legs_r125_equal = {\n'
     '        tok: (disc[tok]["captured_ids_full"]\n'
     '              == r125_sw["sweep15_certificate_legs"][tok]\n'
     '              ["captured_ids_full"])\n'
     '        for tok in new_legs}\n', 0),
    # section 7: full-OUT new-legs junction
    ('           "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '           "tokenhead_direct": thd,\n', 1),
    # section 8: headline new-legs junction
    ('        "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1),
    # section 9: headline tokenhead summary pair (the parent's LAST pair)
    ('                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"]}\n'
     '                             for k, v in thd.items()},\n', 1),
    # section 10: comments/labels
    ('the sweep-28 fire (the SEVENTEENTH chain', 1),
    ('    # (h) SWEEP-28 CERTIFICATE captures (the SEVENTEENTH reading: '
     'set-equal\n'
     '    # vs all SIXTEEN prior chains)\n', 1),
    ('L4 search-route (sweep-28 certificate leg)', 1),
    ('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SEVENTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 SIXTEEN-chain\n'
     '    # certificate)\n', 1),
    ('print("SWEEP-28 CRAWL COMPLETE', 1),
    # section 11: form/out prose
    ('"MAINTENANCE form (the SEVENTEENTH reading vs the "\n'
     '                    "sixteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 "\n'
     '                    "certificate) "\n', 1),
    ('the r125 registered sweep-28 form', 1),
    ("the D74 rule's TWELFTH ORDINARY exercise ", 1),
    ('+ the 2_epoch chain (TWENTY-FIRST reading)', 1),
    # section 12: hole rider (the two EMD forms probed explicitly)
    ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the EIGHTEENTH '
     'independent derivation', 1),
    ("re-derived on THIS run's live L1 " + EMD + ' the EIGHTEENTH "', 1),
    ('"EIGHTEENTH derivation) + the naming-era leg at BOTH "', 1),
    # docstring pre-state needles (for the wholesale re-author boundary)
    ('SWEEP 28 (the TWENTY-SECOND maintenance read; $0)', 1),
    ('capture rides the prior-reading side', 1),
    # pagination / structure needles
    ('def _crawl(base, max_pages=10):', 1),
    ('link.split("<")[1].split(">")[0]', 1),
    ("'rel=\"next\"'", 1),
    ('&page=N', 1),
    # em-dash census expectation (the real U+2014 char)
    (EMD, 11),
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