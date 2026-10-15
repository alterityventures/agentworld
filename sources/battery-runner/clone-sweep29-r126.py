"""clone-sweep29-r126.py — RUN 127: authors watch-sweep29-r126.py by name,
cloned from watch-sweep28-r125.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 THIRTEENTH ORDINARY EXERCISE (the r126 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 126 = invocation 127 - 1); rows/entries count INVOCATIONS.

THE WHITESPACE RULE (the r121 registration, applied at every transform) +
D86 (the r126 registration): needles AND expectations re-derived from the
parent's READ BYTES (probe-r127-needles.py pinned every needle at its
expected count BEFORE authoring; 42 needles GREEN after ONE disclosed
expectation error — the probe's OWN docstring needle composed from memory
of a phrase the parent's live bytes wrap across a line — the D86 class's
second ordinary exercise, caught at count 0, zero wrong bytes; probes
never write), post-state checks run on the WRITTEN child.

Clone transforms (each disclosed, each counted):
  - sweep_n 28 -> 29; maintenance_read_n 22 -> 23; run 125 -> 126
    (the module's OWN record's "run" field reads the AUTHORING-1
    instrument register per D83: authored r127, record run 126, row r127)
  - result files r125-* -> r126-*
  - the tokenhead triple at the EIGHTEENTH reading, set-equal vs SEVENTEEN
    chains (r106..r124 + r125)
  - the 2_epoch chain TWENTY-SECOND reading (SEVENTEEN chains)
  - the new-legs set-equal legs gain the SEVENTEENTH member (r125)
  - the hole rider's NINETEENTH derivation
  - D74 ORDINARY EXERCISE (twelfth -> thirteenth) - docstring + out-form both
  - the naming-era/other registered comments carried forward
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep28-r125.py")
DST = os.path.join(HERE, "watch-sweep29-r126.py")
EMD = chr(0x2014)

with open(SRC, encoding="utf-8") as f:
    src = f.read()

# ==== step 0: em-dash census diagnostics on the parent (probe-then-patch:
# the docstring em sites printed so the wholesale re-author is derived
# from the live bytes, never memory) ====
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
doc = src[:doc_end]
body = src[doc_end:]
print(f"parent doc em-dashes: {doc.count(EMD)} | body: {body.count(EMD)}"
      f" | total: {src.count(EMD)}")
pos = 0
while True:
    idx = doc.find(EMD, pos)
    if idx < 0:
        break
    print(f"  doc em@{idx}: {doc[max(0, idx-45):idx+45]!r}")
    pos = idx + 1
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


# ---- 0. the pagination mechanism: verify the _crawl block byte-presence ----
crawl_start = src.find("def _crawl(base, max_pages=10):")
crawl_end = src.find("def _fold_cs", crawl_start)
assert crawl_start > 0 and crawl_end > crawl_start, "crawl block not found"
crawl_block = src[crawl_start:crawl_end]
assert 'link.split("<")[1].split(">")[0]' in crawl_block, (
    "pagination needle missing - ABORT")
assert "'rel=\"next\"'" in crawl_block, "Link-header needle missing - ABORT"
page_n_before = src.count("&page=N")
assert page_n_before == 1, (
    f"unexpected &page=N pagination count {page_n_before} - ABORT "
    "(the only legitimate occurrence is the docstring's D68 warning)")

# ---- 1. result-file renames FIRST (write targets only; the chain-load
# needle re-inserted in section 3 re-introduces the r125-* read form) ----
crep('r125-watch-sweep28.json', 'r126-watch-sweep29.json', 2)
crep('"r125-headline.json"', '"r126-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 28,', '"sweep_n": 29,', 1)
crep('"maintenance_read_n": 22,', '"maintenance_read_n": 23,', 1)
crep('"run": 125,', '"run": 126,', 1)

# ---- 3. r125 chain load (the SEVENTEENTH member; needle from the READ
# BYTES — the r124_sw load block, probed byte-exact incl. indent) ----
r124_block = ('    r124_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r124-watch-sweep27.json")))\n')
assert src.count(r124_block) == 1, "r124 load block anchor missing"
src = src.replace(r124_block, r124_block +
    '    r125_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r125-watch-sweep28.json")))\n')
n_repl += 1

# ---- 4. epoch chain: r125 assignments + set-equal + conjunct ----
crep('    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r124 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r124)\n',
     '    epoch_set_equal_r124 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r124)\n'
     '    epoch_set_equal_r125 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r125)\n', 1)
crep('                         and epoch_set_equal_r124)\n',
     '                         and epoch_set_equal_r124\n'
     '                         and epoch_set_equal_r125)\n', 1)

# ---- 5. tokenhead: r125 chain member ----
crep('        and thd[t]["set_equal_vs_r124"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r124"]\n'
     '        and thd[t]["set_equal_vs_r125"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r124 = r124_sw["tokenhead_direct"]\n',
     '    thd_r124 = r124_sw["tokenhead_direct"]\n'
     '    thd_r125 = r125_sw["tokenhead_direct"]\n', 1)
crep('    thd_r124_owners = 1  # r124 rides the same record dict\n',
     '    thd_r124_owners = 1  # r124 rides the same record dict\n'
     '    thd_r125_owners = 1  # r125 rides the same record dict\n', 1)
crep('        set_eq_124 = (sorted(s_ids)\n'
     '                      == thd_r124[tok]["captured_ids_full"])\n',
     '        set_eq_124 = (sorted(s_ids)\n'
     '                      == thd_r124[tok]["captured_ids_full"])\n'
     '        set_eq_125 = (sorted(s_ids)\n'
     '                      == thd_r125[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r124": set_eq_124}\n',
     '                    "set_equal_vs_r124": set_eq_124,\n'
     '                    "set_equal_vs_r125": set_eq_125}\n', 1)

# ---- 6. new_legs_r125_equal dict (after the r124 dict block) ----
nl124 = ('    new_legs_r124_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r124_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl124) == 1, "new_legs r124 block anchor missing"
src = src.replace(nl124, nl124 +
    '    new_legs_r125_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r125_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ---- 7. the full-OUT new-legs block: add the r125 key ----
crep('           "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '           "new_legs_r125_set_equal": new_legs_r125_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r125 key ----
# (the parent sits r124/r125-adjacent to tokenhead_direct — probed bytes)
crep('        "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n',
     '        "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '        "new_legs_r125_set_equal": new_legs_r125_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r125 entry ----
# (the parent's LAST pair is r124 — probed bytes)
crep('                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"],\n'
     '                                 "set_equal_vs_r125":\n'
     '                                     v["set_equal_vs_r125"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: SEVENTEENTH->EIGHTEENTH->NINETEENTH, sweep-28->29 ----
crep('the sweep-28 fire (the SEVENTEENTH chain',
     'the sweep-29 fire (the EIGHTEENTH chain', 1)
crep('    # (h) SWEEP-28 CERTIFICATE captures (the SEVENTEENTH reading: '
     'set-equal\n'
     '    # vs all SIXTEEN prior chains)\n',
     '    # (h) SWEEP-29 CERTIFICATE captures (the EIGHTEENTH reading: '
     'set-equal\n'
     '    # vs all SEVENTEEN prior chains)\n', 1)
crep('L4 search-route (sweep-28 certificate leg)',
     'L4 search-route (sweep-29 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SEVENTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 SIXTEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the EIGHTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 SEVENTEEN-chain\n'
     '    # certificate)\n', 1)
crep('print("SWEEP-28 CRAWL COMPLETE', 'print("SWEEP-29 CRAWL COMPLETE', 1)

# ---- 11. the out-form MAINTENANCE block (whole 4-line literal; probed
# bytes) + body prose ----
crep('"MAINTENANCE form (the SEVENTEENTH reading vs the "\n'
     '                    "sixteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the EIGHTEENTH reading vs the "\n'
     '                    "seventeen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 "\n'
     '                    "certificate) "\n', 1)
crep('the r125 registered sweep-28 form', 'the r126 registered sweep-29 form', 1)
crep("the D74 rule's TWELFTH ORDINARY exercise ",
     "the D74 rule's THIRTEENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTY-FIRST reading)',
     '+ the 2_epoch chain (TWENTY-SECOND reading)', 1)

# ---- 12. the hole rider: EIGHTEENTH -> NINETEENTH (em-dash sites
# re-emitted byte-exactly, the census leg's standing rule) ----
crep('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the EIGHTEENTH '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the NINETEENTH '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 ' + EMD + ' the EIGHTEENTH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 ' + EMD + ' the NINETEENTH "\n'
     '                 "independent derivation)"', 1)
crep('"EIGHTEENTH derivation) + the naming-era leg at BOTH "',
     '"NINETEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 13. the OUT-dict form string's run-reference (unique check) ----
n_form = src.count('the r126 registered sweep-29 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson;
# RUN register = the D83 instrument register (record run 126)) ----
parent_doc_em = doc.count(EMD)
new_doc = ('"""watch-sweep29-r126.py ' + EMD + ' RUN 126: the cross-scale falsifier watch\'s\n'
  'SWEEP 29 (the TWENTY-THIRD maintenance read; $0) ' + EMD + ' the r126 registered\n'
  'form, cloned from watch-sweep28-r125.py by the D68 registered clone rule\n'
  '(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;\n'
  'the disclosed diffs: sweep_n 29, maintenance_read_n 23, result files\n'
  'r126-*, the tokenhead triple at the EIGHTEENTH reading, the 2_epoch chain\n'
  'TWENTY-SECOND reading, the hole rider\'s NINETEENTH derivation, the naming-era\n'
  'leg at BOTH faces, the certificate chains\' SEVENTEEN-chain form ' + EMD + ' the r125\n'
  'capture rides the prior-reading side) AND the D75 counted-replace\n'
  'discipline (every transform asserted at its expected count).\n'
  '\n'
  'D74 ORDINARY EXERCISE (thirteenth): this run OWNS this module\'s name (written\n'
  'by the owning lane BEFORE any execution; the run-100 pre-registration\n'
  'rule applies at INTENT time ' + EMD + ' this file\'s own docstring is the\n'
  'registration; the fire below is the ONLY execution of THIS name this run).\n'
  '\n'
  'THE EM-DASH DISCIPLINE (the r120 subfamily\'s registered form): every\n'
  'counted replace re-emits U+2014 where the parent carried U+2014; the\n'
  'prefire gate\'s leg-11 census compares totals, expected delta 0.\n'
  '\n'
  'THE WHITESPACE RULE (the r121 registration): needles re-derived from the\n'
  'parent\'s READ BYTES (probe-then-patch), never re-typed from memory;\n'
  'post-state checks run on the WRITTEN child.\n'
  '\n'
  'CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination\n'
  'is the LINEAGE\'S OWN (watch-sweep28-r125.py <- watch-sweep27-r124.py <-\n'
  'watch-sweep26-r123.py <- watch-sweep25-r122.py <- watch-sweep24-r121.py <-\n'
  'watch-sweep23-r120.py <- watch-sweep22-r119.py <- watch-sweep21-r118.py <-\n'
  'the r110 Link-header form), copied byte-exactly ' + EMD + ' this clone does NOT use\n'
  '"&page=N" pagination; the r110 draft defect (its own first draft invented\n'
  'pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,\n'
  'and the rule for every future sweep = pagination byte-derived from the\n'
  'lineage module, never reinvented.\n'
  '\n'
  'THE TWENTY-THIRD MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:\n'
  '  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).\n'
  '  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).\n'
  '  (iii) tokenhead EIGHTEENTH reading 1/1/1 set-equal vs the SEVENTEEN chains\n'
  '        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117\n'
  '        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125).\n'
  '  (iv)  2_epoch TWENTY-SECOND reading chain-equal (SEVENTEEN chains).\n'
  '  (v)   naming-era leg BOTH faces.\n'
  '  (vi)  hole rider NINETEENTH derivation (30/9/21/0/0).\n'
  '  (vii) LIVE captures persisted FULL (the D39 rule).\n'
  '"""')
