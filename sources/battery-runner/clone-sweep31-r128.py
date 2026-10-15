"""clone-sweep31-r128.py — RUN 129: authors watch-sweep31-r128.py by name,
cloned from watch-sweep30-r127.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 FIFTEENTH ORDINARY EXERCISE (the r128 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 128 = invocation 129 - 1); rows/entries count INVOCATIONS.

THE WHITESPACE RULE (r121) + D86 + D87 + D88 (applied at every transform):
needles AND expectations re-derived from the parent's READ BYTES —
probe-r129-needles.py pinned 46 forms GREEN in DERIVE mode before
authoring (44 nonzero + em-dash 11 + two structural ZEROs: the
checker-owned forms probed against the parent-module correctly read 0 —
the instrument-mismatch class caught at zero cost in derive mode). Probes
never write.

D82-CLASS REPAIR DISCLOSED (this generation's own find): the parent's
print line carries the r126-watch-sweep29.json leaf while the module
writes r127-* — the wholesale-ghost class that passed every prior gate
(the censuses count quoted forms only). THIS clone repairs the FULL print
line to the r128 leaf: the repair lands in the AUTHORING SOURCE (output-
repair without source-repair is a subscription).

Clone transforms (each disclosed, each counted; 30 counted replaces):
  - sweep_n 30 -> 31; maintenance_read_n 24 -> 25; run 127 -> 128
    (the module's OWN record's "run" field reads the AUTHORING-1
    instrument register per D83: authored r129, record run 128, row 129)
  - result files r127-* -> r128-*
  - the tokenhead triple at the TWENTIETH reading, set-equal vs NINETEEN
    chains (r106..r126 + r127)
  - the 2_epoch chain TWENTY-FOURTH reading (NINETEEN chains)
  - the new-legs set-equal legs gain the NINETEENTH member (r127)
  - the hole rider's TWENTY-FIRST derivation
  - the naming-era leg at BOTH faces
  - D74 ORDINARY EXERCISE (fourteenth -> fifteenth)
  - the r127 chain-load insert (the NINETEENTH member joins in section 3)
  - THE PRINT-LINE GHOST REPAIR (the full line, byte-pinned; the D82-class
    repair in the authoring source)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep30-r127.py")
DST = os.path.join(HERE, "watch-sweep31-r128.py")
EMD = "\u2014"

with open(SRC, encoding="utf-8") as f:
    src = f.read()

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
crep('"r127-headline.json"', '"r128-headline.json"', 1)
crep('with open(os.path.join(RESULTS, "r127-watch-sweep30.json"), "w")',
     'with open(os.path.join(RESULTS, "r128-watch-sweep31.json"), "w")', 1)

# ==== 2. counters ====
crep('"sweep_n": 30,', '"sweep_n": 31,', 1)
crep('"maintenance_read_n": 24,', '"maintenance_read_n": 25,', 1)
crep('"run": 127,', '"run": 128,', 1)

# ==== 3. r127 chain load (the NINETEENTH member; needle from the READ
# BYTES — the r126 load block, probed byte-exact incl. indent) ====
r126_block = ('    r126_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r126-watch-sweep29.json")))\n')
assert src.count(r126_block) == 1, "r126 load block anchor missing"
src = src.replace(r126_block, r126_block +
    '    r127_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r127-watch-sweep30.json")))\n')
n_repl += 1

# ==== 4. epoch chain: r127 assignments + set-equal + conjunct ====
crep('    epoch_r126 = r126_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r126 = r126_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r127 = r127_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r126 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r126)\n',
     '    epoch_set_equal_r126 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r126)\n'
     '    epoch_set_equal_r127 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r127)\n', 1)
crep('                         and epoch_set_equal_r126)\n',
     '                         and epoch_set_equal_r126\n'
     '                         and epoch_set_equal_r127)\n', 1)

# ==== 5. tokenhead: r127 chain member ====
crep('        and thd[t]["set_equal_vs_r125"]\n'
     '        and thd[t]["set_equal_vs_r126"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r125"]\n'
     '        and thd[t]["set_equal_vs_r126"]\n'
     '        and thd[t]["set_equal_vs_r127"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r126 = r126_sw["tokenhead_direct"]\n',
     '    thd_r126 = r126_sw["tokenhead_direct"]\n'
     '    thd_r127 = r127_sw["tokenhead_direct"]\n', 1)
crep('    thd_r126_owners = 1  # r126 rides the same record dict\n',
     '    thd_r126_owners = 1  # r126 rides the same record dict\n'
     '    thd_r127_owners = 1  # r127 rides the same record dict\n', 1)
crep('        set_eq_126 = (sorted(s_ids)\n'
     '                      == thd_r126[tok]["captured_ids_full"])\n',
     '        set_eq_126 = (sorted(s_ids)\n'
     '                      == thd_r126[tok]["captured_ids_full"])\n'
     '        set_eq_127 = (sorted(s_ids)\n'
     '                      == thd_r127[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r126": set_eq_126}\n',
     '                    "set_equal_vs_r126": set_eq_126,\n'
     '                    "set_equal_vs_r127": set_eq_127}\n', 1)

# ==== 6. new_legs_r127_equal dict (after the r126 dict block) ====
nl126 = ('    new_legs_r126_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r126_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl126) == 1, "new_legs r126 block anchor missing"
src = src.replace(nl126, nl126 +
    '    new_legs_r127_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r127_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ==== 7. the full-OUT new-legs block: add the r127 key ====
crep('           "new_legs_r126_set_equal": new_legs_r126_equal,\n',
     '           "new_legs_r126_set_equal": new_legs_r126_equal,\n'
     '           "new_legs_r127_set_equal": new_legs_r127_equal,\n', 1)

# ==== 8. the HEADLINE new-legs block: add the r127 key ====
crep('\n        "new_legs_r126_set_equal": new_legs_r126_equal,\n',
     '\n        "new_legs_r126_set_equal": new_legs_r126_equal,\n'
     '        "new_legs_r127_set_equal": new_legs_r127_equal,\n', 1)

# ==== 9. the HEADLINE tokenhead summary: add the r127 entry ====
crep('                                 "set_equal_vs_r125":\n'
     '                                     v["set_equal_vs_r125"],\n'
     '                                 "set_equal_vs_r126":\n'
     '                                     v["set_equal_vs_r126"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r125":\n'
     '                                     v["set_equal_vs_r125"],\n'
     '                                 "set_equal_vs_r126":\n'
     '                                     v["set_equal_vs_r126"],\n'
     '                                 "set_equal_vs_r127":\n'
     '                                     v["set_equal_vs_r127"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ==== 10. comments/labels: NINETEENTH->TWENTIETH, EIGHTEEN->NINETEEN,
# sweep-30->31, form-string r128 ==== 
crep('the sweep-30 fire (the NINETEENTH chain',
     'the sweep-31 fire (the TWENTIETH chain', 1)
crep('    # (h) SWEEP-30 CERTIFICATE captures (the NINETEENTH reading: '
     'set-equal\n',
     '    # (h) SWEEP-31 CERTIFICATE captures (the TWENTIETH reading: '
     'set-equal\n', 1)
crep('L4 search-route (sweep-30 certificate leg)',
     'L4 search-route (sweep-31 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the NINETEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 EIGHTEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWENTIETH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127 NINETEEN-chain\n'
     '    # certificate)\n', 1)

# ==== 11. THE PRINT-LINE GHOST REPAIR (the D82-class find; the FULL line
# byte-pinned from the parent by pin-r129-facts.py): the parent's print
# carries the r126 leaf while the module writes r127-*; the repair lands
# the WHOLE line at the r128-* form — the ghost dies HERE ====
crep('print("SWEEP-30 CRAWL COMPLETE -> results/r126-watch-sweep29.json")',
     'print("SWEEP-31 CRAWL COMPLETE -> results/r128-watch-sweep31.json")', 1)

# ==== 12. the out-form MAINTENANCE block (whole 4-line literal, probed
# bytes) + body prose ====
crep('"MAINTENANCE form (the NINETEENTH reading vs the "\n'
     '                    "eighteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the TWENTIETH reading vs the "\n'
     '                    "nineteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126+r127 "\n'
     '                    "certificate) "\n', 1)
crep('the r127 registered sweep-30 form',
     'the r128 registered sweep-31 form', 1)
crep("the D74 rule's FOURTEENTH ORDINARY exercise ",
     "the D74 rule's FIFTEENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTY-THIRD reading)',
     '+ the 2_epoch chain (TWENTY-FOURTH reading)', 1)

# ==== 13. the hole rider: TWENTIETH -> TWENTY-FIRST (em-dash sites
# re-emitted byte-exactly, the census leg's standing rule) ====
crep('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTIETH '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTY-FIRST '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTIETH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTY-FIRST "\n'
     '                 "independent derivation)"', 1)
crep('"TWENTIETH derivation) + the naming-era leg at BOTH "',
     '"TWENTY-FIRST derivation) + the naming-era leg at BOTH "', 1)

# ==== 14. the docstring: re-authored wholesale (the r115 rev-2 lesson;
# RUN register = the D83 instrument register (record run 128)) ====
parent_doc_em = doc.count(EMD)
new_doc = (
    '"""watch-sweep31-r128.py ' + EMD + ' RUN 128: the cross-scale falsifier watch\'s\n'
    'SWEEP 31 (the TWENTY-FIFTH maintenance read; $0) ' + EMD + ' the r128 registered\n'
    'form, cloned from watch-sweep30-r127.py by the D68 registered clone rule\n'
    '(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;\n'
    'the disclosed diffs: sweep_n 31, maintenance_read_n 25, result files\n'
    'r128-*, the tokenhead triple at the TWENTIETH reading, the 2_epoch chain\n'
    'TWENTY-FOURTH reading, the hole rider\'s TWENTY-FIRST derivation, the naming-era\n'
    'leg at BOTH faces, the certificate chains\' NINETEEN-chain form ' + EMD + ' the r127\n'
    'capture rides the prior-reading side) AND the D75 counted-replace\n'
    'discipline (every transform asserted at its expected count).\n'
    '\n'
    'D74 ORDINARY EXERCISE (fifteenth): this run OWNS this module\'s name (written\n'
    'by the owning lane BEFORE any execution; the run-100 pre-registration\n'
    'rule applies at INTENT time ' + EMD + ' this file\'s own docstring is the\n'
    'registration; the fire below is the ONLY execution of THIS name this run).\n'
    '\n'
    'THE EM-DASH DISCIPLINE (the r120 subfamily\'s registered form): every\n'
    'counted replace re-emits U+2014 where the parent carried U+2014; the\n'
    'prefire gate\'s leg-11 census compares totals, expected delta 0.\n'
    '\n'
    'THE WHITESPACE RULE (the r121 registration) + D86 + D87 + D88: needles AND\n'
    'expectations re-derived from the parent\'s READ BYTES (probe-then-patch;\n'
    'probe-r129-needles.py pinned 46 forms GREEN in DERIVE mode before\n'
    'authoring), never re-typed from memory; post-state checks run on the\n'
    'WRITTEN child.\n'
    '\n'
    'THE PRINT-LINE GHOST REPAIR (the D82-class find, disclosed): the parent\'s\n'
    'print line carried the r126-watch-sweep29.json leaf while the module\n'
    'writes r127-* (the wholesale-ghost class that passed every prior gate\n'
    'because the census counts quoted forms only. THIS clone repairs the FULL\n'
    'print line to the r128 leaf: the repair lands in the AUTHORING SOURCE\n'
    '(output-repair without source-repair is a subscription).\n'
    '\n'
    'CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination\n'
    'is the LINEAGE\'S OWN (watch-sweep30-r127.py <- watch-sweep29-r126.py <-\n'
    'watch-sweep28-r125.py <- watch-sweep27-r124.py <- watch-sweep26-r123.py <-\n'
    'watch-sweep25-r122.py <- watch-sweep24-r121.py <- watch-sweep23-r120.py <-\n'
    'the r110 Link-header form), copied byte-exactly ' + EMD + ' this clone does NOT use\n'
    '"&page=N" pagination; the r110 draft defect (its own first draft invented\n'
    'pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,\n'
    'and the rule for every future sweep = pagination byte-derived from the\n'
    'lineage module, never reinvented.\n'
    '\n'
    'THE TWENTY-FIFTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:\n'
    '  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).\n'
    '  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).\n'
    '  (iii) tokenhead TWENTIETH reading 1/1/1 set-equal vs the NINETEEN chains\n'
    '        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117\n'
    '        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126\n'
    '        + r127).\n'
    '  (iv)  2_epoch TWENTY-FOURTH reading chain-equal (NINETEEN chains).\n'
    '  (v)   naming-era leg BOTH faces.\n'
    '  (vi)  hole rider TWENTY-FIRST derivation (30/9/21/0/0).\n'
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
    'token r128': ('"run": 128', 1),
    'run 127 GONE': ('"run": 127,', 0),
    'sweep_n 31': ('"sweep_n": 31', 1),
    'maint 25': ('"maintenance_read_n": 25', 1),
    # write targets: the ONLY with-open writes are r128-*
    'write-open r128 out': (
        'with open(os.path.join(RESULTS, "r128-watch-sweep31.json"), "w")', 1),
    'write-open r128 headline': (
        'with open(os.path.join(RESULTS, "r128-headline.json"), "w")', 1),
    'write-open r127 GONE': (
        'with open(os.path.join(RESULTS, "r127-watch-sweep30.json"), "w")', 0),
    # the chain reads: r126 read + the NEW r127 read
    'r127 chain load': ('r127_sw = json.load', 1),
    'r126 chain still present': ('r126_sw = json.load', 1),
    # epoch
    'epoch_r127': ('    epoch_r127 = r127_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r127': ('    epoch_set_equal_r127 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r127)', 1),
    'conjunct r126 open': ('                         and '
                           'epoch_set_equal_r126\n', 1),
    'conjunct r126 close GONE': ('                         and '
                                 'epoch_set_equal_r126)\n', 0),
    # tokenhead
    'thd_r127': ('    thd_r127 = r127_sw["tokenhead_direct"]', 1),
    'thd_r127_owners': ('    thd_r127_owners = 1  # r127 rides the same '
                        'record dict', 1),
    'set_eq_127 once': ('        set_eq_127 = (sorted(s_ids)', 1),
    'live-dict r127 once': ('                    "set_equal_vs_r127": '
                            'set_eq_127}', 1),
    'holds conjunct r127': ('        and thd[t]["set_equal_vs_r127"]', 1),
    'holds r126 still present': ('        and thd[t]["set_equal_vs_r126"]', 1),
    'summary r127': ('                                 '
                     '"set_equal_vs_r127":\n'
                     '                                     '
                     'v["set_equal_vs_r127"]}', 1),
    'new_legs_r127_equal': ('    new_legs_r127_equal = {', 1),
    'full-out r127 key': ('           "new_legs_r127_set_equal": '
                          'new_legs_r127_equal,', 1),
    'headline r127 key': ('\n        "new_legs_r127_set_equal": '
                          'new_legs_r127_equal,', 1),
    # comments/labels
    'comment (a) TWENTIETH': ('the sweep-31 fire (the TWENTIETH chain', 1),
    'comment (h)': ('    # (h) SWEEP-31 CERTIFICATE captures (the TWENTIETH '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-31 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124'
                    '+r125+r126+r127 NINETEEN-chain', 1),
    'print SWEEP-31 full line': ('print("SWEEP-31 CRAWL COMPLETE -> '
                                 'results/r128-watch-sweep31.json")', 1),
    'print ghost GONE': ('results/r126-watch-sweep29.json")', 0),
    'print SWEEP-30 GONE': ('SWEEP-30 CRAWL', 0),
    'MAINTENANCE TWENTIETH': ('"MAINTENANCE form (the TWENTIETH reading vs '
                              'the "', 1),
    'nineteen-chain cert': ('"nineteen-chain r106+r107+r109+r110+r112+r113"',
                            1),
    'eighteen-cert GONE': ('"eighteen-chain r106+r107+r109+r110+r112+r113"',
                           0),
    'cert chain r127 member REAL': ('"+r115+r116+r117+r118+r119+r120+r121'
                                    '+r122+r123+r124+r125+r126+r127 "', 1),
    'D74 FIFTEENTH out': ("the D74 rule's FIFTEENTH ORDINARY exercise", 1),
    'D74 FOURTEENTH GONE': ("the D74 rule's FOURTEENTH ORDINARY exercise", 0),
    'docstring r128 wrapped': ('SWEEP 31 (the TWENTY-FIFTH maintenance read; '
                               '$0) ' + EMD + ' the r128 registered', 1),
    'docstring form-line wrap': ('the r128 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    'docstring ghost repair': ('THE PRINT-LINE GHOST REPAIR', 1),
    '2_epoch TWENTY-FOURTH out': ('+ the 2_epoch chain (TWENTY-FOURTH '
                                  'reading)', 1),
    'TWENTY-FIRST out': ('"TWENTY-FIRST derivation) + the naming-era leg at '
                         'BOTH "', 1),
    'TWENTIETH-derivation GONE': ('"TWENTIETH derivation) + the naming-era '
                                  'leg at BOTH "', 0),
    'hole comment TWENTY-FIRST': ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
                                  ' the TWENTY-FIRST independent derivation',
                                  1),
    'hole layer TWENTY-FIRST': ("\"re-derived on THIS run's live L1 " + EMD +
                                ' the TWENTY-FIRST "', 1),
    'docstring TWENTY-FIFTH': ('SWEEP 31 (the TWENTY-FIFTH maintenance '
                               'read; $0)', 1),
    'docstring tokenhead TWENTIETH': ('tokenhead TWENTIETH reading 1/1/1 '
                                      'set-equal vs the NINETEEN chains', 1),
    'docstring epoch TWENTY-FOURTH': ('2_epoch TWENTY-FOURTH reading '
                                      'chain-equal (NINETEEN chains)', 1),
    'docstring hole TWENTY-FIRST': ('hole rider TWENTY-FIRST derivation '
                                    '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (fifteenth)', 1),
    # invariants that must NOT move
    'docstring clone-source': ('watch-sweep30-r127.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': (EMD, 11),
    'name GONE': ('the r127 registered sweep-30 form', 0),
    # the chain-read leaves: r126 x1 (its chain load), r127 x1 (its chain
    # load; the print ghost dead), the write leaves r128-*
    'r126 watch leaf as chain-read': ('"r126-watch-sweep29.json"', 1),
    'r127 watch leaf as chain-read': ('"r127-watch-sweep30.json"', 1),
    'r127 headline leaf GONE': ('"r127-headline.json"', 0),
    'r126 headline leaf GONE': ('"r126-headline.json"', 0),
}
missing = []
for k, (needle, exp) in checks.items():
    n = written.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep31-r128.py")