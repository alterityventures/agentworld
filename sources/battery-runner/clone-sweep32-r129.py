"""clone-sweep32-r129.py — RUN 131: authors watch-sweep32-r129.py by name,
cloned from watch-sweep31-r128.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 SIXTEENTH ORDINARY EXERCISE (the r130 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 129 = invocation 131 - 1... the register arithmetic per D83:
record run n = the module's own record's "run" field; rows/entries count
INVOCATIONS = record_run + 1 = this run).

THE WHITESPACE RULE (r121) + D86 + D87 + D88 + D89 (applied at every
transform): needles AND expectations re-derived from the parent's READ
BYTES — probe-r131-needles.py pinned the forms GREEN in DERIVE mode before
authoring; never re-typed from memory; post-state checks run on the
WRITTEN child (the D88 rule). No em-dashes added or dropped in any needle
(the census leg rides the gate, expected delta 0).

Clone transforms (each disclosed, each counted; 30 counted replaces):
  - sweep_n 31 -> 32; maintenance_read_n 25 -> 26; run 128 -> 129
  - result files r128-* -> r129-*
  - the tokenhead triple at the TWENTY-FIRST reading, set-equal vs TWENTY
    chains (r106..r127 + r128)
  - the 2_epoch chain TWENTY-FIFTH reading (TWENTY chains)
  - the new-legs set-equal legs gain the TWENTIETH member (r128)
  - the hole rider's TWENTY-SECOND derivation
  - the naming-era leg at BOTH faces
  - D74 ORDINARY EXERCISE (fifteenth -> sixteenth)
  - the r128 chain-load insert (the TWENTIETH member joins in section 3)
  - the print line repaired to the r129 leaf (the D89 census leg holds)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep31-r128.py")
DST = os.path.join(HERE, "watch-sweep32-r129.py")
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
assert '\'rel="next"\' in link' in src, "Link-header needle missing - ABORT"
assert src.count("&page=N") == 1, (
    "unexpected &page=N pagination count - ABORT "
    "(the only legitimate occurrence is the docstring's D68 warning)")

# ==== 1. result-file renames FIRST ====
crep('"r128-headline.json"', '"r129-headline.json"', 1)
crep('with open(os.path.join(RESULTS, "r128-watch-sweep31.json"), "w")',
     'with open(os.path.join(RESULTS, "r129-watch-sweep32.json"), "w")', 1)

# ==== 2. counters ====
crep('"sweep_n": 31,', '"sweep_n": 32,', 1)
crep('"maintenance_read_n": 25,', '"maintenance_read_n": 26,', 1)
crep('"run": 128,', '"run": 129,', 1)

# ==== 3. r128 chain load (the TWENTIETH member; needle from the READ
# BYTES — the r127 load block, probed byte-exact incl. indent) ====
r127_block = ('    r127_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r127-watch-sweep30.json")))\n')
assert src.count(r127_block) == 1, "r127 load block anchor missing"
src = src.replace(r127_block, r127_block +
    '    r128_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r128-watch-sweep31.json")))\n')
n_repl += 1

# ==== 4. epoch chain: r128 assignments + set-equal + conjunct ====
crep('    epoch_r127 = r127_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r127 = r127_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r128 = r128_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r127 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r127)\n',
     '    epoch_set_equal_r127 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r127)\n'
     '    epoch_set_equal_r128 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r128)\n', 1)
crep('                         and epoch_set_equal_r127)\n',
     '                         and epoch_set_equal_r127\n'
     '                         and epoch_set_equal_r128)\n', 1)

# ==== 5. tokenhead: r128 chain member ====
crep('        and thd[t]["set_equal_vs_r126"]\n'
     '        and thd[t]["set_equal_vs_r127"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r126"]\n'
     '        and thd[t]["set_equal_vs_r127"]\n'
     '        and thd[t]["set_equal_vs_r128"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r127 = r127_sw["tokenhead_direct"]\n',
     '    thd_r127 = r127_sw["tokenhead_direct"]\n'
     '    thd_r128 = r128_sw["tokenhead_direct"]\n', 1)
crep('    thd_r127_owners = 1  # r127 rides the same record dict\n',
     '    thd_r127_owners = 1  # r127 rides the same record dict\n'
     '    thd_r128_owners = 1  # r128 rides the same record dict\n', 1)
crep('        set_eq_127 = (sorted(s_ids)\n'
     '                      == thd_r127[tok]["captured_ids_full"])\n',
     '        set_eq_127 = (sorted(s_ids)\n'
     '                      == thd_r127[tok]["captured_ids_full"])\n'
     '        set_eq_128 = (sorted(s_ids)\n'
     '                      == thd_r128[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r127": set_eq_127}\n',
     '                    "set_equal_vs_r127": set_eq_127,\n'
     '                    "set_equal_vs_r128": set_eq_128}\n', 1)

# ==== 6. new_legs_r128_equal dict (after the r127 dict block) ====
nl127 = ('    new_legs_r127_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r127_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl127) == 1, "new_legs r127 block anchor missing"
src = src.replace(nl127, nl127 +
    '    new_legs_r128_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r128_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ==== 7. the full-OUT new-legs block: add the r128 key ====
crep('           "new_legs_r127_set_equal": new_legs_r127_equal,\n',
     '           "new_legs_r127_set_equal": new_legs_r127_equal,\n'
     '           "new_legs_r128_set_equal": new_legs_r128_equal,\n', 1)

# ==== 8. the HEADLINE new-legs block: add the r128 key ====
crep('\n        "new_legs_r127_set_equal": new_legs_r127_equal,\n',
     '\n        "new_legs_r127_set_equal": new_legs_r127_equal,\n'
     '        "new_legs_r128_set_equal": new_legs_r128_equal,\n', 1)

# ==== 9. the HEADLINE tokenhead summary: add the r128 entry ====
crep('                                 "set_equal_vs_r126":\n'
     '                                     v["set_equal_vs_r126"],\n'
     '                                 "set_equal_vs_r127":\n'
     '                                     v["set_equal_vs_r127"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r126":\n'
     '                                     v["set_equal_vs_r126"],\n'
     '                                 "set_equal_vs_r127":\n'
     '                                     v["set_equal_vs_r127"],\n'
     '                                 "set_equal_vs_r128":\n'
     '                                     v["set_equal_vs_r128"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ==== 10. comments/labels: TWENTIETH->TWENTY-FIRST, NINETEEN->TWENTY,
# sweep-31->32, form-string r129 ==== 
crep('the sweep-31 fire (the TWENTIETH chain',
     'the sweep-32 fire (the TWENTY-FIRST chain', 1)
crep('    # (h) SWEEP-31 CERTIFICATE captures (the TWENTIETH reading: '
     'set-equal\n',
     '    # (h) SWEEP-32 CERTIFICATE captures (the TWENTY-FIRST reading: '
     'set-equal\n', 1)
crep('L4 search-route (sweep-31 certificate leg)',
     'L4 search-route (sweep-32 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWENTIETH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127 NINETEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWENTY-FIRST reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128 TWENTY-chain\n'
     '    # certificate)\n', 1)

# ==== 11. the print line: the r129 leaf (the D89 census leg's standing
# form; the parent carries the repaired r128 leaf) ====
crep('print("SWEEP-31 CRAWL COMPLETE -> results/r128-watch-sweep31.json")',
     'print("SWEEP-32 CRAWL COMPLETE -> results/r129-watch-sweep32.json")', 1)

# ==== 12. the out-form MAINTENANCE block (whole 4-line literal, probed
# bytes) + body prose ====
crep('"MAINTENANCE form (the TWENTIETH reading vs the "\n'
     '                    "nineteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the TWENTY-FIRST reading vs the "\n'
     '                    "twenty-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127+r128 "\n'
     '                    "certificate) "\n', 1)
crep('the r128 registered sweep-31 form',
     'the r129 registered sweep-32 form', 1)
crep("the D74 rule's FIFTEENTH ORDINARY exercise ",
     "the D74 rule's SIXTEENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTY-FOURTH reading)',
     '+ the 2_epoch chain (TWENTY-FIFTH reading)', 1)

# ==== 13. the hole rider: TWENTY-FIRST -> TWENTY-SECOND (em-dash sites
# re-emitted byte-exactly, the census leg's standing rule) ====
crep('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTY-FIRST '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTY-SECOND '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTY-FIRST "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTY-SECOND "\n'
     '                 "independent derivation)"', 1)
crep('"TWENTY-FIRST derivation) + the naming-era leg at BOTH "',
     '"TWENTY-SECOND derivation) + the naming-era leg at BOTH "', 1)

# ==== 14. the docstring: re-authored wholesale (the r115 rev-2 lesson;
# RUN register = the D83 instrument register (record run 129)) ====
parent_doc_em = doc.count(EMD)
new_doc = (
    '"""watch-sweep32-r129.py ' + EMD + ' RUN 129: the cross-scale falsifier watch\'s\n'
    'SWEEP 32 (the TWENTY-SIXTH maintenance read; $0) ' + EMD + ' the r129 registered\n'
    'form, cloned from watch-sweep31-r128.py by the D68 registered clone rule\n'
    '(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;\n'
    'the disclosed diffs: sweep_n 32, maintenance_read_n 26, result files\n'
    'r129-*, the tokenhead triple at the TWENTY-FIRST reading, the 2_epoch chain\n'
    'TWENTY-FIFTH reading, the hole rider\'s TWENTY-SECOND derivation, the naming-era\n'
    'leg at BOTH faces, the certificate chains\' TWENTY-chain form ' + EMD + ' the r128\n'
    'capture rides the prior-reading side) AND the D75 counted-replace\n'
    'discipline (every transform asserted at its expected count).\n'
    '\n'
    'D74 ORDINARY EXERCISE (sixteenth): this run OWNS this module\'s name (written\n'
    'by the owning lane BEFORE any execution; the run-100 pre-registration\n'
    'rule applies at INTENT time ' + EMD + ' this file\'s own docstring is the\n'
    'registration; the fire below is the ONLY execution of THIS name this run).\n'
    '\n'
    'THE EM-DASH DISCIPLINE (the r120 subfamily\'s registered form): every\n'
    'counted replace re-emits U+2014 where the parent carried U+2014; the\n'
    'prefire gate\'s leg-11 census compares totals, expected delta 0.\n'
    '\n'
    'THE WHITESPACE RULE (the r121 registration) + D86 + D87 + D88 + D89: needles AND\n'
    'expectations re-derived from the parent\'s READ BYTES, never re-typed from\n'
    'memory; post-state checks run on the WRITTEN child.\n'
    '\n'
    'CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination\n'
    'is the LINEAGE\'S OWN (watch-sweep31-r128.py <- watch-sweep30-r127.py <-\n'
    'watch-sweep29-r126.py <- watch-sweep28-r125.py <- watch-sweep27-r124.py <-\n'
    'watch-sweep26-r123.py <- watch-sweep25-r122.py <- watch-sweep24-r121.py <-\n'
    'the r110 Link-header form), copied byte-exactly ' + EMD + ' this clone does NOT use\n'
    '"&page=N" pagination; the r110 draft defect (its own first draft invented\n'
    'pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,\n'
    'and the rule for every future sweep = pagination byte-derived from the\n'
    'lineage module, never reinvented.\n'
    '\n'
    'THE TWENTY-SIXTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:\n'
    '  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).\n'
    '  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).\n'
    '  (iii) tokenhead TWENTY-FIRST reading 1/1/1 set-equal vs the TWENTY chains\n'
    '        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117\n'
    '        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126\n'
    '        + r127 + r128).\n'
    '  (iv)  2_epoch TWENTY-FIFTH reading chain-equal (TWENTY chains).\n'
    '  (v)   naming-era leg BOTH faces.\n'
    '  (vi)  hole rider TWENTY-SECOND derivation (30/9/21/0/0).\n'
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
    'token r129': ('"run": 129', 1),
    'run 128 GONE': ('"run": 128,', 0),
    'sweep_n 32': ('"sweep_n": 32', 1),
    'maint 26': ('"maintenance_read_n": 26', 1),
    # write targets: the ONLY with-open writes are r129-*
    'write-open r129 out': (
        'with open(os.path.join(RESULTS, "r129-watch-sweep32.json"), "w")', 1),
    'write-open r129 headline': (
        'with open(os.path.join(RESULTS, "r129-headline.json"), "w")', 1),
    'write-open r128 GONE': (
        'with open(os.path.join(RESULTS, "r128-watch-sweep31.json"), "w")', 0),
    # the chain reads: r127 read + the NEW r128 read
    'r128 chain load': ('r128_sw = json.load', 1),
    'r127 chain still present': ('r127_sw = json.load', 1),
    # epoch
    'epoch_r128': ('    epoch_r128 = r128_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r128': ('    epoch_set_equal_r128 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r128)', 1),
    'conjunct r127 open': ('                         and '
                           'epoch_set_equal_r127\n', 1),
    'conjunct r127 close GONE': ('                         and '
                                 'epoch_set_equal_r127)\n', 0),
    # tokenhead
    'thd_r128': ('    thd_r128 = r128_sw["tokenhead_direct"]', 1),
    'thd_r128_owners': ('    thd_r128_owners = 1  # r128 rides the same '
                        'record dict', 1),
    'set_eq_128 once': ('        set_eq_128 = (sorted(s_ids)', 1),
    'live-dict r128 once': ('                    "set_equal_vs_r128": '
                            'set_eq_128}', 1),
    'holds conjunct r128': ('        and thd[t]["set_equal_vs_r128"]', 1),
    'holds r127 still present': ('        and thd[t]["set_equal_vs_r127"]', 1),
    'summary r128': ('                                 '
                     '"set_equal_vs_r128":\n'
                     '                                     '
                     'v["set_equal_vs_r128"]}', 1),
    'new_legs_r128_equal': ('    new_legs_r128_equal = {', 1),
    'full-out r128 key': ('           "new_legs_r128_set_equal": '
                          'new_legs_r128_equal,', 1),
    'headline r128 key': ('\n        "new_legs_r128_set_equal": '
                          'new_legs_r128_equal,', 1),
    # comments/labels
    'comment (a) TWENTY-FIRST': ('the sweep-32 fire (the TWENTY-FIRST chain', 1),
    'comment (h)': ('    # (h) SWEEP-32 CERTIFICATE captures (the TWENTY-FIRST '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-32 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124'
                    '+r125+r126+r127+r128 TWENTY-chain', 1),
    'print SWEEP-32 full line': ('print("SWEEP-32 CRAWL COMPLETE -> '
                                 'results/r129-watch-sweep32.json")', 1),
    'print ghost GONE': ('results/r127-watch-sweep30.json")', 0),
    'print SWEEP-31 GONE': ('SWEEP-31 CRAWL', 0),
    'MAINTENANCE TWENTY-FIRST': ('"MAINTENANCE form (the TWENTY-FIRST reading vs '
                                 'the "', 1),
    'twenty-chain cert': ('"twenty-chain r106+r107+r109+r110+r112+r113"',
                          1),
    'nineteen-cert GONE': ('"nineteen-chain r106+r107+r109+r110+r112+r113"',
                           0),
    'cert chain r128 member REAL': ('"+r115+r116+r117+r118+r119+r120+r121'
                                    '+r122+r123+r124+r125+r126+r127+r128 "', 1),
    'D74 SIXTEENTH out': ("the D74 rule's SIXTEENTH ORDINARY exercise", 1),
    'D74 FIFTEENTH GONE': ("the D74 rule's FIFTEENTH ORDINARY exercise", 0),
    'docstring r129 wrapped': ('SWEEP 32 (the TWENTY-SIXTH maintenance read; '
                               '$0) ' + EMD + ' the r129 registered', 1),
    'docstring form-line wrap': ('the r129 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch TWENTY-FIFTH out': ('+ the 2_epoch chain (TWENTY-FIFTH '
                                 'reading)', 1),
    'TWENTY-SECOND out': ('"TWENTY-SECOND derivation) + the naming-era leg at '
                          'BOTH "', 1),
    'TWENTY-FIRST-derivation GONE': ('"TWENTY-FIRST derivation) + the naming-era '
                                     'leg at BOTH "', 0),
    'hole comment TWENTY-SECOND': ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
                                   ' the TWENTY-SECOND independent derivation',
                                   1),
    'hole layer TWENTY-SECOND': ("\"re-derived on THIS run's live L1 " + EMD +
                                 ' the TWENTY-SECOND "', 1),
    'docstring TWENTY-SIXTH': ('SWEEP 32 (the TWENTY-SIXTH maintenance '
                               'read; $0)', 1),
    'docstring tokenhead TWENTY-FIRST': ('tokenhead TWENTY-FIRST reading 1/1/1 '
                                         'set-equal vs the TWENTY chains', 1),
    'docstring epoch TWENTY-FIFTH': ('2_epoch TWENTY-FIFTH reading '
                                     'chain-equal (TWENTY chains)', 1),
    'docstring hole TWENTY-SECOND': ('hole rider TWENTY-SECOND derivation '
                                     '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (sixteenth)', 1),
    # invariants that must NOT move
    'docstring clone-source': ('watch-sweep31-r128.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': (EMD, 11),
    'name GONE': ('the r128 registered sweep-31 form', 0),
    # the chain-read leaves: r127 x1 (its chain load), r128 x1 (its chain
    # load; the print leaf is r129), the write leaves r129-*
    'r127 watch leaf as chain-read': ('"r127-watch-sweep30.json"', 1),
    'r128 watch leaf as chain-read': ('"r128-watch-sweep31.json"', 1),
    'r128 headline leaf GONE': ('"r128-headline.json"', 0),
    'r127 headline leaf GONE': ('"r127-headline.json"', 0),
}


def rederive_expected():
    """THE D91 RULE (this clone's registered amendment): the chain
    expectations are re-derived from the PARENT's read bytes, never
    presumed. Returns (exp_tht, expected_new_legs, epoch_counts)."""
    parent = open(os.path.join(HERE, "watch-sweep31-r128.py"),
                  encoding="utf-8").read()
    rids = sorted(set(
        re.findall(r'r(\d+)-watch-sweep\d+\.json', parent)), key=int)
    exp_tht = ['set_equal_vs_r' + r for r in rids
               if 'set_equal_vs_r' + r in parent]
    # the epoch/new-legs chains ride the same per-record members; the
    # parent's committed r128 record certifies their chain-equivalence
    rec = json.load(open(os.path.join(
        HERE, "results", "r128-watch-sweep31.json"), encoding="utf-8"))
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

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep32-r129.py")