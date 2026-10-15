"""clone-sweep30-r127.py — RUN 128: authors watch-sweep30-r127.py by name,
cloned from watch-sweep29-r126.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 FOURTEENTH ORDINARY EXERCISE (the r127 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 127 = invocation 128 - 1); rows/entries count INVOCATIONS.

THE WHITESPACE RULE (r121) + D86 + D87 (the r127 registration, applied at
every transform): needles AND expectations re-derived from the parent's
READ BYTES — probe-r128-needles.py pinned all 44 forms at their expected
counts BEFORE authoring (PROBE GREEN after THREE disclosed in-probe
catch classes: the v[0]-on-strings character-count structure error; the
to-be-state expectation set derived from lineage memory instead of the
parent's live bytes [sweep_n 28/maint 22/run 125 vs the live 29/23/126];
the U+2019 apostrophe composed from memory where the parent carries
ASCII U+0027 — plus the URL-suffix expectations corrected 11/6 -> 7/5
from the live grep). Probes never write.

Clone transforms (each disclosed, each counted; count 30 total):
  - sweep_n 29 -> 30; maintenance_read_n 23 -> 24; run 126 -> 127
    (the module's OWN record's "run" field reads the AUTHORING-1
    instrument register per D83: authored r128, record run 127, row 128)
  - result files r126-* -> r127-*
  - the tokenhead triple at the NINETEENTH reading, set-equal vs EIGHTEEN
    chains (r106..r125 + r126)
  - the 2_epoch chain TWENTY-THIRD reading (EIGHTEEN chains)
  - the new-legs set-equal legs gain the EIGHTEENTH member (r126)
  - the hole rider's TWENTIETH derivation
  - the naming-era leg at BOTH faces
  - D74 ORDINARY EXERCISE (thirteenth -> fourteenth)
  - the r126 chain-load insert (the SEVENTEENTH member joins in section 3)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep29-r126.py")
DST = os.path.join(HERE, "watch-sweep30-r127.py")
EMD = "\u2014"

with open(SRC, encoding="utf-8") as f:
    src = f.read()

# ==== step 0: em-dash census diagnostics on the parent (probe-then-patch:
# the doc em sites printed so the wholesale re-author is derived from the
# live bytes, never memory) ====
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
doc = src[:doc_end]
body = src[doc_end:]
print(f"parent doc em-dashes: {doc.count(EMD)} | body: {body.count(EMD)} "
      f"| total: {src.count(EMD)}")
pos = 0
while True:
    idx = doc.find(EMD, pos)
    if idx < 0:
        break
    print(f"  doc em@{idx}: {doc[max(0, idx - 45):idx + 45]!r}")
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

# ==== 1. result-file renames FIRST (this parent's write targets already
# carry the r126-* form: 2 written files + the chain-read rename) ====
crep('"r126-headline.json"', '"r127-headline.json"', 1)
crep('with open(os.path.join(RESULTS, "r126-watch-sweep29.json"), "w")',
     'with open(os.path.join(RESULTS, "r127-watch-sweep30.json"), "w")', 1)
# the r126 watch-name's OTHER form (the print line carries the r126-*
# leaf; the pre-fire census will demand the r127-* write pair)


# ==== 2. counters ====
crep('"sweep_n": 29,', '"sweep_n": 30,', 1)
crep('"maintenance_read_n": 23,', '"maintenance_read_n": 24,', 1)
crep('"run": 126,', '"run": 127,', 1)

# ==== 3. r126 chain load (the EIGHTEENTH member; needle from the READ
# BYTES — the r125 load block, probed byte-exact incl. indent) ====
r125_block = ('    r125_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r125-watch-sweep28.json")))\n')
assert src.count(r125_block) == 1, "r125 load block anchor missing"
src = src.replace(r125_block, r125_block +
    '    r126_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r126-watch-sweep29.json")))\n')
n_repl += 1

# ==== 4. epoch chain: r126 assignments + set-equal + conjunct ====
crep('    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r125 = r125_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r126 = r126_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r125 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r125)\n',
     '    epoch_set_equal_r125 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r125)\n'
     '    epoch_set_equal_r126 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r126)\n', 1)
crep('                         and epoch_set_equal_r125)\n',
     '                         and epoch_set_equal_r125\n'
     '                         and epoch_set_equal_r126)\n', 1)

# ==== 5. tokenhead: r126 chain member ====
crep('        and thd[t]["set_equal_vs_r124"]\n'
     '        and thd[t]["set_equal_vs_r125"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r124"]\n'
     '        and thd[t]["set_equal_vs_r125"]\n'
     '        and thd[t]["set_equal_vs_r126"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r125 = r125_sw["tokenhead_direct"]\n',
     '    thd_r125 = r125_sw["tokenhead_direct"]\n'
     '    thd_r126 = r126_sw["tokenhead_direct"]\n', 1)
crep('    thd_r125_owners = 1  # r125 rides the same record dict\n',
     '    thd_r125_owners = 1  # r125 rides the same record dict\n'
     '    thd_r126_owners = 1  # r126 rides the same record dict\n', 1)
crep('        set_eq_125 = (sorted(s_ids)\n'
     '                      == thd_r125[tok]["captured_ids_full"])\n',
     '        set_eq_125 = (sorted(s_ids)\n'
     '                      == thd_r125[tok]["captured_ids_full"])\n'
     '        set_eq_126 = (sorted(s_ids)\n'
     '                      == thd_r126[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r125": set_eq_125}\n',
     '                    "set_equal_vs_r125": set_eq_125,\n'
     '                    "set_equal_vs_r126": set_eq_126}\n', 1)

# ==== 6. new_legs_r126_equal dict (after the r125 dict block) ====
nl125 = ('    new_legs_r125_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r125_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl125) == 1, "new_legs r125 block anchor missing"
src = src.replace(nl125, nl125 +
    '    new_legs_r126_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r126_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ==== 7. the full-OUT new-legs block: add the r126 key ====
crep('           "new_legs_r125_set_equal": new_legs_r125_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r125_set_equal": new_legs_r125_equal,\n'
     '           "new_legs_r126_set_equal": new_legs_r126_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ==== 8. the HEADLINE new-legs block: add the r126 key ====
crep('\n        "new_legs_r125_set_equal": new_legs_r125_equal,\n',
     '\n        "new_legs_r125_set_equal": new_legs_r125_equal,\n'
     '        "new_legs_r126_set_equal": new_legs_r126_equal,\n', 1)
# (the parent carries the newline-prefixed form uniquely — probed)

# ==== 9. the HEADLINE tokenhead summary: add the r126 entry ====
crep('                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"],\n'
     '                                 "set_equal_vs_r125":\n'
     '                                     v["set_equal_vs_r125"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"],\n'
     '                                 "set_equal_vs_r125":\n'
     '                                     v["set_equal_vs_r125"],\n'
     '                                 "set_equal_vs_r126":\n'
     '                                     v["set_equal_vs_r126"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ==== 10. comments/labels: EIGHTEENTH->NINETEENTH, SEVENTEEN->EIGHTEEN,
# sweep-29->30, r126->r127 leg label ==== 
crep('the sweep-29 fire (the EIGHTEENTH chain',
     'the sweep-30 fire (the NINETEENTH chain', 1)
crep('    # (h) SWEEP-29 CERTIFICATE captures (the EIGHTEENTH reading: '
     'set-equal\n',
     '    # (h) SWEEP-30 CERTIFICATE captures (the NINETEENTH reading: '
     'set-equal\n', 1)
crep('L4 search-route (sweep-29 certificate leg)',
     'L4 search-route (sweep-30 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the EIGHTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 SEVENTEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the NINETEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 EIGHTEEN-chain\n'
     '    # certificate)\n', 1)
crep('print("SWEEP-29 CRAWL COMPLETE', 'print("SWEEP-30 CRAWL COMPLETE', 1)

# ==== 11. the out-form MAINTENANCE block (whole 4-line literal, probed
# bytes) + body prose ====
crep('"MAINTENANCE form (the EIGHTEENTH reading vs the "\n'
     '                    "seventeen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the NINETEENTH reading vs the "\n'
     '                    "eighteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124+r125+r126 "\n'
     '                    "certificate) "\n', 1)
crep('the r126 registered sweep-29 form',
     'the r127 registered sweep-30 form', 1)
crep("the D74 rule's THIRTEENTH ORDINARY exercise ",
     "the D74 rule's FOURTEENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTY-SECOND reading)',
     '+ the 2_epoch chain (TWENTY-THIRD reading)', 1)

# ==== 12. the hole rider: NINETEENTH -> TWENTIETH (em-dash sites
# re-emitted byte-exactly, the census leg's standing rule) ====
crep('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the NINETEENTH '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER ' + EMD + ' the TWENTIETH '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 ' + EMD + ' the NINETEENTH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 ' + EMD + ' the TWENTIETH "\n'
     '                 "independent derivation)"', 1)
crep('"NINETEENTH derivation) + the naming-era leg at BOTH "',
     '"TWENTIETH derivation) + the naming-era leg at BOTH "', 1)

# ==== 13. the docstring: re-authored wholesale (the r115 rev-2 lesson;
# RUN register = the D83 instrument register (record run 127)) ====
parent_doc_em = doc.count(EMD)
new_doc = (
    '"""watch-sweep30-r127.py ' + EMD + ' RUN 127: the cross-scale falsifier watch\'s\n'
    'SWEEP 30 (the TWENTY-FOURTH maintenance read; $0) ' + EMD + ' the r127 registered\n'
    'form, cloned from watch-sweep29-r126.py by the D68 registered clone rule\n'
    '(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;\n'
    'the disclosed diffs: sweep_n 30, maintenance_read_n 24, result files\n'
    'r127-*, the tokenhead triple at the NINETEENTH reading, the 2_epoch chain\n'
    'TWENTY-THIRD reading, the hole rider\'s TWENTIETH derivation, the naming-era\n'
    'leg at BOTH faces, the certificate chains\' EIGHTEEN-chain form ' + EMD + ' the r126\n'
    'capture rides the prior-reading side) AND the D75 counted-replace\n'
    'discipline (every transform asserted at its expected count).\n'
    '\n'
    'D74 ORDINARY EXERCISE (fourteenth): this run OWNS this module\'s name (written\n'
    'by the owning lane BEFORE any execution; the run-100 pre-registration\n'
    'rule applies at INTENT time ' + EMD + ' this file\'s own docstring is the\n'
    'registration; the fire below is the ONLY execution of THIS name this run).\n'
    '\n'
    'THE EM-DASH DISCIPLINE (the r120 subfamily\'s registered form): every\n'
    'counted replace re-emits U+2014 where the parent carried U+2014; the\n'
    'prefire gate\'s leg-11 census compares totals, expected delta 0.\n'
    '\n'
    'THE WHITESPACE RULE (the r121 registration) + D86 + D87: needles AND\n'
    'expectations re-derived from the parent\'s READ BYTES (probe-then-patch;\n'
    'probe-r128-needles.py pinned all 44 forms GREEN before authoring), never\n'
    're-typed from memory; post-state checks run on the WRITTEN child.\n'
    '\n'
    'CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination\n'
    'is the LINEAGE\'S OWN (watch-sweep29-r126.py <- watch-sweep28-r125.py <-\n'
    'watch-sweep27-r124.py <- watch-sweep26-r123.py <- watch-sweep25-r122.py <-\n'
    'watch-sweep24-r121.py <- watch-sweep23-r120.py <- watch-sweep22-r119.py <-\n'
    'the r110 Link-header form), copied byte-exactly ' + EMD + ' this clone does NOT use\n'
    '"&page=N" pagination; the r110 draft defect (its own first draft invented\n'
    'pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,\n'
    'and the rule for every future sweep = pagination byte-derived from the\n'
    'lineage module, never reinvented.\n'
    '\n'
    'THE TWENTY-FOURTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:\n'
    '  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).\n'
    '  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).\n'
    '  (iii) tokenhead NINETEENTH reading 1/1/1 set-equal vs the EIGHTEEN chains\n'
    '        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117\n'
    '        + r118 + r119 + r120 + r121 + r122 + r123 + r124 + r125 + r126).\n'
    '  (iv)  2_epoch TWENTY-THIRD reading chain-equal (EIGHTEEN chains).\n'
    '  (v)   naming-era leg BOTH faces.\n'
    '  (vi)  hole rider TWENTIETH derivation (30/9/21/0/0).\n'
    '  (vii) LIVE captures persisted FULL (the D39 rule).\n'
    '"""')
