r"""clone-sweep21-r118.py — RUN 118: authors watch-sweep21-r118.py by name,
cloned from watch-sweep20-r117.py per the D68 registered clone rule (the
_crawl Link-header pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 ORDINARY EXERCISE (fifth): the module is named for its AUTHORING run;
sweep-21 is authored r118, to fire on this run.

Clone transforms (each disclosed, each counted):
  - sweep_n 20 -> 21; maintenance_read_n 14 -> 15; run 117 -> 118
  - result files r117-* -> r118-*
  - the tokenhead triple at the TENTH reading, set-equal vs NINE chains
    (r106+r107+r109+r110+r112+r113+r115+r116+r117)
  - the 2_epoch chain FOURTEENTH reading (NINE chains)
  - the new-legs set-equal legs gain the SAME ninth member
  - the hole rider's ELEVENTH derivation
  - D74 ORDINARY EXERCISE (fifth) — docstring + out-form both
  - the naming-era/other registered comments carried forward
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep20-r117.py")
DST = os.path.join(HERE, "watch-sweep21-r118.py")

with open(SRC) as f:
    src = f.read()

# ==== D75 helper: counted replace ====
n_repl = 0
def crep(old, new, expect=1):
    global src, n_repl
    n = src.count(old)
    assert n == expect, f"D75 counted-replace failed: {n} != {expect} for {old[:90]!r}"
    src = src.replace(old, new)
    n_repl += 1

# ---- 0. the pagination mechanism: verify the _crawl block byte-presence ----
crawl_start = src.find("def _crawl(base, max_pages=10):")
crawl_end = src.find("def _fold_cs", crawl_start)
assert crawl_start > 0 and crawl_end > crawl_start, "crawl block not found"
crawl_block = src[crawl_start:crawl_end]
assert 'link.split("<")[1].split(">")[0]' in crawl_block, "pagination needle missing — ABORT"
assert "'rel=\"next\"'" in crawl_block, "Link-header needle missing — ABORT"
page_n_before = src.count("&page=N")
assert page_n_before == 1, (
    f"unexpected &page=N pagination count {page_n_before} — ABORT "
    "(the only legitimate occurrence is the docstring's D68 warning)")

# ---- 1. result-file renames FIRST ----
crep('r117-watch-sweep20.json', 'r118-watch-sweep21.json', 2)
crep('"r117-headline.json"', '"r118-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 20,', '"sweep_n": 21,', 1)
crep('"maintenance_read_n": 14,', '"maintenance_read_n": 15,', 1)
crep('"run": 117,', '"run": 118,', 1)

# ---- 3. r117 chain load (the NINTH member) ----
r116_load = ('    r116_sw = json.load(open(os.path.join(RESULTS,\n'
             '                                          "r116-watch-sweep19.json")))\n')
assert src.count(r116_load) == 1, "r116 load anchor missing"
src = src.replace(r116_load, r116_load +
    '    r117_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          "r117-watch-sweep20.json")))\n')

# ---- 4. epoch chain: r117 assignments + set-equal + conjunct ----
crep('    epoch_r116 = r116_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r116 = r116_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r117 = r117_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r116 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r116)\n',
     '    epoch_set_equal_r116 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r116)\n'
     '    epoch_set_equal_r117 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r117)\n', 1)
crep('                         and epoch_set_equal_r116)\n',
     '                         and epoch_set_equal_r116\n'
     '                         and epoch_set_equal_r117)\n', 1)

# ---- 5. tokenhead: r117 chain member ----
crep('    thd_r116 = r116_sw["tokenhead_direct"]\n',
     '    thd_r116 = r116_sw["tokenhead_direct"]\n'
     '    thd_r117 = r117_sw["tokenhead_direct"]\n', 1)
crep('        set_eq_116 = (sorted(s_ids)\n'
     '                      == thd_r116[tok]["captured_ids_full"])\n',
     '        set_eq_116 = (sorted(s_ids)\n'
     '                      == thd_r116[tok]["captured_ids_full"])\n'
     '        set_eq_117 = (sorted(s_ids)\n'
     '                      == thd_r117[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r115": set_eq_115,\n'
     '                    "set_equal_vs_r116": set_eq_116}\n',
     '                    "set_equal_vs_r115": set_eq_115,\n'
     '                    "set_equal_vs_r116": set_eq_116,\n'
     '                    "set_equal_vs_r117": set_eq_117}\n', 1)
crep('        and thd[t]["set_equal_vs_r116"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r116"]\n'
     '        and thd[t]["set_equal_vs_r117"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)

# ---- 6. new_legs_r117_equal dict (after the r116 dict block) ----
nl116 = ('    new_legs_r116_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r116_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl116) == 1, "new_legs r116 block anchor missing"
src = src.replace(nl116, nl116 +
    '    new_legs_r117_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r117_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')

# ---- 7. the full-OUT new-legs block: add the r117 key ----
crep('           "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "new_legs_r116_set_equal": new_legs_r116_equal,\n',
     '           "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "new_legs_r116_set_equal": new_legs_r116_equal,\n'
     '           "new_legs_r117_set_equal": new_legs_r117_equal,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r117 key ----
crep('        "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '        "new_legs_r116_set_equal": new_legs_r116_equal,\n',
     '        "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '        "new_legs_r116_set_equal": new_legs_r116_equal,\n'
     '        "new_legs_r117_set_equal": new_legs_r117_equal,\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r117 entry ----
crep('                                 "set_equal_vs_r115":\n'
     '                                     v["set_equal_vs_r115"],\n'
     '                                 "set_equal_vs_r116":\n'
     '                                     v["set_equal_vs_r116"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r115":\n'
     '                                     v["set_equal_vs_r115"],\n'
     '                                 "set_equal_vs_r116":\n'
     '                                     v["set_equal_vs_r116"],\n'
     '                                 "set_equal_vs_r117":\n'
     '                                     v["set_equal_vs_r117"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: NINTH->TENTH, EIGHT->NINE, sweep-20->21 ----
crep('    # (a) ORG CERTIFICATE (L1) — the sweep-20 fire (the NINTH chain\n'
     '    # member: the r116 capture set now rides as a PRIOR READING)\n',
     '    # (a) ORG CERTIFICATE (L1) — the sweep-21 fire (the TENTH chain\n'
     '    # member: the r117 capture set now rides as a PRIOR READING)\n', 1)
crep('    # (h) SWEEP-20 CERTIFICATE captures (the NINTH reading: set-equal\n'
     '    # vs all EIGHT prior chains)\n',
     '    # (h) SWEEP-21 CERTIFICATE captures (the TENTH reading: set-equal\n'
     '    # vs all NINE prior chains)\n', 1)
crep('"layer": "L4 search-route (sweep-20 certificate leg)"',
     '"layer": "L4 search-route (sweep-21 certificate leg)"', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the NINTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116 EIGHT-chain certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117 NINE-chain certificate)\n', 1)
crep('print("SWEEP-20 CRAWL COMPLETE', 'print("SWEEP-21 CRAWL COMPLETE', 1)

# ---- 11. the out-form + body prose ----
crep('"MAINTENANCE form (the NINTH reading vs the "\n'
     '                    "eight-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116 certificate) "\n',
     '"MAINTENANCE form (the TENTH reading vs the "\n'
     '                    "nine-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117 certificate) "\n', 1)
crep("the D74 rule's FOURTH ORDINARY exercise ",
     "the D74 rule's FIFTH ORDINARY exercise ", 1)
crep('the r117 registered sweep-20 form', 'the r118 registered sweep-21 form', 1)
crep('+ the 2_epoch chain (THIRTEENTH reading)', '+ the 2_epoch chain (FOURTEENTH reading)', 1)
crep('"TENTH derivation) + the naming-era leg at BOTH "',
     '"ELEVENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 12. the hole rider: TENTH -> ELEVENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER — the TENTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER — the ELEVENTH independent derivation', 1)
crep('re-derived on THIS run\'s live L1 — the TENTH "\n'
     '                 "independent derivation)',
     're-derived on THIS run\'s live L1 — the ELEVENTH "\n'
     '                 "independent derivation)', 1)

# ---- 13. the docstring: re-authored wholesale (the r115 rev-2 lesson) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep21-r118.py — RUN 118: the cross-scale falsifier watch's
SWEEP 21 (the FIFTEENTH maintenance read; $0) — the r118 registered form,
cloned from watch-sweep20-r117.py by the D68 registered clone rule (the
Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented; the
disclosed diffs: sweep_n 21, maintenance_read_n 15, result files r118-*,
the tokenhead triple at the TENTH reading, the 2_epoch chain FOURTEENTH
reading, the hole rider's ELEVENTH derivation, the naming-era leg at BOTH
faces, the certificate chains' NINE-chain form — the r117 capture rides
the prior-reading side) AND the D75 counted-replace discipline (every
transform asserted at its expected count).

D74 ORDINARY EXERCISE (fifth): this run OWNS this module's name (written
by the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time — this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this run).

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination
is the LINEAGE'S OWN (watch-sweep20-r117.py <- watch-sweep19-r116.py <-
watch-sweep18-r115.py <- watch-sweep17-r113.py <- the r110 Link-header
form), copied byte-exactly — this clone does NOT use "&page=N" pagination;
the r110 draft defect (its own first draft invented pagination and read L1
1,000 vs the 5,136 certificate) is registered D68, and the rule for every
future sweep = pagination byte-derived from the lineage module, never
reinvented.

THE FIFTEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead TENTH reading 1/1/1 set-equal vs the NINE chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117).
  (iv)  2_epoch FOURTEENTH reading chain-equal (NINE chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider ELEVENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2) ====
checks = {
    'token r118': ('"run": 118', 1),
    'sweep_n 21': ('"sweep_n": 21', 1),
    'maint 15': ('"maintenance_read_n": 15', 1),
    'r117 chain load': ('r117_sw = json.load', 1),
    'r117 watch file': ('r117-watch-sweep20.json', 1),
    'epoch_r117': ('    epoch_r117 = r117_sw["sweep15_certificate_legs"]["2_epoch"][', 1),
    'epoch seteq r117': ('    epoch_set_equal_r117 = (disc["2_epoch"]["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and epoch_set_equal_r117)', 1),
    'thd_r117': ('    thd_r117 = r117_sw["tokenhead_direct"]', 1),
    'set_eq_117': ('        set_eq_117 = (sorted(s_ids)', 1),
    'live-dict r117': ('                    "set_equal_vs_r117": set_eq_117}', 1),
    'holds conjunct': ('        and thd[t]["set_equal_vs_r117"]', 1),
    'new_legs_r117_equal': ('    new_legs_r117_equal = {', 1),
    'full-out r117 key': ('           "new_legs_r117_set_equal": new_legs_r117_equal,', 1),
    'headline r117 key': ('\n        "new_legs_r117_set_equal": new_legs_r117_equal,', 1),
    'summary r117': ('                                 "set_equal_vs_r117":\n                                     v["set_equal_vs_r117"]}', 1),
    'comment (a)': ('the sweep-21 fire (the TENTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-21 CERTIFICATE captures (the TENTH reading: set-equal', 1),
    'disc layer label': ('(sweep-21 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117 NINE-chain certificate)', 1),
    'print SWEEP-21': ('print("SWEEP-21 CRAWL COMPLETE', 1),
    'print SWEEP-20 GONE': ('SWEEP-20', 0),
    'out-form TENTH': ('(the TENTH reading vs the "', 1),
    'nine-chain cert': ('"nine-chain r106+r107+r109+r110+r112+r113"', 1),
    'D74 FIFTH out': ("the D74 rule's FIFTH ORDINARY exercise", 1),
    'D74 FOURTH GONE': ("the D74 rule's FOURTH ORDINARY exercise", 0),
    'form r118': ('the r118 registered sweep-21 form', 1),
    '2_epoch FOURTEENTH out': ('+ the 2_epoch chain (FOURTEENTH reading)', 1),
    'ELEVENTH out': ('"ELEVENTH derivation) + the naming-era leg at BOTH "', 1),
    'hole comment ELEVENTH': ('    # (i) THE HOLE-CONSENSUS RIDER — the ELEVENTH independent derivation', 1),
    'hole layer ELEVENTH': ('re-derived on THIS run\'s live L1 — the ELEVENTH "', 1),
    'docstring FIFTEENTH': ('SWEEP 21 (the FIFTEENTH maintenance read; $0)', 1),
    'docstring TENTH chains': ('tokenhead TENTH reading 1/1/1 set-equal vs the NINE chains', 1),
    'docstring FOURTEENTH': ('2_epoch FOURTEENTH reading chain-equal (NINE chains)', 1),
    'docstring ELEVENTH': ('hole rider ELEVENTH derivation (30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (fifth)', 1),
    'docstring D75': ('D75 counted-replace discipline', 1),
    'docstring clone-source': ('watch-sweep20-r117.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'no r117 headline': ('"r117-headline.json"', 0),
}
missing = []
for k, (needle, exp) in checks.items():
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

for nm in ('r118-watch-sweep21.json', 'r118-headline.json'):
    n = src.count(nm)
    print(f"{'OK ' if n >= 1 else 'BAD'} out-name {nm}: {n}")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep21-r118.py")