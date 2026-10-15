"""clone-sweep26-r123.py — RUN 124: authors watch-sweep26-r123.py by name,
cloned from watch-sweep25-r122.py per the D68 registered clone rule (the
_link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 TENTH ORDINARY EXERCISE (the r123 handoff's own instruction): the
module is named for its AUTHORING run in the D83 instrument register
(record run 123 = invocation 124 - 1); rows/entries count INVOCATIONS.

THE WHITESPACE RULE (the r121 registration, applied at every transform):
needles re-derived from the parent's READ BYTES (probe-then-patch —
probe-r124-needles.py pinned every needle at its expected count BEFORE
authoring; draft v1's stale needles caught at review, never executed:
the live-dict + summary tails anchored on r120-brace where the parent
sits at r121, the headline junction anchored r119/r120 where the parent
sits at r121, the k-comment assumed the pre-r123 THIRTEENTH form, the
MAINTENANCE out-form block missing entirely, the D80-retired if-False
form briefly in draft v1 — removed pre-write; post-state checks run on
the WRITTEN child).

Clone transforms (each disclosed, each counted):
  - sweep_n 25 -> 26; maintenance_read_n 19 -> 20; run 122 -> 123
    (the module's OWN record's "run" field reads the AUTHORING-1
    instrument register per D83: authored r124, record run 123, row r124)
  - result files r122-* -> r123-*
  - the tokenhead triple at the FIFTEENTH reading, set-equal vs FOURTEEN
    chains (r106..r121 + r122)
  - the 2_epoch chain NINETEENTH reading (FOURTEEN chains)
  - the new-legs set-equal legs gain the FOURTEENTH member (r122)
  - the hole rider's SIXTEENTH derivation
  - D74 ORDINARY EXERCISE (ninth -> tenth) - docstring + out-form both
  - the naming-era/other registered comments carried forward
  - the r122 chain member reads sweep15_certificate_legs (the r115+ form)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep25-r122.py")
DST = os.path.join(HERE, "watch-sweep26-r123.py")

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
# needle re-inserted in section 3 re-introduces the r122-* read form) ----
crep('r122-watch-sweep25.json', 'r123-watch-sweep26.json', 2)
crep('"r122-headline.json"', '"r123-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 25,', '"sweep_n": 26,', 1)
crep('"maintenance_read_n": 19,', '"maintenance_read_n": 20,', 1)
crep('"run": 122,', '"run": 123,', 1)

# ---- 3. r122 chain load (the FOURTEENTH member; needle from the READ
# BYTES — the r121_sw load block, probed byte-exact incl. indent) ----
r121_block = ('    r121_sw = json.load(open(os.path.join(RESULTS,\n'
              '                                          '
              '"r121-watch-sweep24.json")))\n')
assert src.count(r121_block) == 1, "r121 load block anchor missing"
src = src.replace(r121_block, r121_block +
    '    r122_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          '
    '"r122-watch-sweep25.json")))\n')
n_repl += 1

# ---- 4. epoch chain: r122 assignments + set-equal + conjunct ----
crep('    epoch_r121 = r121_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r121 = r121_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r122 = r122_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r121 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r121)\n',
     '    epoch_set_equal_r121 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r121)\n'
     '    epoch_set_equal_r122 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r122)\n', 1)
crep('                         and epoch_set_equal_r121)\n',
     '                         and epoch_set_equal_r121\n'
     '                         and epoch_set_equal_r122)\n', 1)

# ---- 5. tokenhead: r122 chain member ----
crep('        and thd[t]["set_equal_vs_r121"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r121"]\n'
     '        and thd[t]["set_equal_vs_r122"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r117 = r117_sw["tokenhead_direct"]\n',
     '    thd_r117 = r117_sw["tokenhead_direct"]\n'
     '    thd_r122 = r122_sw["tokenhead_direct"]\n', 1)
crep('    thd_r118 = r118_sw["tokenhead_direct"]\n',
     '    thd_r118 = r118_sw["tokenhead_direct"]\n'
     '    thd_r122_owners = 1  # r122 rides the same record dict\n', 1)
crep('        set_eq_121 = (sorted(s_ids)\n'
     '                      == thd_r121[tok]["captured_ids_full"])\n',
     '        set_eq_121 = (sorted(s_ids)\n'
     '                      == thd_r121[tok]["captured_ids_full"])\n'
     '        set_eq_122 = (sorted(s_ids)\n'
     '                      == thd_r122[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r121": set_eq_121}\n',
     '                    "set_equal_vs_r121": set_eq_121,\n'
     '                    "set_equal_vs_r122": set_eq_122}\n', 1)

# ---- 6. new_legs_r122_equal dict (after the r121 dict block) ----
nl121 = ('    new_legs_r121_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r121_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl121) == 1, "new_legs r121 block anchor missing"
src = src.replace(nl121, nl121 +
    '    new_legs_r122_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r122_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')
n_repl += 1

# ---- 7. the full-OUT new-legs block: add the r122 key ----
crep('           "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '           "new_legs_r122_set_equal": new_legs_r122_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r122 key ----
# (the parent sits r120/r121-adjacent to tokenhead_direct — probed bytes)
crep('        "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '        "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n',
     '        "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '        "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '        "new_legs_r122_set_equal": new_legs_r122_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r122 entry ----
# (the parent's LAST pair is r120-comma/r121-brace — probed bytes)
crep('                                 "set_equal_vs_r121":\n'
     '                                     v["set_equal_vs_r121"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r121":\n'
     '                                     v["set_equal_vs_r121"],\n'
     '                                 "set_equal_vs_r122":\n'
     '                                     v["set_equal_vs_r122"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: FOURTEEN->FIFTEENTH->SIXTEENTH, sweep-25->26 ----
crep('the sweep-25 fire (the FOURTEENTH chain',
     'the sweep-26 fire (the FIFTEENTH chain', 1)
crep('    # (h) SWEEP-25 CERTIFICATE captures (the FOURTEENTH reading: '
     'set-equal\n'
     '    # vs all THIRTEEN prior chains)\n',
     '    # (h) SWEEP-26 CERTIFICATE captures (the FIFTEENTH reading: '
     'set-equal\n'
     '    # vs all FOURTEEN prior chains)\n', 1)
crep('L4 search-route (sweep-25 certificate leg)',
     'L4 search-route (sweep-26 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the FOURTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121 THIRTEEN-chain\n'
     '    # certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the FIFTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121+r122 FOURTEEN-chain\n'
     '    # certificate)\n', 1)
crep('print("SWEEP-25 CRAWL COMPLETE', 'print("SWEEP-26 CRAWL COMPLETE', 1)

# ---- 11. the out-form MAINTENANCE block (whole 4-line literal; probed
# bytes) + body prose ----
crep('"MAINTENANCE form (the FOURTEENTH reading vs the "\n'
     '                    "thirteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the FIFTEENTH reading vs the "\n'
     '                    "fourteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121+r122 "\n'
     '                    "certificate) "\n', 1)
crep('the r122 registered sweep-25 form', 'the r123 registered sweep-26 form', 1)
crep("the D74 rule's NINTH ORDINARY exercise ",
     "the D74 rule's TENTH ORDINARY exercise ", 1)
crep('+ the 2_epoch chain (EIGHTEENTH reading)',
     '+ the 2_epoch chain (NINETEENTH reading)', 1)

# ---- 12. the hole rider: FIFTEENTH -> SIXTEENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FIFTEENTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER \u2014 the SIXTEENTH independent derivation',
     1)
crep('"re-derived on THIS run\'s live L1 \u2014 the FIFTEENTH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 \u2014 the SIXTEENTH "\n'
     '                 "independent derivation)"', 1)
crep('"FIFTEENTH derivation) + the naming-era leg at BOTH "',
     '"SIXTEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 13. the OUT-dict form string's run-reference (unique check) ----
n_form = src.count('the r123 registered sweep-26 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson);
# RUN register = the D83 instrument register (record run 123) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep26-r123.py \u2014 RUN 123: the cross-scale falsifier watch's
SWEEP 26 (the TWENTIETH maintenance read; $0) \u2014 the r123 registered
form, cloned from watch-sweep25-r122.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 26, maintenance_read_n 20, result files
r123-*, the tokenhead triple at the FIFTEENTH reading, the 2_epoch chain
NINETEENTH reading, the hole rider's SIXTEENTH derivation, the naming-era
leg at BOTH faces, the certificate chains' FOURTEEN-chain form \u2014 the r122
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (tenth): this run OWNS this module's name (written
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
is the LINEAGE'S OWN (watch-sweep25-r122.py <- watch-sweep24-r121.py <-
watch-sweep23-r120.py <- watch-sweep22-r119.py <- watch-sweep21-r118.py <-
watch-sweep20-r117.py <- watch-sweep19-r116.py <- the r110 Link-header
form), copied byte-exactly \u2014 this clone does NOT use "&page=N"
pagination; the r110 draft defect (its own first draft invented pagination
and read L1 1,000 vs the 5,136 certificate) is registered D68, and the
rule for every future sweep = pagination byte-derived from the lineage
module, never reinvented.

THE TWENTIETH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead FIFTEENTH reading 1/1/1 set-equal vs the FOURTEEN chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119 + r120 + r121 + r122).
  (iv)  2_epoch NINETEENTH reading chain-equal (FOURTEEN chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider SIXTEENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2; on the WRITTEN child) ====
written = open(DST, encoding="utf-8").read()
checks = {
    'token r123': ('"run": 123', 1),
    'sweep_n 26': ('"sweep_n": 26', 1),
    'maint 20': ('"maintenance_read_n": 20', 1),
    'r122 chain load': ('r122_sw = json.load', 1),
    'r122 watch file (chain read)': ('"r122-watch-sweep25.json"', 1),
    'r123 out json (writes)': ('r123-watch-sweep26.json', 2),
    'r123 headline json': ('"r123-headline.json"', 1),
    'no old headline name': ('"r122-headline.json"', 0),
    'epoch_r122': ('    epoch_r122 = r122_sw["sweep15_certificate_legs"]'
                   '["2_epoch"][', 1),
    'epoch seteq r122': ('    epoch_set_equal_r122 = (disc["2_epoch"]'
                         '["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and '
                             'epoch_set_equal_r122)', 1),
    'thd_r122': ('    thd_r122 = r122_sw["tokenhead_direct"]', 1),
    'set_eq_122 once': ('        set_eq_122 = (sorted(s_ids)', 1),
    'live-dict r122 once': ('                    "set_equal_vs_r122": '
                            'set_eq_122}', 1),
    'holds conjunct r122': ('        and thd[t]["set_equal_vs_r122"]', 1),
    'summary r122': ('                                 '
                     '"set_equal_vs_r122":\n'
                     '                                     '
                     'v["set_equal_vs_r122"]}', 1),
    'new_legs_r122_equal': ('    new_legs_r122_equal = {', 1),
    'full-out r122 key': ('           "new_legs_r122_set_equal": '
                          'new_legs_r122_equal,', 1),
    'headline r122 key': ('\n        "new_legs_r122_set_equal": '
                          'new_legs_r122_equal,', 1),
    'comment (a) FIFTEENTH': ('the sweep-26 fire (the FIFTEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-26 CERTIFICATE captures (the FIFTEENTH '
                    'reading: set-equal', 1),
    'disc layer label': ('(sweep-26 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121+r122 '
                    'FOURTEEN-chain', 1),
    'print SWEEP-26': ('print("SWEEP-26 CRAWL COMPLETE', 1),
    'print SWEEP-25 GONE': ('SWEEP-25 CRAWL', 0),
    'MAINTENANCE FIFTEENTH': ('"MAINTENANCE form (the FIFTEENTH reading vs '
                              'the "', 1),
    'fourteen-chain cert': ('"fourteen-chain r106+r107+r109+r110+r112+r113"',
                            1),
    'thirteen-cert GONE': ('"thirteen-chain r106+r107+r109+r110+r112+r113"',
                           0),
    'cert chain r122 member': ('"+r115+r116+r117+r118+r119+r120+r121+r122 "',
                               1),
    'D74 TENTH out': ("the D74 rule's TENTH ORDINARY exercise", 1),
    'D74 NINTH GONE': ("the D74 rule's NINTH ORDINARY exercise", 0),
    'docstring r123 wrapped': ('SWEEP 26 (the TWENTIETH maintenance read; '
                               '$0) \u2014 the r123 registered', 1),
    'docstring form-line wrap': ('the r123 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch NINETEENTH out': ('+ the 2_epoch chain (NINETEENTH reading)', 1),
    'SIXTEENTH out': ('"SIXTEENTH derivation) + the naming-era leg at BOTH "',
                      1),
    'FIFTEENTH-derivation GONE': ('"FIFTEENTH derivation) + the naming-era '
                                  'leg at BOTH "', 0),
    'hole comment SIXTEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the '
                               'SIXTEENTH independent derivation', 1),
    'hole layer SIXTEENTH': ("\"re-derived on THIS run's live L1 \u2014 the "
                             'SIXTEENTH "', 1),
    'docstring TWENTIETH': ('SWEEP 26 (the TWENTIETH maintenance read; $0)',
                            1),
    'docstring tokenhead FIFTEENTH': ('tokenhead FIFTEENTH reading 1/1/1 '
                                      'set-equal vs the FOURTEEN chains', 1),
    'docstring epoch NINETEENTH': ('2_epoch NINETEENTH reading chain-equal '
                                   '(FOURTEEN chains)', 1),
    'docstring hole SIXTEENTH': ('hole rider SIXTEENTH derivation '
                                 '(30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (tenth)', 1),
    'docstring clone-source x2': ('watch-sweep25-r122.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'emdash count 11': ('\u2014', 11),
    'no parent form string': ('the r122 registered sweep-25 form', 0),
    'r121 chain still present': ('r121_sw = json.load', 1),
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
print("PY_COMPILE OK -> watch-sweep26-r123.py")