nd_em = new_doc.count(EMD)
assert nd_em == parent_doc_em, (
    f"docstring em-dash census mismatch: new {nd_em} != parent-doc "
    f"{parent_doc_em} (the r120 class; repair from the printed sites)")
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== 14. post-state needle verification (D75 half 2; WRITTEN child) ====
written = open(DST, encoding="utf-8").read()
checks = {
    # counters
    'token r127': ('"run": 127', 1),
    'run 126 GONE': ('"run": 126,', 0),
    'sweep_n 30': ('"sweep_n": 30', 1),
    'maint 24': ('"maintenance_read_n": 24', 1),
    # write targets: the ONLY with-open writes are r127-*
    'write-open r127 out': (
        'with open(os.path.join(RESULTS, "r127-watch-sweep30.json"), "w")', 1),
    'write-open r127 headline': (
        'with open(os.path.join(RESULTS, "r127-headline.json"), "w")', 1),
    'write-open r126 GONE': (
        'with open(os.path.join(RESULTS, "r126-watch-sweep29.json"), "w")', 0),
    # the chain reads: r125 read + the NEW r126 read
    'r126 chain load': ('r126_sw = json.load', 1),
    'r125 chain still present': ('r125_sw = json.load', 1),
    # epoch
    'epoch_r126': ('    epoch_r126 = r126_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r126': ('    epoch_set_equal_r126 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r126)', 1),
    'conjunct r125 open': ('                         and '
                           'epoch_set_equal_r125\n', 1),
    'conjunct r125 close GONE': ('                         and '
                                 'epoch_set_equal_r125)\n', 0),
    # tokenhead
    'thd_r126': ('    thd_r126 = r126_sw["tokenhead_direct"]', 1),
    'thd_r126_owners': ('    thd_r126_owners = 1  # r126 rides the same '
                        'record dict', 1),
    'set_eq_126 once': ('        set_eq_126 = (sorted(s_ids)', 1),
    'live-dict r126 once': ('                    "set_equal_vs_r126": '
                            'set_eq_126}', 1),
    'holds conjunct r126': ('        and thd[t]["set_equal_vs_r126"]', 1),
    'holds r125 still present': ('        and thd[t]["set_equal_vs_r125"]', 1),
    'summary r126': ('                                 '
                     '"set_equal_vs_r126":\n'
                     '                                     '
                     'v["set_equal_vs_r126"]}', 1),
    'new_legs_r126_equal': ('    new_legs_r126_equal = {', 1),
    'full-out r126 key': ('           "new_legs_r126_set_equal": '
                          'new_legs_r126_equal,', 1),
    'headline r126 key': ('\n        "new_legs_r126_set_equal": '
                          'new_legs_r126_equal,', 1),
    # comments/labels
    'comment (a) NINETEENTH': ('the sweep-30 fire (the NINETEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-30 CERTIFICATE captures (the NINETEENTH '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-30 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124'
                    '+r125+r126 EIGHTEEN-chain', 1),
    'print SWEEP-30': ('print("SWEEP-30 CRAWL COMPLETE', 1),
    'print SWEEP-29 GONE': ('SWEEP-29 CRAWL', 0),
    'MAINTENANCE NINETEENTH': ('"MAINTENANCE form (the NINETEENTH reading vs '
                               'the "', 1),
    'eighteen-chain cert': ('"eighteen-chain r106+r107+r109+r110+r112+r113"',
                            1),
    'seventeen-cert GONE': ('"seventeen-chain r106+r107+r109+r110+r112+r113"',
                            0),
    'cert chain r126 member': ('"+r115+r116+r117+r118+r119+r120+r122'
                               '+r123+r124+r125+r126 "', 0),
    'cert chain r126 member REAL': ('"+r115+r116+r117+r118+r119+r120+r121'
                                    '+r122+r123+r124+r125+r126 "', 1),
    'D74 FOURTEENTH out': ("the D74 rule's FOURTEENTH ORDINARY exercise", 1),
    'D74 THIRTEENTH GONE': ("the D74 rule's THIRTEENTH ORDINARY exercise", 0),
    'docstring r127 wrapped': ('SWEEP 30 (the TWENTY-FOURTH maintenance read; '
                               '$0) ' + EMD + ' the r127 registered', 1),
    'docstring form-line wrap': ('the r127 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch TWENTY-THIRD out': ('+ the 2_epoch chain (TWENTY-THIRD reading)',
                                 1),
    'TWENTIETH out': ('"TWENTIETH derivation) + the naming-era leg at '
                      'BOTH "', 1),
    'NINETEENTH-derivation GONE': ('"NINETEENTH derivation) + the naming-era '
                                   'leg at BOTH "', 0),
    'hole comment TWENTIETH': ('    # (i) THE HOLE-CONSENSUS RIDER ' + EMD +
                               ' the TWENTIETH independent derivation', 1),
    'hole layer TWENTIETH': ("\"re-derived on THIS run's live L1 " + EMD +
                             ' the TWENTIETH "', 1),
    'docstring TWENTY-FOURTH': ('SWEEP 30 (the TWENTY-FOURTH maintenance '
                                'read; $0)', 1),
    'docstring tokenhead NINETEENTH': ('tokenhead NINETEENTH reading 1/1/1 '
                                       'set-equal vs the EIGHTEEN chains', 1),
    'docstring epoch TWENTY-THIRD': ('2_epoch TWENTY-THIRD reading '
                                     'chain-equal (EIGHTEEN chains)', 1),
    'docstring hole TWENTIETH': ('hole rider TWENTIETH derivation '
                                 '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (fourteenth)', 1),
    # invariants that must NOT move
    'docstring clone-source': ('watch-sweep29-r126.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': (EMD, 11),
    'name GONE': ('the r126 registered sweep-29 form', 0),
    # the r126 name rides EXACTLY once as the CHAIN READ (the parent's
    # own form: probe pinned 'r125-watch-sweep28.json' at count 1 —
    # the write leaves are r127-*; a SECOND r126 occurrence would be a
    # botched rename)
    'r126 watch leaf as chain-read': ('"r126-watch-sweep29.json"', 1),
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
print("PY_COMPILE OK -> watch-sweep30-r127.py")