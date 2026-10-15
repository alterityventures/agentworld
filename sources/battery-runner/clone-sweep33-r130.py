"""clone-sweep33-r130.py — RUN 132: authors watch-sweep33-r130.py by name,
cloned from watch-sweep32-r129.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 SEVENTEENTH ORDINARY EXERCISE (the r131 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 130 = invocation 132 - 1... the register arithmetic per D83:
record run n = the module's own record's "run" field; rows/entries count
INVOCATIONS = record_run + 1 = this run).

THE WHITESPACE RULE (r121) + D86 + D87 + D88 + D89 + D91 (applied at every
transform): needles AND expectations re-derived from the parent's READ
BYTES, never re-typed from memory; post-state checks run on the WRITTEN
child (the D88 rule). No em-dashes added or dropped in any needle
(the census leg rides the gate, expected delta 0).

CLONE TRANSFORMS (30 counted replaces; each disclosed):
  - result-file renames r129-* -> r130-*
  - sweep_n 32 -> 33; maintenance_read_n 26 -> 27; run 129 -> 130
  - the r129 chain-load insert (the TWENTY-FIRST chain member; chains
    GROW, never rewrite: r106..r128 all still load)
  - the epoch chain gains its TWENTY-SIXTH reading + the r129 member
  - the tokenhead triple at the TWENTY-SECOND reading, set-equal vs
    TWENTY-ONE chains (r106..r129)
  - the new-legs set-equal legs gain the TWENTY-FIRST member (r129)
  - the hole rider's TWENTY-THIRD derivation (3 sites, em-dashes
    re-emitted byte-exactly)
  - the naming-era leg at BOTH faces; the d25 rider; the D1 leg
  - D74 ORDINARY EXERCISE (sixteenth -> seventeenth)
  - the print line repaired to the r130 leaf (the D89 census leg holds)
  - THE D89-CLASS INHERITED-PROSE REPAIR (this generation's catch,
    disclosed): the parent's (h) comment sub-line "vs all SEVENTEEN
    prior chains" carried the STALE count (the chains are TWENTY;
    the sub-line predates the r122 chain-growth generations and no
    census form covered it). Repaired IN THE AUTHORING SOURCE as part
    of the (h) comment's counted replace: "vs all TWENTY-ONE prior
    chains" (the child's correct state, probed from the parent's read
    bytes FIRST).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep32-r129.py")
DST = os.path.join(HERE, "watch-sweep33-r130.py")
EMD = "\u2014"

import json
import re

src = open(SRC, encoding="utf-8").read()

# ==== step 0: em-dash census diagnostics on the parent (probe-then-patch) ====
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
doc = src[:doc_end]
body = src[doc_end:]
print(f"parent doc em-dashes: {doc.count(EMD)} | body: {body.count(EMD)} "
      f"| total: {src.count(EMD)}")
assert src.count(EMD) == 11, "parent em census drifted"

# ==== D75 helper: counted replace ====
n_repl = 0


def crep(old, new, expect=1):
    global src, n_repl
    n = src.count(old)
    assert n == expect, (
        f"D75 counted-replace failed: {n} != {expect} for {old[:90]!r}")
    src = src.replace(old, new)
    n_repl += 1


# ==== 0. the pagination mechanism: verify the _crawl block byte-presence ====
crawl_start = src.find("def _crawl(base, max_pages=10):")
crawl_end = src.find("def _fold_cs", crawl_start)
assert crawl_start > 0 and crawl_end > crawl_start, "crawl block not found"
assert 'link.split("<")[1].split(">")[0]' in src[crawl_start:crawl_end], (
    "pagination needle missing - ABORT")
needle_rel = "'" + 'rel=' + '"' + "next" + '"' + "'" + ' in link'
assert needle_rel in src, "Link-header needle missing - ABORT"
assert src.count("&page=N") == 1, (
    "unexpected &page=N pagination count - ABORT "
    "(the only legitimate occurrence is the docstring's D68 warning)")

# ==== 1. result-file renames FIRST ====
crep('"r129-headline.json"', '"r130-headline.json"', 1)
crep('with open(os.path.join(RESULTS, "r129-watch-sweep32.json"), "w")',
     'with open(os.path.join(RESULTS, "r130-watch-sweep33.json"), "w")', 1)

# ==== 2. counters ====
crep('"sweep_n": 32,', '"sweep_n": 33,', 1)
crep('"maintenance_read_n": 26,', '"maintenance_read_n": 27,', 1)
crep('"run": 129,', '"run": 130,', 1)

# ==== 3. r129 chain load (the TWENTY-FIRST member; needle from the READ
# BYTES: the r128 load block, probed byte-exact incl. indent) ====
r128_block = ('    r128_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r128-watch-sweep31.json")))\n')
assert src.count(r128_block) == 1, "r128 load block anchor missing"
src = src.replace(r128_block, r128_block +
    '    r129_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r129-watch-sweep32.json")))\n')
n_repl += 1

# ==== 4. epoch chain: r129 assignments + set-equal + conjunct ====
crep('    epoch_r128 = r128_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r128 = r128_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r129 = r129_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r128 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r128)\n',
     '    epoch_set_equal_r128 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r128)\n'
     '    epoch_set_equal_r129 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r129)\n', 1)
crep('                         and epoch_set_equal_r128)\n',
     '                         and epoch_set_equal_r128\n'
     '                         and epoch_set_equal_r129)\n', 1)

# ==== 5. tokenhead: r129 chain member ====
crep('        and thd[t]["set_equal_vs_r127"]\n'
     '        and thd[t]["set_equal_vs_r128"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r127"]\n'
     '        and thd[t]["set_equal_vs_r128"]\n'
     '        and thd[t]["set_equal_vs_r129"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r128 = r128_sw["tokenhead_direct"]\n',
     '    thd_r128 = r128_sw["tokenhead_direct"]\n'
     '    thd_r129 = r129_sw["tokenhead_direct"]\n', 1)
crep('    thd_r128_owners = 1  # r128 rides the same record dict\n',
     '    thd_r128_owners = 1  # r128 rides the same record dict\n'
     '    thd_r129_owners = 1  # r129 rides the same record dict\n', 1)
crep('        set_eq_128 = (sorted(s_ids)\n'
     '                      == thd_r128[tok]["captured_ids_full"])\n',
     '        set_eq_128 = (sorted(s_ids)\n'
     '                      == thd_r128[tok]["captured_ids_full"])\n'
     '        set_eq_129 = (sorted(s_ids)\n'
     '                      == thd_r129[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r128": set_eq_128}\n',
     '                    "set_equal_vs_r128": set_eq_128,\n'
     '                    "set_equal_vs_r129": set_eq_129}\n', 1)

# ==== 6. new_legs_r129_equal dict (after the r128 dict block) ====
nl128 = ('    new_legs_r128_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r128_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl128) == 1, "new_legs r128 block anchor missing"
src = src.replace(nl128, nl128 +
    '    new_legs_r129_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r129_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ==== 7. the full-OUT new-legs block: add the r129 key ====
crep('           "new_legs_r128_set_equal": new_legs_r128_equal,\n',
     '           "new_legs_r128_set_equal": new_legs_r128_equal,\n'
     '           "new_legs_r129_set_equal": new_legs_r129_equal,\n', 1)

# ==== 8. the HEADLINE new-legs block: add the r129 key ====
crep('\n        "new_legs_r128_set_equal": new_legs_r128_equal,\n',
     '\n        "new_legs_r128_set_equal": new_legs_r128_equal,\n'
     '        "new_legs_r129_set_equal": new_legs_r129_equal,\n', 1)

# ==== 9. the HEADLINE tokenhead summary: add the r129 entry ====
crep('                                 "set_equal_vs_r127":\n'
     '                                     v["set_equal_vs_r127"],\n'
     '                                 "set_equal_vs_r128":\n'
     '                                     v["set_equal_vs_r128"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r127":\n'
     '                                     v["set_equal_vs_r127"],\n'
     '                                 "set_equal_vs_r128":\n'
     '                                     v["set_equal_vs_r128"],\n'
     '                                 "set_equal_vs_r129":\n'
     '                                     v["set_equal_vs_r129"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ==== 10. comments/labels: TWENTY-FIRST->TWENTY-SECOND, sweep-32->33,
# the (h) block's D89-class inherited-prose repair (SEVENTEEN->TWENTY-ONE,
# folded into the comment's counted replace — disclosed in the docstring) ====
crep('the sweep-32 fire (the TWENTY-FIRST chain',
     'the sweep-33 fire (the TWENTY-SECOND chain', 1)
crep('    # (h) SWEEP-32 CERTIFICATE captures (the TWENTY-FIRST reading: '
     'set-equal\n'
     '    # vs all SEVENTEEN prior chains)',
     '    # (h) SWEEP-33 CERTIFICATE captures (the TWENTY-SECOND reading: '
     'set-equal\n'
     '    # vs all TWENTY-ONE prior chains)', 1)
crep('L4 search-route (sweep-32 certificate leg)',
     'L4 search-route (sweep-33 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWENTY-FIRST reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128 TWENTY-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWENTY-SECOND reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128+r129 TWENTY-ONE-chain\n'
     '    # certificate)\n', 1)

# ==== 11. the print line: the r130 leaf (the D89 census leg's standing
# form; the parent carries the repaired r129 leaf) ====
crep('print("SWEEP-32 CRAWL COMPLETE -> results/r129-watch-sweep32.json")',
     'print("SWEEP-33 CRAWL COMPLETE -> results/r130-watch-sweep33.json")', 1)

# ==== 12. the out-form MAINTENANCE block (whole 3-line literal, probed
# bytes) + body prose ====
crep('"MAINTENANCE form (the TWENTY-FIRST reading vs the "\n'
     '                    "twenty-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the TWENTY-SECOND reading vs the "\n'
     '                    "twenty-one-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128+r129 "\n'
     '                    "certificate) "\n', 1)
crep('the r129 registered sweep-32 form',
     'the r130 registered sweep-33 form', 1)
crep("the D74 rule's SIXTEENTH ORDINARY exercise ",
     "the D74 rule's SEVENTEENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTY-FIFTH reading)',
     '+ the 2_epoch chain (TWENTY-SIXTH reading)', 1)

# ==== 13. the hole rider: TWENTY-SECOND -> TWENTY-THIRD (em-dash sites
# re-emitted byte-exactly, the census leg's standing rule) ====
crep('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTY-SECOND '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTY-THIRD '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTY-SECOND "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTY-THIRD "\n'
     '                 "independent derivation)"', 1)
crep('"TWENTY-SECOND derivation) + the naming-era leg at BOTH "',
     '"TWENTY-THIRD derivation) + the naming-era leg at BOTH "', 1)

# ==== 14. the docstring: re-authored wholesale (the r115 rev-2 lesson;
# RUN register = the D83 instrument register (record run 130)) ====
parent_doc_em = doc.count(EMD)
new_doc = (
    '"""watch-sweep33-r130.py ' + EMD + " RUN 130: the cross-scale falsifier watch's\n"
    'SWEEP 33 (the TWENTY-SEVENTH maintenance read; $0) ' + EMD + ' the r130 registered\n'
    'form, cloned from watch-sweep32-r129.py by the D68 registered clone rule\n'
    '(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;\n'
    'the disclosed diffs: sweep_n 33, maintenance_read_n 27, result files\n'
    'r130-*, the tokenhead triple at the TWENTY-SECOND reading, the 2_epoch chain\n'
    "TWENTY-SIXTH reading, the hole rider's TWENTY-THIRD derivation, the naming-era\n"
    "leg at BOTH faces, the certificate chains' TWENTY-ONE-chain form " + EMD + ' the r129\n'
    'capture rides the prior-reading side) AND the D75 counted-replace\n'
    'discipline (every transform asserted at its expected count).\n'
    '\n'
    "D74 ORDINARY EXERCISE (seventeenth): this run OWNS this module's name (written\n"
    'by the owning lane BEFORE any execution; the run-100 pre-registration\n'
    "rule applies at INTENT time " + EMD + " this file's own docstring is the\n"
    'registration; the fire below is the ONLY execution of THIS name this run).\n'
    '\n'
    "THE EM-DASH DISCIPLINE (the r120 subfamily's registered form): every\n"
    'counted replace re-emits U+2014 where the parent carried U+2014; the\n'
    "prefire gate's leg-11 census compares totals, expected delta 0.\n"
    '\n'
    'THE WHITESPACE RULE (the r121 registration) + D86 + D87 + D88 + D89 + D91: needles AND\n'
    "expectations re-derived from the parent's READ BYTES, never re-typed from\n"
    'memory; post-state checks run on the WRITTEN child.\n'
    '\n'
    "CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination\n"
    "is the LINEAGE'S OWN (watch-sweep32-r129.py <- watch-sweep31-r128.py <-\n"
    'watch-sweep30-r127.py <- watch-sweep29-r126.py <- watch-sweep28-r125.py <-\n'
    'watch-sweep27-r124.py <- watch-sweep26-r123.py <- watch-sweep25-r122.py <-\n'
    'the r110 Link-header form), copied byte-exactly ' + EMD + ' this clone does NOT use\n'
    '"&page=N" pagination; the r110 draft defect (its own first draft invented\n'
    'pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,\n'
    'and the rule for every future sweep = pagination byte-derived from the\n'
    'lineage module, never reinvented.\n'
    '\n'
    'THE TWENTY-SEVENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:\n'
    '  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).\n'
    '  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).\n'
    '  (iii) tokenhead TWENTY-SECOND reading 1/1/1 set-equal vs the TWENTY-ONE chains\n'
    '        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117\n'
    '        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126\n'
    '        + r127 + r128 + r129).\n'
    '  (iv)  2_epoch TWENTY-SIXTH reading chain-equal (TWENTY-ONE chains).\n'
    '  (v)   naming-era leg BOTH faces.\n'
    '  (vi)  hole rider TWENTY-THIRD derivation (30/9/21/0/0).\n'
    '  (vii) LIVE captures persisted FULL (the D39 rule).\n'
    '"""')
