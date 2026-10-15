"""clone-sweep28-r125.py — RUN 126: authors watch-sweep28-r125.py by name,
cloned from watch-sweep27-r124.py per the D68 registered clone rule (the
Link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 TWELFTH ORDINARY EXERCISE (the r125 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 125 = invocation 126 - 1); rows/entries count INVOCATIONS.

THE WHITESPACE RULE (the r121 registration, applied at every transform):
needles re-derived from the parent's READ BYTES (probe-then-patch —
probe-r126-needles.py pinned every needle at its expected count BEFORE
authoring; 34 needles all OK at review after ONE disclosed expectation
error: the section-3 r124_sw needle was probed at the CHILD's to-be state
instead of the parent's live state — the probe caught its own register
error at count 0, zero wrong bytes landed, the to-be-state probe class
[mine] joins the register), post-state checks run on the WRITTEN child.

Clone transforms (each disclosed, each counted):
  - sweep_n 27 -> 28; maintenance_read_n 21 -> 22; run 124 -> 125
    (the module's OWN record's "run" field reads the AUTHORING-1
    instrument register per D83: authored r126, record run 125, row r126)
  - result files r124-* -> r125-*
  - the tokenhead triple at the SEVENTEENTH reading, set-equal vs SIXTEEN
    chains (r106..r123 + r124)
  - the 2_epoch chain TWENTY-FIRST reading (SIXTEEN chains)
  - the new-legs set-equal legs gain the SIXTEENTH member (r124)
  - the hole rider's EIGHTEENTH derivation
  - D74 ORDINARY EXERCISE (eleventh -> twelfth) - docstring + out-form both
  - the naming-era/other registered comments carried forward
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep27-r124.py")
DST = os.path.join(HERE, "watch-sweep28-r125.py")

with open(SRC, encoding="utf-8") as f:
    src = f.read()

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
# needle re-inserted in section 3 re-introduces the r124-* read form) ----
crep('r124-watch-sweep27.json', 'r125-watch-sweep28.json', 2)
crep('"r124-headline.json"', '"r125-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 27,', '"sweep_n": 28,', 1)
crep('"maintenance_read_n": 21,', '"maintenance_read_n": 22,', 1)
crep('"run": 124,', '"run": 125,', 1)

# ---- 3. r124 chain load (the SIXTEENTH member; needle from the READ
# BYTES — the r123_sw load block, probed byte-exact incl. indent) ----
r123_block = ('    r123_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r123-watch-sweep26.json")))\n')
assert src.count(r123_block) == 1, "r123 load block anchor missing"
src = src.replace(r123_block, r123_block +
    '    r124_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r124-watch-sweep27.json")))\n')
n_repl += 1

# ---- 4. epoch chain: r124 assignments + set-equal + conjunct ----
crep('    epoch_r123 = r123_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r123 = r123_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r124 = r124_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r123 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r123)\n',
     '    epoch_set_equal_r123 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r123)\n'
     '    epoch_set_equal_r124 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r124)\n', 1)
crep('                         and epoch_set_equal_r123)\n',
     '                         and epoch_set_equal_r123\n'
     '                         and epoch_set_equal_r124)\n', 1)

# ---- 5. tokenhead: r124 chain member ----
crep('        and thd[t]["set_equal_vs_r123"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r123"]\n'
     '        and thd[t]["set_equal_vs_r124"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r123 = r123_sw["tokenhead_direct"]\n',
     '    thd_r123 = r123_sw["tokenhead_direct"]\n'
     '    thd_r124 = r124_sw["tokenhead_direct"]\n', 1)
crep('    thd_r123_owners = 1  # r123 rides the same record dict\n',
     '    thd_r123_owners = 1  # r123 rides the same record dict\n'
     '    thd_r124_owners = 1  # r124 rides the same record dict\n', 1)
crep('        set_eq_123 = (sorted(s_ids)\n'
     '                      == thd_r123[tok]["captured_ids_full"])\n',
     '        set_eq_123 = (sorted(s_ids)\n'
     '                      == thd_r123[tok]["captured_ids_full"])\n'
     '        set_eq_124 = (sorted(s_ids)\n'
     '                      == thd_r124[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r123": set_eq_123}\n',
     '                    "set_equal_vs_r123": set_eq_123,\n'
     '                    "set_equal_vs_r124": set_eq_124}\n', 1)

# ---- 6. new_legs_r124_equal dict (after the r123 dict block) ----
nl123 = ('    new_legs_r123_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r123_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl123) == 1, "new_legs r123 block anchor missing"
src = src.replace(nl123, nl123 +
    '    new_legs_r124_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r124_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ---- 7. the full-OUT new-legs block: add the r124 key ----
crep('           "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '           "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r124 key ----
# (the parent sits r123/r124-adjacent to tokenhead_direct — probed bytes)
crep('        "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n',
     '        "new_legs_r123_set_equal": new_legs_r123_equal,\n'
     '        "new_legs_r124_set_equal": new_legs_r124_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r124 entry ----
# (the parent's LAST pair is r122-comma/r123-brace — probed bytes)
crep('                                 "set_equal_vs_r122":\n'
     '                                     v["set_equal_vs_r122"],\n'
     '                                 "set_equal_vs_r123":\n'
     '                                     v["set_equal_vs_r123"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r122":\n'
     '                                     v["set_equal_vs_r122"],\n'
     '                                 "set_equal_vs_r123":\n'
     '                                     v["set_equal_vs_r123"],\n'
     '                                 "set_equal_vs_r124":\n'
     '                                     v["set_equal_vs_r124"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: SIXTEENTH->SEVENTEENTH->EIGHTEENTH, sweep-27->28 ----
crep('the sweep-27 fire (the SIXTEENTH chain',
     'the sweep-28 fire (the SEVENTEENTH chain', 1)
crep('    # (h) SWEEP-27 CERTIFICATE captures (the SIXTEENTH reading: '
     'set-equal\n'
     '    # vs all FIFTEEN prior chains)\n',
     '    # (h) SWEEP-28 CERTIFICATE captures (the SEVENTEENTH reading: '
     'set-equal\n'
     '    # vs all SIXTEEN prior chains)\n', 1)
crep('L4 search-route (sweep-27 certificate leg)',
     'L4 search-route (sweep-28 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SIXTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123 FIFTEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SEVENTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 SIXTEEN-chain\n'
     '    # certificate)\n', 1)
crep('print("SWEEP-27 CRAWL COMPLETE', 'print("SWEEP-28 CRAWL COMPLETE', 1)

# ---- 11. the out-form MAINTENANCE block (whole 4-line literal; probed
# bytes) + body prose ----
crep('"MAINTENANCE form (the SIXTEENTH reading vs the "\n'
     '                    "fifteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the SEVENTEENTH reading vs the "\n'
     '                    "sixteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 "\n'
     '                    "certificate) "\n', 1)
crep('the r124 registered sweep-27 form', 'the r125 registered sweep-28 form', 1)
crep("the D74 rule's ELEVENTH ORDINARY exercise ",
     "the D74 rule's TWELFTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (TWENTIETH reading)',
     '+ the 2_epoch chain (TWENTY-FIRST reading)', 1)

# ---- 12. the hole rider: SEVENTEENTH -> EIGHTEENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the SEVENTEENTH '
     'independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER \u2014 the EIGHTEENTH '
     'independent derivation', 1)
crep('"re-derived on THIS run\'s live L1 \u2014 the SEVENTEENTH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 \u2014 the EIGHTEENTH "\n'
     '                 "independent derivation)"', 1)
crep('"SEVENTEENTH derivation) + the naming-era leg at BOTH "',
     '"EIGHTEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 13. the OUT-dict form string's run-reference (unique check) ----
n_form = src.count('the r125 registered sweep-28 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson);
# RUN register = the D83 instrument register (record run 125) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep28-r125.py \u2014 RUN 125: the cross-scale falsifier watch's
SWEEP 28 (the TWENTY-SECOND maintenance read; $0) \u2014 the r125 registered
form, cloned from watch-sweep27-r124.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 28, maintenance_read_n 22, result files
r125-*, the tokenhead triple at the SEVENTEENTH reading, the 2_epoch chain
TWENTY-FIRST reading, the hole rider's EIGHTEENTH derivation, the naming-era
leg at BOTH faces, the certificate chains' SIXTEEN-chain form \u2014 the r124
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (twelfth): this run OWNS this module's name (written
by the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time \u2014 this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this run).

THE EM-DASH DISCIPLINE (the r120 subfamily's registered form): every
counted replace re-emits U+2014 where the parent carried U+2014; the
prefire gate's leg-11 census compares totals, expected delta 0.

THE WHITESPACE RULE (the r121 registration): needles re-derived from the
parent's READ BYTES (probe-then-patch), never re-typed from memory;
post-state checks run on the WRITTEN child.

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination
is the LINEAGE'S OWN (watch-sweep27-r124.py <- watch-sweep26-r123.py <-
watch-sweep25-r122.py <- watch-sweep24-r121.py <- watch-sweep23-r120.py <-
watch-sweep22-r119.py <- watch-sweep21-r118.py <- watch-sweep20-r117.py <-
the r110 Link-header form), copied byte-exactly \u2014 this clone does NOT use
"&page=N" pagination; the r110 draft defect (its own first draft invented
pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,
and the rule for every future sweep = pagination byte-derived from the
lineage module, never reinvented.

THE TWENTY-SECOND MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead SEVENTEENTH reading 1/1/1 set-equal vs the SIXTEEN chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119 + r120 + r121 + r122 + r123 + r124).
  (iv)  2_epoch TWENTY-FIRST reading chain-equal (SIXTEEN chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider EIGHTEENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2; on the WRITTEN child) ====
written = open(DST, encoding="utf-8").read()
checks = {
    'token r125': ('"run": 125', 1),
    'sweep_n 28': ('"sweep_n": 28', 1),
    'maint 22': ('"maintenance_read_n": 22', 1),
    'r124 chain load': ('r124_sw = json.load', 1),
    'r124 watch file (chain read)': ('"r124-watch-sweep27.json"', 1),
    'r125 out json (writes)': ('r125-watch-sweep28.json', 2),
    'r125 headline json': ('"r125-headline.json"', 1),
    'no old headline name': ('"r124-headline.json"', 0),
    'epoch_r124': ('    epoch_r124 = r124_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r124': ('    epoch_set_equal_r124 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r124)', 1),
    'thd_r124': ('    thd_r124 = r124_sw["tokenhead_direct"]', 1),
    'set_eq_124 once': ('        set_eq_124 = (sorted(s_ids)', 1),
    'live-dict r124 once': ('                    "set_equal_vs_r124": '
                            'set_eq_124}', 1),
    'holds conjunct r124': ('        and thd[t]["set_equal_vs_r124"]', 1),
    'summary r124': ('                                 '
                     '"set_equal_vs_r124":\n'
                     '                                     '
                     'v["set_equal_vs_r124"]}', 1),
    'new_legs_r124_equal': ('    new_legs_r124_equal = {', 1),
    'full-out r124 key': ('           "new_legs_r124_set_equal": '
                          'new_legs_r124_equal,', 1),
    'headline r124 key': ('\n        "new_legs_r124_set_equal": '
                          'new_legs_r124_equal,', 1),
    'comment (a) SEVENTEENTH': ('the sweep-28 fire (the SEVENTEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-28 CERTIFICATE captures (the SEVENTEENTH '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-28 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122+r123+r124 '
                    'SIXTEEN-chain', 1),
    'print SWEEP-28': ('print("SWEEP-28 CRAWL COMPLETE', 1),
    'print SWEEP-27 GONE': ('SWEEP-27 CRAWL', 0),
    'MAINTENANCE SEVENTEENTH': ('"MAINTENANCE form (the SEVENTEENTH reading vs '
                                'the "', 1),
    'sixteen-chain cert': ('"sixteen-chain r106+r107+r109+r110+r112+r113"',
                           1),
    'fifteen-cert GONE': ('"fifteen-chain r106+r107+r109+r110+r112+r113"',
                          0),
    'cert chain r124 member': ('"+r115+r116+r117+r118+r119+r120+r121+r122'
                               '+r123+r124 "', 1),
    'D74 TWELFTH out': ("the D74 rule's TWELFTH ORDINARY exercise", 1),
    'D74 ELEVENTH GONE': ("the D74 rule's ELEVENTH ORDINARY exercise", 0),
    'docstring r125 wrapped': ('SWEEP 28 (the TWENTY-SECOND maintenance read; '
                               '$0) \u2014 the r125 registered', 1),
    'docstring form-line wrap': ('the r125 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch TWENTY-FIRST out': ('+ the 2_epoch chain (TWENTY-FIRST reading)',
                                 1),
    'EIGHTEENTH out': ('"EIGHTEENTH derivation) + the naming-era leg at '
                       'BOTH "', 1),
    'SEVENTEENTH-derivation GONE': ('"SEVENTEENTH derivation) + the naming-era '
                                    'leg at BOTH "', 0),
    'hole comment EIGHTEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the '
                                'EIGHTEENTH independent derivation', 1),
    'hole layer EIGHTEENTH': ("\"re-derived on THIS run's live L1 \u2014 the "
                              'EIGHTEENTH "', 1),
    'docstring TWENTY-SECOND': ('SWEEP 28 (the TWENTY-SECOND maintenance read; '
                                '$0)', 1),
    'docstring tokenhead SEVENTEENTH': ('tokenhead SEVENTEENTH reading 1/1/1 '
                                        'set-equal vs the SIXTEEN chains', 1),
    'docstring epoch TWENTY-FIRST': ('2_epoch TWENTY-FIRST reading chain-equal '
                                     '(SIXTEEN chains)', 1),
    'docstring hole EIGHTEENTH': ('hole rider EIGHTEENTH derivation '
                                  '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (twelfth)', 1),
    'docstring clone-source x2': ('watch-sweep27-r124.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': ('\u2014', 11),
    'no parent form string': ('the r124 registered sweep-27 form', 0),
    'r123 chain still present': ('r123_sw = json.load', 1),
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
print("PY_COMPILE OK -> watch-sweep28-r125.py")