nd_em = new_doc.count(EMD)
assert nd_em == parent_doc_em, (
    f"docstring em-dash census mismatch: new {nd_em} != parent-doc "
    f"{parent_doc_em} (the r120 class; repair from the printed sites)")
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2; on the WRITTEN child) ====
written = open(DST, encoding="utf-8").read()
checks = {
    'token r126': ('"run": 126', 1),
    'sweep_n 29': ('"sweep_n": 29', 1),
    'maint 23': ('"maintenance_read_n": 23', 1),
    'r125 chain load': ('r125_sw = json.load', 1),
    'r125 watch file (chain read)': ('"r125-watch-sweep28.json"', 1),
    'r126 out json (writes)': ('r126-watch-sweep29.json', 2),
    'r126 headline json': ('"r126-headline.json"', 1),
    'no old headline name': ('"r125-headline.json"', 0),
    'r124 chain still present': ('r124_sw = json.load', 1),
    'epoch_r125': ('    epoch_r125 = r125_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r125': ('    epoch_set_equal_r125 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r125)', 1),
    'conjunct r124 open': ('                         and '
                           'epoch_set_equal_r124\n', 1),
    'conjunct r124 close GONE': ('                         and '
                                 'epoch_set_equal_r124)\n', 0),
    'thd_r125': ('    thd_r125 = r125_sw["tokenhead_direct"]', 1),
    'thd_r125_owners': ('    thd_r125_owners = 1  # r125 rides the same '
                        'record dict', 1),
    'set_eq_125 once': ('        set_eq_125 = (sorted(s_ids)', 1),
    'live-dict r125 once': ('                    "set_equal_vs_r125": '
                            'set_eq_125}', 1),
    'holds conjunct r125': ('        and thd[t]["set_equal_vs_r125"]', 1),
    'holds r124 still present': ('        and thd[t]["set_equal_vs_r124"]', 1),
    'summary r125': ('                                 '
                     '"set_equal_vs_r125":\n'
                     '                                     '
                     'v["set_equal_vs_r125"]}', 1),
    'new_legs_r125_equal': ('    new_legs_r125_equal = {', 1),
    'full-out r125 key': ('           "new_legs_r125_set_equal": '
                          'new_legs_r125_equal,', 1),
    'headline r125 key': ('\n        "new_legs_r125_set_equal": '
                          'new_legs_r125_equal,', 1),
    'comment (a) EIGHTEENTH': ('the sweep-29 fire (the EIGHTEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-29 CERTIFICATE captures (the EIGHTEENTH '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-29 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124'
                    '+r125 SEVENTEEN-chain', 1),
    'print SWEEP-29': ('print("SWEEP-29 CRAWL COMPLETE', 1),
    'print SWEEP-28 GONE': ('SWEEP-28 CRAWL', 0),
    'MAINTENANCE EIGHTEENTH': ('"MAINTENANCE form (the EIGHTEENTH reading vs '
                               'the "', 1),
    'seventeen-chain cert': ('"seventeen-chain r106+r107+r109+r110+r112+r113"',
                             1),
    'sixteen-cert GONE': ('"sixteen-chain r106+r107+r109+r110+r112+r113"',
                          0),
    'cert chain r125 member': ('"+r115+r116+r117+r118+r119+r120+r121+r122'
                               '+r123+r124+r125 "', 1),
    'D74 THIRTEENTH out': ("the D74 rule's THIRTEENTH ORDINARY exercise", 1),
    'D74 TWELFTH GONE': ("the D74 rule's TWELFTH ORDINARY exercise", 0),
    'docstring r126 wrapped': ('SWEEP 29 (the TWENTY-THIRD maintenance read; '
                               '$0) ' + EMD + ' the r126 registered', 1),
    'docstring form-line wrap': ('the r126 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch TWENTY-SECOND out': ('+ the 2_epoch chain (TWENTY-SECOND reading)',
                                  1),
    'NINETEENTH out': ('"NINETEENTH derivation) + the naming-era leg at '
                       'BOTH "', 1),
    'EIGHTEENTH-derivation GONE': ('"EIGHTEENTH derivation) + the naming-era '
                                   'leg at BOTH "', 0),
    'hole comment NINETEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
                                ' the NINETEENTH independent derivation', 1),
    'hole layer NINETEENTH': ("\"re-derived on THIS run's live L1 " + EMD +
                              ' the NINETEENTH "', 1),
    'docstring TWENTY-THIRD': ('SWEEP 29 (the TWENTY-THIRD maintenance read; '
                               '$0)', 1),
    'docstring tokenhead EIGHTEENTH': ('tokenhead EIGHTEENTH reading 1/1/1 '
                                       'set-equal vs the SEVENTEEN chains', 1),
    'docstring epoch TWENTY-SECOND': ('2_epoch TWENTY-SECOND reading '
                                      'chain-equal (SEVENTEEN chains)', 1),
    'docstring hole NINETEENTH': ('hole rider NINETEENTH derivation '
                                  '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (thirteenth)', 1),
    'docstring clone-source x2': ('watch-sweep28-r125.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': (EMD, 11),
    'no parent form string': ('the r125 registered sweep-28 form', 0),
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
print("PY_COMPILE OK -> watch-sweep29-r126.py")