"""clone-sweep24-r121.py — RUN 122: authors watch-sweep24-r121.py by name,
cloned from watch-sweep23-r120.py per the D68 registered clone rule (the
_crawl Link-header pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 EIGHTH ORDINARY EXERCISE (the r121 handoff's own instruction): the
module is named for its AUTHORING run; sweep-24 is authored r122, so that
sweep-24 fires on RUN 123 - the handoff's "-r121" suffix is the
registration.

THE WHITESPACE RULE (the r121 registration, applied at every transform):
needles re-derived from the parent's READ BYTES (probe-then-patch - the
r122 probe census on the parent's committed bytes; never re-typed from
memory); post-state checks run on the WRITTEN child.

Clone transforms (each disclosed, each counted):
  - sweep_n 23 -> 24; maintenance_read_n 17 -> 18; run 120 -> 121
    (the module's OWN record's "run" field reads the AUTHORING run: the
    r121 clone wrote run 120 per the r120 clone's identical form)
  - result files r120-* -> r121-*
  - the tokenhead triple at the THIRTEENTH reading, set-equal vs TWELVE
    chains (r106+r107+r109+r110+r112+r113+r115+r116+r117+r118+r119+r120)
  - the 2_epoch chain SEVENTEENTH reading (TWELVE chains)
  - the new-legs set-equal legs gain the TWELFTH member (r120)
  - the hole rider's FOURTEENTH derivation
  - D74 ORDINARY EXERCISE (seventh -> eighth) - docstring + out-form both
  - the naming-era/other registered comments carried forward
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep23-r120.py")
DST = os.path.join(HERE, "watch-sweep24-r121.py")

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

# ---- 1. result-file renames FIRST ----
crep('r120-watch-sweep23.json', 'r121-watch-sweep24.json', 2)
crep('"r120-headline.json"', '"r121-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 23,', '"sweep_n": 24,', 1)
crep('"maintenance_read_n": 17,', '"maintenance_read_n": 18,', 1)
crep('"run": 120,', '"run": 121,', 1)

# ---- 3. r120 chain load (the TWELFTH member) ----
r119_load = ('    r119_sw = json.load(open(os.path.join(RESULTS,\n'
             '                                          "r119-watch-sweep22.json")))\n')
assert src.count(r119_load) == 1, "r119 load anchor missing"
src = src.replace(r119_load, r119_load +
    '    r120_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          "r120-watch-sweep23.json")))\n')

# ---- 4. epoch chain: r120 assignments + set-equal + conjunct ----
# (the parent's actual order verified from read bytes: assignments FIRST,
# then the set-equal block, then the conjunct - the r121 lesson applied)
crep('    epoch_r119 = r119_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r119 = r119_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r120 = r120_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r119 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r119)\n',
     '    epoch_set_equal_r119 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r119)\n'
     '    epoch_set_equal_r120 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r120)\n', 1)
crep('                         and epoch_set_equal_r119)\n',
     '                         and epoch_set_equal_r119\n'
     '                         and epoch_set_equal_r120)\n', 1)

# ---- 5. tokenhead: r120 chain member ----
crep('        and thd[t]["set_equal_vs_r119"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r119"]\n'
     '        and thd[t]["set_equal_vs_r120"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r117 = r117_sw["tokenhead_direct"]\n',
     '    thd_r117 = r117_sw["tokenhead_direct"]\n'
     '    thd_r120 = r120_sw["tokenhead_direct"]\n', 1)
crep('    thd_r118 = r118_sw["tokenhead_direct"]\n',
     '    thd_r118 = r118_sw["tokenhead_direct"]\n'
     '    thd_r120_owners = 1  # r120 rides the same record dict\n', 1)
crep('        set_eq_118 = (sorted(s_ids)\n'
     '                      == thd_r118[tok]["captured_ids_full"])\n',
     '        set_eq_118 = (sorted(s_ids)\n'
     '                      == thd_r118[tok]["captured_ids_full"])\n'
     '        set_eq_120 = (sorted(s_ids)\n'
     '                      == thd_r120[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r119": set_eq_119}\n',
     '                    "set_equal_vs_r119": set_eq_119,\n'
     '                    "set_equal_vs_r120": set_eq_120}\n', 1)

# ---- 6. new_legs_r120_equal dict (after the r119 dict block) ----
nl119 = ('    new_legs_r119_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r119_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl119) == 1, "new_legs r119 block anchor missing"
src = src.replace(nl119, nl119 +
    '    new_legs_r120_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r120_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')

# ---- 7. the full-OUT new-legs block: add the r120 key ----
crep('           "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '           "new_legs_r119_set_equal": new_legs_r119_equal,\n',
     '           "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '           "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '           "new_legs_r120_set_equal": new_legs_r120_equal,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r120 key ----
crep('        "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '        "new_legs_r119_set_equal": new_legs_r119_equal,\n',
     '        "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '        "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '        "new_legs_r120_set_equal": new_legs_r120_equal,\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r120 entry ----
# (the D75 live catch: the headline summary's chain now TERMINATES at r119
# in the parent's bytes - the needle was re-derived from the probe census)
crep('                                 "set_equal_vs_r118":\n'
     '                                     v["set_equal_vs_r118"],\n'
     '                                 "set_equal_vs_r119":\n'
     '                                     v["set_equal_vs_r119"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r118":\n'
     '                                     v["set_equal_vs_r118"],\n'
     '                                 "set_equal_vs_r119":\n'
     '                                     v["set_equal_vs_r119"],\n'
     '                                 "set_equal_vs_r120":\n'
     '                                     v["set_equal_vs_r120"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: ELEVENTH->TWELFTH->THIRTEENTH, sweep-23->24 ----
crep('the sweep-23 fire (the TWELFTH chain',
     'the sweep-24 fire (the THIRTEENTH chain', 1)
crep('    # (h) SWEEP-23 CERTIFICATE captures (the TWELFTH reading: set-equal\n'
     '    # vs all ELEVEN prior chains)\n',
     '    # (h) SWEEP-24 CERTIFICATE captures (the THIRTEENTH reading: set-equal\n'
     '    # vs all TWELVE prior chains)\n', 1)
crep('L4 search-route (sweep-23 certificate leg)',
     'L4 search-route (sweep-24 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWELFTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119 ELEVEN-chain certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the THIRTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120 TWELVE-chain certificate)\n', 1)
crep('print("SWEEP-23 CRAWL COMPLETE', 'print("SWEEP-24 CRAWL COMPLETE', 1)

# ---- 11. the out-form + body prose ----
crep('"MAINTENANCE form (the TWELFTH reading vs the "\n'
     '                    "eleven-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119 certificate) "\n',
     '"MAINTENANCE form (the THIRTEENTH reading vs the "\n'
     '                    "twelve-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120 certificate) "\n', 1)
crep("the D74 rule's SEVENTH ORDINARY exercise ",
     "the D74 rule's EIGHTH ORDINARY exercise ", 1)
crep('the r120 registered sweep-23 form', 'the r121 registered sweep-24 form', 1)
crep('+ the 2_epoch chain (SIXTEENTH reading)',
     '+ the 2_epoch chain (SEVENTEENTH reading)', 1)
crep('"THIRTEENTH derivation) + the naming-era leg at BOTH "',
     '"FOURTEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 12. the hole rider: THIRTEENTH -> FOURTEENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the THIRTEENTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FOURTEENTH independent derivation',
     1)
crep("re-derived on THIS run's live L1 \u2014 the THIRTEENTH \"\n"
     "                 \"independent derivation)",
     "re-derived on THIS run's live L1 \u2014 the FOURTEENTH \"\n"
     "                 \"independent derivation)", 1)

# ---- 13. the OUT-dict form string's run-reference ----
n_form = src.count('the r121 registered sweep-24 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep24-r121.py \u2014 RUN 121: the cross-scale falsifier watch's
SWEEP 24 (the EIGHTEENTH maintenance read; $0) \u2014 the r121 registered
form, cloned from watch-sweep23-r120.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 24, maintenance_read_n 18, result files
r121-*, the tokenhead triple at the THIRTEENTH reading, the 2_epoch chain
SEVENTEENTH reading, the hole rider's FOURTEENTH derivation, the naming-era
leg at BOTH faces, the certificate chains' TWELVE-chain form \u2014 the r120
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (eighth): this run OWNS this module's name (written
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
is the LINEAGE'S OWN (watch-sweep23-r120.py <- watch-sweep22-r119.py <-
watch-sweep21-r118.py <- watch-sweep20-r117.py <- watch-sweep19-r116.py <-
watch-sweep18-r115.py <- the r110 Link-header form), copied byte-exactly —
this clone does NOT use "&page=N" pagination; the r110 draft defect (its
own first draft invented pagination and read L1 1,000 vs the 5,136
certificate) is registered D68, and the rule for every future sweep =
pagination byte-derived from the lineage module, never reinvented.

THE EIGHTEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead THIRTEENTH reading 1/1/1 set-equal vs the TWELVE chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119 + r120).
  (iv)  2_epoch SEVENTEENTH reading chain-equal (TWELVE chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider FOURTEENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2) ====
checks = {
    'token r121': ('"run": 121', 1),
    'sweep_n 24': ('"sweep_n": 24', 1),
    'maint 18': ('"maintenance_read_n": 18', 1),
    'r120 chain load': ('r120_sw = json.load', 1),
    'r120 watch file': ('r120-watch-sweep23.json', 1),
    'epoch_r120': ('    epoch_r120 = r120_sw["sweep15_certificate_legs"]["2_epoch"][', 1),
    'epoch seteq r120': ('    epoch_set_equal_r120 = (disc["2_epoch"]["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and epoch_set_equal_r120)', 1),
    'thd_r120': ('    thd_r120 = r120_sw["tokenhead_direct"]', 1),
    'set_eq_120 once': ('        set_eq_120 = (sorted(s_ids)', 1),
    'live-dict r120 once': ('                    "set_equal_vs_r120": set_eq_120}', 1),
    'holds conjunct r120': ('        and thd[t]["set_equal_vs_r120"]', 1),
    'summary r120': ('                                 "set_equal_vs_r120":\n                                     v["set_equal_vs_r120"]}', 1),
    'new_legs_r120_equal': ('    new_legs_r120_equal = {', 1),
    'full-out r120 key': ('           "new_legs_r120_set_equal": new_legs_r120_equal,', 1),
    'headline r120 key': ('\n        "new_legs_r120_set_equal": new_legs_r120_equal,', 1),
    'comment (a) THIRTEENTH': ('the sweep-24 fire (the THIRTEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-24 CERTIFICATE captures (the THIRTEENTH reading: set-equal', 1),
    'disc layer label': ('(sweep-24 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120 TWELVE-chain certificate)', 1),
    'print SWEEP-24': ('print("SWEEP-24 CRAWL COMPLETE', 1),
    'print SWEEP-23 GONE': ('SWEEP-23 CRAWL', 0),
    'out-form THIRTEENTH': ('(the THIRTEENTH reading vs the "', 1),
    'twelve-chain cert': ('"twelve-chain r106+r107+r109+r110+r112+r113"', 1),
    'D74 EIGHTH out': ("the D74 rule's EIGHTH ORDINARY exercise", 1),
    'D74 SEVENTH GONE': ("the D74 rule's SEVENTH ORDINARY exercise", 0),
    'form r121 wrapped': ('the r121 registered\nform,', 1),
    'form r121 inline x1': ('           "form": ("the r121 registered sweep-24 form: the maintenance "', 1),
    'docstring r121 wrapped': ('SWEEP 24 (the EIGHTEENTH maintenance read; $0) \u2014 the r121 registered', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch SEVENTEENTH out': ('+ the 2_epoch chain (SEVENTEENTH reading)', 1),
    'FOURTEENTH out': ('"FOURTEENTH derivation) + the naming-era leg at BOTH "', 1),
    'hole comment FOURTEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FOURTEENTH independent derivation', 1),
    'hole layer FOURTEENTH': ("re-derived on THIS run's live L1 \u2014 the FOURTEENTH \"", 1),
    'docstring EIGHTEENTH': ('SWEEP 24 (the EIGHTEENTH maintenance read; $0)', 1),
    'docstring THIRTEENTH chains': ('tokenhead THIRTEENTH reading 1/1/1 set-equal vs the TWELVE chains', 1),
    'docstring SEVENTEENTH': ('2_epoch SEVENTEENTH reading chain-equal (TWELVE chains)', 1),
    'docstring FOURTEENTH': ('hole rider FOURTEENTH derivation (30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (eighth)', 1),
    'docstring clone-source x2': ('watch-sweep23-r120.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'no r120 headline': ('"r120-headline.json"', 0),
    'no r119 chain key GONE': ('new_legs_r119_set_equal": new_legs_r119_equal,', 2),
    'r121 headline name': ('"r121-headline.json"', 1),
    'emdash count 11': ('\u2014', 11),
}
missing = []
for k, (needle, exp) in checks.items():
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

for nm in ('r121-watch-sweep24.json', 'r121-headline.json'):
    n = src.count(nm)
    print(f"{'OK ' if n >= 1 else 'BAD'} out-name {nm}: {n}")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep24-r121.py")