nd_em = new_doc.count(EMD)
assert nd_em == parent_doc_em, (
    f"docstring em-dash census mismatch: new {nd_em} != parent-doc "
    f"{parent_doc_em} (the r120 class; repair from the printed sites)")
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== 15. post-state needle verification (D75 half 2; WRITTEN child) ====
written = open(DST, encoding="utf-8").read()
checks = {
    # counters
    'token r130': ('"run": 130', 1),
    'run 129 GONE': ('"run": 129,', 0),
    'sweep_n 33': ('"sweep_n": 33', 1),
    'maint 27': ('"maintenance_read_n": 27', 1),
    # write targets: the ONLY with-open writes are r130-*
    'write-open r130 out': (
        'with open(os.path.join(RESULTS, "r130-watch-sweep33.json"), "w")', 1),
    'write-open r130 headline': (
        'with open(os.path.join(RESULTS, "r130-headline.json"), "w")', 1),
    'write-open r129 GONE': (
        'with open(os.path.join(RESULTS, "r129-watch-sweep32.json"), "w")', 0),
    'write-open r129 headline GONE': (
        'with open(os.path.join(RESULTS, "r129-headline.json"), "w")', 0),
    # the chain reads: r128 read + the NEW r129 read
    'r129 chain load': ('r129_sw = json.load', 1),
    'r128 chain still present': ('r128_sw = json.load', 1),
    'r127 chain still present': ('r127_sw = json.load', 1),
    # epoch
    'epoch_r129': ('    epoch_r129 = r129_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r129': ('    epoch_set_equal_r129 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r129)', 1),
    'conjunct r128 open': ('                         and '
                           'epoch_set_equal_r128\n', 1),
    'conjunct r128 close GONE': ('                         and '
                                 'epoch_set_equal_r128)\n', 0),
    # tokenhead
    'thd_r129': ('    thd_r129 = r129_sw["tokenhead_direct"]', 1),
    'thd_r129_owners': ('    thd_r129_owners = 1  # r129 rides the same '
                        'record dict', 1),
    'set_eq_129 once': ('        set_eq_129 = (sorted(s_ids)', 1),
    'live-dict r129 once': ('                    "set_equal_vs_r129": '
                            'set_eq_129}', 1),
    'holds conjunct r129': ('        and thd[t]["set_equal_vs_r129"]', 1),
    'holds r128 still present': ('        and thd[t]["set_equal_vs_r128"]', 1),
    'summary r129': ('                                 '
                     '"set_equal_vs_r129":\n'
                     '                                     '
                     'v["set_equal_vs_r129"]}', 1),
    'new_legs_r129_equal': ('    new_legs_r129_equal = {', 1),
    'full-out r129 key': ('           "new_legs_r129_set_equal": '
                          'new_legs_r129_equal,', 1),
    'headline r129 key': ('\n        "new_legs_r129_set_equal": '
                          'new_legs_r129_equal,', 1),
    # comments/labels
    'comment (a) TWENTY-SECOND': ('the sweep-33 fire (the TWENTY-SECOND chain', 1),
    'comment (h) sweep-33 + TWENTY-SECOND': (
        '    # (h) SWEEP-33 CERTIFICATE captures (the TWENTY-SECOND '
        'reading: set-equal', 1),
    'comment (h) TWENTY-ONE subline': (
        '    # vs all TWENTY-ONE prior chains)', 1),
    'comment (h) SEVENTEEN GONE': (
        'vs all SEVENTEEN prior chains)', 0),
    'disc layer label': ('(sweep-33 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124'
                    '+r125+r126+r127+r128+r129 TWENTY-ONE-chain', 1),
    'print SWEEP-33 full line': ('print("SWEEP-33 CRAWL COMPLETE -> '
                                 'results/r130-watch-sweep33.json")', 1),
    'print r128 leaf GONE': ('results/r128-watch-sweep31.json")', 0),
    'print SWEEP-32 GONE': ('SWEEP-32 CRAWL', 0),
    'MAINTENANCE TWENTY-SECOND': ('"MAINTENANCE form (the TWENTY-SECOND reading vs '
                                  'the "', 1),
    'twenty-one-chain cert': ('"twenty-one-chain r106+r107+r109+r110+r112+r113"',
                              1),
    'twenty-cert GONE': ('"twenty-chain r106+r107+r109+r110+r112+r113"',
                         0),
    'cert chain r129 member REAL': ('"+r115+r116+r117+r118+r119+r120+r121'
                                    '+r122+r123+r124+r125+r126+r127+r128+r129 "', 1),
    'D74 SEVENTEENTH out': ("the D74 rule's SEVENTEENTH ORDINARY exercise", 1),
    'D74 SIXTEENTH GONE': ("the D74 rule's SIXTEENTH ORDINARY exercise", 0),
    'docstring r130 wrapped': ('SWEEP 33 (the TWENTY-SEVENTH maintenance read; '
                               '$0) ' + EMD + ' the r130 registered', 1),
    'docstring form-line wrap': ('the r130 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch TWENTY-SIXTH out': ('+ the 2_epoch chain (TWENTY-SIXTH '
                                 'reading)', 1),
    'TWENTY-THIRD out': ('"TWENTY-THIRD derivation) + the naming-era leg at '
                         'BOTH "', 1),
    'TWENTY-SECOND-derivation GONE': ('"TWENTY-SECOND derivation) + the '
                                      'naming-era leg at BOTH "', 0),
    'hole comment TWENTY-THIRD': ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
                                  ' the TWENTY-THIRD independent derivation',
                                  1),
    'hole layer TWENTY-THIRD': ("\"re-derived on THIS run's live L1 " + EMD +
                                ' the TWENTY-THIRD "', 1),
    'docstring TWENTY-SEVENTH': ('SWEEP 33 (the TWENTY-SEVENTH maintenance '
                                 'read; $0)', 1),
    'docstring tokenhead TWENTY-SECOND': ('tokenhead TWENTY-SECOND reading 1/1/1 '
                                          'set-equal vs the TWENTY-ONE chains', 1),
    'docstring epoch TWENTY-SIXTH': ('2_epoch TWENTY-SIXTH reading '
                                     'chain-equal (TWENTY-ONE chains)', 1),
    'docstring hole TWENTY-THIRD': ('hole rider TWENTY-THIRD derivation '
                                    '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (seventeenth)', 1),
    'docstring D91 named': ('D89 + D91', 1),
    # invariants that must NOT move
    'docstring clone-source': ('watch-sweep32-r129.py', 2),
    'docstring lineage second link': ('watch-sweep31-r128.py', 1),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': (EMD, 11),
    'name GONE': ('the r129 registered sweep-32 form', 0),
    # the chain-read leaves: r128 x1 (its chain load), r129 x1 (its chain
    # load; the print leaf is r130), the write leaves r130-*
    'r128 watch leaf as chain-read': ('"r128-watch-sweep31.json"', 1),
    'r129 watch leaf as chain-read': ('"r129-watch-sweep32.json"', 1),
    'r129 headline leaf GONE': ('"r129-headline.json"', 0),
    'r128 headline leaf GONE': ('"r128-headline.json"', 0),
}


def rederive_expected():
    """THE D91 RULE (this clone's registered amendment): the chain
    expectations are re-derived from the PARENT's read bytes, never
    presumed. Returns (exp_tht, expected_new_legs, parent_rec)."""
    parent = open(os.path.join(HERE, "watch-sweep32-r129.py"),
                  encoding="utf-8").read()
    rids = sorted(set(
        re.findall(r'r(\d+)-watch-sweep\d+\.json', parent)), key=int)
    exp_tht = ['set_equal_vs_r' + r for r in rids
               if 'set_equal_vs_r' + r in parent]
    # the epoch/new-legs chains ride the same per-record members; the
    # parent's committed r129 record certifies their chain-equivalence
    rec = json.load(open(os.path.join(
        HERE, "results", "r129-watch-sweep32.json"), encoding="utf-8"))
    return exp_tht, sorted(rids), rec


import json
exp_tht, chain_rids, parent_rec = rederive_expected()
PARENT_SRC = open(SRC, encoding="utf-8").read()
child_thd_keys = set(re.findall(r'"(set_equal_vs_r\d+)"', written))
missing = []
for k, (needle, exp) in checks.items():
    n = written.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

# the D91 leg: every parent chain-member key exists in the child (the
# chains only grow, never rewrite)
parent_keys = set(re.findall(r'"(set_equal_vs_r\d+)"', PARENT_SRC))
gone = parent_keys - child_thd_keys
if gone:
    missing.append(("D91 chain-key regression", sorted(gone), 0))
print("D91 parent chain keys:", len(parent_keys),
      "| child carries:", len(child_thd_keys),
      "| regressions:", sorted(gone) if gone else "NONE")

# the D91 chain-load leg: every parent chain-load id is still loaded
parent_loads = set(re.findall(r'r(\d+)-watch-sweep\d+\.json', PARENT_SRC))
child_loads = set(re.findall(r'r(\d+)-watch-sweep\d+\.json', written))
drops = parent_loads - child_loads
if drops:
    missing.append(("D91 chain-load regression", sorted(drops), 0))
print("D91 parent chain loads:", sorted(parent_loads),
      "| child loads:", sorted(child_loads),
      "| drops:", sorted(drops) if drops else "NONE")

print(f"\ncounted replaces fired: {n_repl}")
if n_repl != 30:
    missing.append(("counted-replace count", n_repl, 30))
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep33-r130.py")