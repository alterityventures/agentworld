"""clone-sweep25-r122.py — RUN 123: authors watch-sweep25-r122.py by name,
cloned from watch-sweep24-r121.py per the D68 registered clone rule (the
_link-header _crawl pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 NINTH ORDINARY EXERCISE (the r122 handoff's own instruction): the
module is named for its AUTHORING run; sweep-25 is authored r123, so that
sweep-25 fires on RUN 124 - the handoff's "-r122" suffix is the
registration.

THE WHITESPACE RULE (the r121 registration, applied at every transform):
needles re-derived from the parent's READ BYTES (probe-then-patch - the
r123 probe census pins every needle at its expected count BEFORE authoring;
never re-typed from memory); post-state checks run on the WRITTEN child.

Clone transforms (each disclosed, each counted):
  - sweep_n 24 -> 25; maintenance_read_n 18 -> 19; run 121 -> 122
    (the module's OWN record's "run" field reads the AUTHORING run)
  - result files r121-* -> r122-*
  - the tokenhead triple at the FOURTEENTH reading, set-equal vs THIRTEEN
    chains (r106..r120 + r121)
  - the 2_epoch chain EIGHTEENTH reading (THIRTEEN chains)
  - the new-legs set-equal legs gain the THIRTEENTH member (r121)
  - the hole rider's FIFTEENTH derivation
  - D74 ORDINARY EXERCISE (eighth -> ninth) - docstring + out-form both
  - the naming-era/other registered comments carried forward
  - the D82-era record form note: the r121 chain member reads
    sweep15_certificate_legs (the r121 record carries the r115+ form
    exactly; no epoch_set_equal_vs_* top-level keys in the r115+ form)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep24-r121.py")
DST = os.path.join(HERE, "watch-sweep25-r122.py")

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
crep('r121-watch-sweep24.json', 'r122-watch-sweep25.json', 2)
crep('"r121-headline.json"', '"r122-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 24,', '"sweep_n": 25,', 1)
crep('"maintenance_read_n": 18,', '"maintenance_read_n": 19,', 1)
crep('"run": 121,', '"run": 122,', 1)

# ---- 3. r121 chain load (the THIRTEENTH member) ----
r120_load = ('    r120_sw = json.load(open(os.path.join(RESULTS,\n'
             '                                          "r120-watch-sweep23.json")))\n')
assert src.count(r120_load) == 1, "r120 load anchor missing"
src = src.replace(r120_load, r120_load +
    '    r121_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          "r121-watch-sweep24.json")))\n')

# ---- 4. epoch chain: r121 assignments + set-equal + conjunct ----
# (the parent's actual order verified from read bytes: assignments FIRST,
# then the set-equal block, then the conjunct - the r121 lesson applied)
crep('    epoch_r120 = r120_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r120 = r120_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r121 = r121_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r120 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r120)\n',
     '    epoch_set_equal_r120 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r120)\n'
     '    epoch_set_equal_r121 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r121)\n', 1)
crep('                         and epoch_set_equal_r120)\n',
     '                         and epoch_set_equal_r120\n'
     '                         and epoch_set_equal_r121)\n', 1)

# ---- 5. tokenhead: r121 chain member ----
crep('        and thd[t]["set_equal_vs_r120"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r120"]\n'
     '        and thd[t]["set_equal_vs_r121"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r117 = r117_sw["tokenhead_direct"]\n',
     '    thd_r117 = r117_sw["tokenhead_direct"]\n'
     '    thd_r121 = r121_sw["tokenhead_direct"]\n', 1)
crep('    thd_r118 = r118_sw["tokenhead_direct"]\n',
     '    thd_r118 = r118_sw["tokenhead_direct"]\n'
     '    thd_r121_owners = 1  # r121 rides the same record dict\n', 1)
crep('        set_eq_120 = (sorted(s_ids)\n'
     '                      == thd_r120[tok]["captured_ids_full"])\n',
     '        set_eq_120 = (sorted(s_ids)\n'
     '                      == thd_r120[tok]["captured_ids_full"])\n'
     '        set_eq_121 = (sorted(s_ids)\n'
     '                      == thd_r121[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r120": set_eq_120}\n',
     '                    "set_equal_vs_r120": set_eq_120,\n'
     '                    "set_equal_vs_r121": set_eq_121}\n', 1)

# ---- 6. new_legs_r121_equal dict (after the r120 dict block) ----
nl120 = ('    new_legs_r120_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r120_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl120) == 1, "new_legs r120 block anchor missing"
src = src.replace(nl120, nl120 +
    '    new_legs_r121_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r121_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')

# ---- 7. the full-OUT new-legs block: add the r121 key ----
# (the 11-space form + the tokenhead line - the probe8-pinned unique block)
crep('           "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '           "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '           "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '           "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r121 key ----
# (the 8-space form + the tokenhead line - the probe8-pinned unique block)
crep('        "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '        "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n',
     '        "new_legs_r119_set_equal": new_legs_r119_equal,\n'
     '        "new_legs_r120_set_equal": new_legs_r120_equal,\n'
     '        "new_legs_r121_set_equal": new_legs_r121_equal,\n'
     '        "tokenhead_direct": {k: {"search_count": v["search_count"],\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r121 entry ----
crep('                                 "set_equal_vs_r120":\n'
     '                                     v["set_equal_vs_r120"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r120":\n'
     '                                     v["set_equal_vs_r120"],\n'
     '                                 "set_equal_vs_r121":\n'
     '                                     v["set_equal_vs_r121"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: TWELFTH->THIRTEENTH->FOURTEENTH, sweep-24->25 ----
crep('the sweep-24 fire (the THIRTEENTH chain',
     'the sweep-25 fire (the FOURTEENTH chain', 1)
crep('    # (h) SWEEP-24 CERTIFICATE captures (the THIRTEENTH reading: set-equal\n'
     '    # vs all TWELVE prior chains)\n',
     '    # (h) SWEEP-25 CERTIFICATE captures (the FOURTEENTH reading: set-equal\n'
     '    # vs all THIRTEEN prior chains)\n', 1)
crep('L4 search-route (sweep-24 certificate leg)',
     'L4 search-route (sweep-25 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the THIRTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120 TWELVE-chain certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the FOURTEENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119+r120+r121 THIRTEEN-chain\n'
     '    # certificate)\n', 1)
crep('print("SWEEP-24 CRAWL COMPLETE', 'print("SWEEP-25 CRAWL COMPLETE', 1)

# ---- 11. the out-form + body prose ----
crep('"MAINTENANCE form (the THIRTEENTH reading vs the "\n'
     '                    "twelve-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120 certificate) "\n',
     '"MAINTENANCE form (the FOURTEENTH reading vs the "\n'
     '                    "thirteen-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119+r120+r121 "\n'
     '                    "certificate) "\n', 1)
crep("the D74 rule's EIGHTH ORDINARY exercise ",
     "the D74 rule's NINTH ORDINARY exercise ", 1)
crep('the r121 registered sweep-24 form', 'the r122 registered sweep-25 form', 1)
crep('+ the 2_epoch chain (SEVENTEENTH reading)',
     '+ the 2_epoch chain (EIGHTEENTH reading)', 1)
crep('"FOURTEENTH derivation) + the naming-era leg at BOTH "',
     '"FIFTEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 12. the hole rider: FOURTEENTH -> FIFTEENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FOURTEENTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FIFTEENTH independent derivation',
     1)
crep('"re-derived on THIS run\'s live L1 \u2014 the FOURTEENTH "\n'
     '                 "independent derivation)"',
     '"re-derived on THIS run\'s live L1 \u2014 the FIFTEENTH "\n'
     '                 "independent derivation)"', 1)

# ---- 13. the OUT-dict form string's run-reference ----
n_form = src.count('the r122 registered sweep-25 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep25-r122.py \u2014 RUN 122: the cross-scale falsifier watch's
SWEEP 25 (the NINETEENTH maintenance read; $0) \u2014 the r122 registered
form, cloned from watch-sweep24-r121.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 25, maintenance_read_n 19, result files
r122-*, the tokenhead triple at the FOURTEENTH reading, the 2_epoch chain
EIGHTEENTH reading, the hole rider's FIFTEENTH derivation, the naming-era
leg at BOTH faces, the certificate chains' THIRTEEN-chain form \u2014 the r121
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (ninth): this run OWNS this module's name (written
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
is the LINEAGE'S OWN (watch-sweep24-r121.py <- watch-sweep23-r120.py <-
watch-sweep22-r119.py <- watch-sweep21-r118.py <- watch-sweep20-r117.py <-
watch-sweep19-r116.py <- the r110 Link-header form), copied byte-exactly \u2014
this clone does NOT use "&page=N" pagination; the r110 draft defect (its
own first draft invented pagination and read L1 1,000 vs the 5,136
certificate) is registered D68, and the rule for every future sweep =
pagination byte-derived from the lineage module, never reinvented.

THE NINETEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead FOURTEENTH reading 1/1/1 set-equal vs the THIRTEEN chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119 + r120 + r121).
  (iv)  2_epoch EIGHTEENTH reading chain-equal (THIRTEEN chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider FIFTEENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2) ====
checks = {
    'token r122': ('"run": 122', 1),
    'sweep_n 25': ('"sweep_n": 25', 1),
    'maint 19': ('"maintenance_read_n": 19', 1),
    'r121 chain load': ('r121_sw = json.load', 1),
    'r121 watch file': ('r121-watch-sweep24.json', 1),
    'epoch_r121': ('    epoch_r121 = r121_sw["sweep15_certificate_legs"]["2_epoch"][', 1),
    'epoch seteq r121': ('    epoch_set_equal_r121 = (disc["2_epoch"]["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and epoch_set_equal_r121)', 1),
    'thd_r121': ('    thd_r121 = r121_sw["tokenhead_direct"]', 1),
    'set_eq_121 once': ('        set_eq_121 = (sorted(s_ids)', 1),
    'live-dict r121 once': ('                    "set_equal_vs_r121": set_eq_121}', 1),
    'holds conjunct r121': ('        and thd[t]["set_equal_vs_r121"]', 1),
    'summary r121': ('                                 "set_equal_vs_r121":\n                                     v["set_equal_vs_r121"]}', 1),
    'new_legs_r121_equal': ('    new_legs_r121_equal = {', 1),
    'full-out r121 key': ('           "new_legs_r121_set_equal": new_legs_r121_equal,', 1),
    'headline r121 key': ('\n        "new_legs_r121_set_equal": new_legs_r121_equal,', 1),
    'comment (a) FOURTEENTH': ('the sweep-25 fire (the FOURTEENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-25 CERTIFICATE captures (the FOURTEENTH reading: set-equal', 1),
    'disc layer label': ('(sweep-25 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119+r120+r121 THIRTEEN-chain', 1),
    'print SWEEP-25': ('print("SWEEP-25 CRAWL COMPLETE', 1),
    'print SWEEP-24 GONE': ('SWEEP-24 CRAWL', 0),
    'out-form FOURTEENTH': ('(the FOURTEENTH reading vs the "', 1),
    'thirteen-chain cert': ('"thirteen-chain r106+r107+r109+r110+r112+r113"', 1),
    'D74 NINTH out': ("the D74 rule's NINTH ORDINARY exercise", 1),
    'D74 EIGHTH GONE': ("the D74 rule's EIGHTH ORDINARY exercise", 0),
    'docstring r122 wrapped': ('SWEEP 25 (the NINETEENTH maintenance read; $0) \u2014 the r122 registered', 1),
    'docstring form-line wrap': ('the r122 registered\nform, cloned from', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch EIGHTEENTH out': ('+ the 2_epoch chain (EIGHTEENTH reading)', 1),
    'FIFTEENTH out': ('"FIFTEENTH derivation) + the naming-era leg at BOTH "', 1),
    'hole comment FIFTEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the FIFTEENTH independent derivation', 1),
    'hole layer FIFTEENTH': ("\"re-derived on THIS run's live L1 \u2014 the FIFTEENTH \"", 1),
    'docstring NINETEENTH': ('SWEEP 25 (the NINETEENTH maintenance read; $0)', 1),
    'docstring FOURTEENTH chains': ('tokenhead FOURTEENTH reading 1/1/1 set-equal vs the THIRTEEN chains', 1),
    'docstring EIGHTEENTH': ('2_epoch EIGHTEENTH reading chain-equal (THIRTEEN chains)', 1),
    'docstring FIFTEENTH': ('hole rider FIFTEENTH derivation (30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (ninth)', 1),
    'docstring clone-source x2': ('watch-sweep24-r121.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'no r121 headline': ('"r121-headline.json"', 0),
    'no r120 chain key GONE': ('new_legs_r120_set_equal": new_legs_r120_equal,', 2),
    'r122 headline name': ('"r122-headline.json"', 1),
    'emdash count 11': ('\u2014', 11),
}
missing = []
for k, (needle, exp) in checks.items():
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

for nm in ('r122-watch-sweep25.json', 'r122-headline.json'):
    n = src.count(nm)
    print(f"{'OK ' if n >= 1 else 'BAD'} out-name {nm}: {n}")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep25-r122.py")