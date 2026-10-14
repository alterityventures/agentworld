"""clone-sweep20-r117.py — RUN 117: authors watch-sweep20-r117.py by name,
cloned from watch-sweep19-r116.py per the D68 registered clone rule (the
_crawl Link-header pagination copied byte-exactly, never reinvented) and
the D74 anti-misfire rule's clone-source convention (the module is named
for its AUTHORING run; sweep-20 is authored r117, to fire on this run).

NEW LINEAGE RULE REGISTERED THIS RUN — D75 (counted-replace discipline):
the r116 clone (clone-sweep19-r116.py) used bare str.replace() for most
transforms; eight silent misses/warts shipped in the r116 module (all
benign in-record, all registered in NOTES r117):
  w1  final print said "SWEEP-18 CRAWL COMPLETE"
  w2  (a)-comment stale ("sweep-18 fire (the SEVENTH chain member: r113)")
  w3  (h)-comment stale ("SWEEP-18 ... SEVENTH reading ... SIX prior")
  w4  (k)-comment stale ("SEVENTH reading ... SIX-chain")
  w5  disc layer-label stale ("sweep-18 certificate leg")
  w6  out-form D74 ordinal stale ("SECOND ORDINARY exercise" vs the
      docstring's THIRD)
  w7  duplicated dict keys: "new_legs_r115_set_equal" injected twice at
      BOTH the full-out and headline sites (benign — same variable —
      but the doubled line is a clone-transform artifact class)
  w8  headline tokenhead summary missing "set_equal_vs_r115"; headline
      new-legs summary missing the r110 entry entirely
D75 RULE: every clone textual transform must be COUNTED-AND-ASSERTED —
the source string's expected occurrence count (usually 1) is checked
BEFORE replace and the post-state needles verified AFTER; a zero-count
hit ABORTS the clone. This script implements D75 throughout.

The clone transforms (each disclosed):
  - sweep_n 19 -> 20; maintenance_read_n 13 -> 14; run 116 -> 117
  - result files r116-* -> r117-* (BEFORE the r116 chain-load insertion,
    so the new load line survives the rename)
  - the tokenhead triple at the NINTH reading, set-equal vs EIGHT chains
    (r106+r107+r109+r110+r112+r113+r115+r116)
  - the 2_epoch chain THIRTEENTH reading (EIGHT chains; the r116 record
    joins at its OWN register: results/r116-watch-sweep19.json's
    sweep15_certificate_legs key — the lineage key form kept)
  - the new-legs set-equal legs gain the SAME eighth member
  - the hole rider's TENTH derivation (incl. the stale line-506 comment
    the r116 clone left at EIGHTH)
  - D74 ORDINARY EXERCISE (fourth) — docstring + out-form both
  - the w1..w8 cleanup, disclosed above (D75's first live application)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep19-r116.py")
DST = os.path.join(HERE, "watch-sweep20-r117.py")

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
assert 'link.split("<")[1].split(">")[0]' in crawl_block, \
    "pagination mechanism needle missing — ABORT"
assert "'rel=\"next\"'" in crawl_block, "Link-header needle missing — ABORT"
page_n_before = src.count("&page=N")
assert page_n_before == 1, (
    f"unexpected &page=N pagination count {page_n_before} — ABORT "
    "(the only legitimate occurrence is the docstring's D68 warning)")

# ---- 1. result-file renames FIRST (so the r116 chain-load added later
#         survives the rename) ----
crep('r116-watch-sweep19.json', 'r117-watch-sweep20.json', 2)
crep('"r116-headline.json"', '"r117-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 19,', '"sweep_n": 20,', 1)
crep('"maintenance_read_n": 13,', '"maintenance_read_n": 14,', 1)
crep('"run": 116,', '"run": 117,', 1)

# ---- 3. r116 chain load (the EIGHTH member) ----
r115_load = ('    r115_sw = json.load(open(os.path.join(RESULTS,\n'
             '                                          "r115-watch-sweep18.json")))\n')
assert src.count(r115_load) == 1, "r115 load anchor missing"
src = src.replace(r115_load, r115_load +
    '    r116_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          "r116-watch-sweep19.json")))\n')

# ---- 4. epoch chain: r116 assignments + set-equal + conjunct ----
crep('    epoch_r115 = r115_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r115 = r115_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r116 = r116_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r115 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r115)\n',
     '    epoch_set_equal_r115 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r115)\n'
     '    epoch_set_equal_r116 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r116)\n', 1)
crep('                         and epoch_set_equal_r115)\n',
     '                         and epoch_set_equal_r115\n'
     '                         and epoch_set_equal_r116)\n', 1)

# ---- 5. tokenhead: r116 chain member ----
crep('    thd_r115 = r115_sw["tokenhead_direct"]\n',
     '    thd_r115 = r115_sw["tokenhead_direct"]\n'
     '    thd_r116 = r116_sw["tokenhead_direct"]\n', 1)
crep('        set_eq_115 = (sorted(s_ids)\n'
     '                      == thd_r115[tok]["captured_ids_full"])\n',
     '        set_eq_115 = (sorted(s_ids)\n'
     '                      == thd_r115[tok]["captured_ids_full"])\n'
     '        set_eq_116 = (sorted(s_ids)\n'
     '                      == thd_r116[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r113": set_eq_113,\n'
     '                    "set_equal_vs_r115": set_eq_115}\n',
     '                    "set_equal_vs_r113": set_eq_113,\n'
     '                    "set_equal_vs_r115": set_eq_115,\n'
     '                    "set_equal_vs_r116": set_eq_116}\n', 1)
crep('        and thd[t]["set_equal_vs_r115"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r115"]\n'
     '        and thd[t]["set_equal_vs_r116"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)

# ---- 6. new_legs_r116_equal dict (after the r115 dict block) ----
nl115 = ('    new_legs_r115_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r115_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl115) == 1, "new_legs r115 block anchor missing"
src = src.replace(nl115, nl115 +
    '    new_legs_r116_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r116_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')

# ---- 7. the w7 cleanup + r116 entries: the FULL-OUT new-legs block ----
crep('           "new_legs_r113_set_equal": new_legs_r113_equal,\n'
     '        "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "tokenhead_direct": thd,\n',
     '           "new_legs_r113_set_equal": new_legs_r113_equal,\n'
     '           "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "new_legs_r116_set_equal": new_legs_r116_equal,\n'
     '           "tokenhead_direct": thd,\n', 1)

# ---- 8. the w7/w8 cleanup + r110+r116: the HEADLINE new-legs block ----
crep('        "new_legs_r113_set_equal": new_legs_r113_equal,\n'
     '        "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '           "new_legs_r115_set_equal": new_legs_r115_equal,\n',
     '        "new_legs_r110_set_equal": new_legs_r110_equal,\n'
     '        "new_legs_r113_set_equal": new_legs_r113_equal,\n'
     '        "new_legs_r115_set_equal": new_legs_r115_equal,\n'
     '        "new_legs_r116_set_equal": new_legs_r116_equal,\n', 1)

# ---- 9. the w8 cleanup + r115/r116: the HEADLINE tokenhead summary ----
crep('                                 "set_equal_vs_r112":\n'
     '                                     v["set_equal_vs_r112"],\n'
     '                                 "set_equal_vs_r113":\n'
     '                                     v["set_equal_vs_r113"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r112":\n'
     '                                     v["set_equal_vs_r112"],\n'
     '                                 "set_equal_vs_r113":\n'
     '                                     v["set_equal_vs_r113"],\n'
     '                                 "set_equal_vs_r115":\n'
     '                                     v["set_equal_vs_r115"],\n'
     '                                 "set_equal_vs_r116":\n'
     '                                     v["set_equal_vs_r116"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. the w1/w2/w3/w4/w5 comment-and-label cleanup ----
crep('    # (a) ORG CERTIFICATE (L1) — the sweep-18 fire (the SEVENTH chain\n'
     '    # member: the r113 capture set now rides as a PRIOR READING)\n',
     '    # (a) ORG CERTIFICATE (L1) — the sweep-20 fire (the NINTH chain\n'
     '    # member: the r116 capture set now rides as a PRIOR READING)\n', 1)
crep('    # (h) SWEEP-18 CERTIFICATE captures (the SEVENTH reading: set-equal\n'
     '    # vs all SIX prior chains)\n',
     '    # (h) SWEEP-20 CERTIFICATE captures (the NINTH reading: set-equal\n'
     '    # vs all EIGHT prior chains)\n', 1)
crep('"layer": "L4 search-route (sweep-18 certificate leg)"',
     '"layer": "L4 search-route (sweep-20 certificate leg)"', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the SEVENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113 SIX-chain certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the NINTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116 EIGHT-chain certificate)\n', 1)
crep('print("SWEEP-18 CRAWL COMPLETE', 'print("SWEEP-20 CRAWL COMPLETE', 1)

# ---- 11. the w6 cleanup + readings: the out-form + body prose ----
crep('"MAINTENANCE form (the EIGHTH reading vs the "\n'
     '                    "seven-chain r106+r107+r109+r110+r112+r113+r115 "\n'
     '                    "certificate) "\n',
     '"MAINTENANCE form (the NINTH reading vs the "\n'
     '                    "eight-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116 certificate) "\n', 1)
crep("the D74 rule's SECOND ORDINARY exercise ",
     "the D74 rule's FOURTH ORDINARY exercise ", 1)
crep('the r115 registered sweep-19 form', 'the r117 registered sweep-20 form', 1)
# (the ": the maintenance" tail of that same out-form line survives the
#  generic replace above — a second specific replace would double-hit:
#  D75's counted-assert caught exactly this redundancy during authoring)
crep('+ the 2_epoch chain (TWELFTH reading)', '+ the 2_epoch chain (THIRTEENTH reading)', 1)
crep('"NINTH derivation) + the naming-era leg at BOTH "',
     '"TENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 12. the hole rider: TENTH (incl. the w-class stale line-506 comment) ----
crep('    # (i) THE HOLE-CONSENSUS RIDER — the EIGHTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER — the TENTH independent derivation', 1)
crep('re-derived on THIS run\'s live L1 — the NINTH "\n'
     '                 "independent derivation)',
     're-derived on THIS run\'s live L1 — the TENTH "\n'
     '                 "independent derivation)', 1)

# ---- 13. the docstring: re-authored wholesale (the r115 rev-2 lesson) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep20-r117.py — RUN 117: the cross-scale falsifier watch's
SWEEP 20 (the FOURTEENTH maintenance read; $0) — the r117 registered form,
cloned from watch-sweep19-r116.py by the D68 registered clone rule (the
Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented; the
disclosed diffs: sweep_n 20, maintenance_read_n 14, result files r117-*,
the tokenhead triple at the NINTH reading, the 2_epoch chain THIRTEENTH
reading, the hole rider's TENTH derivation, the naming-era leg at BOTH
faces, the certificate chains' EIGHT-chain form — the r116 capture rides
the prior-reading side) AND the D75 counted-replace discipline (every
transform asserted at its expected count; the r116 clone's eight warts
w1..w8 cleaned here, registered in NOTES run-117).

D74 ORDINARY EXERCISE (fourth): this run OWNS this module's name (written
by the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time — this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this run).

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination
is the LINEAGE'S OWN (watch-sweep19-r116.py ← watch-sweep18-r115.py ←
watch-sweep17-r113.py ← the r110 Link-header form), copied byte-exactly —
this clone does NOT use "&page=N" pagination; the r110 draft defect (its
own first draft invented pagination and read L1 1,000 vs the 5,136
certificate) is registered D68, and the rule for every future sweep =
pagination byte-derived from the lineage module, never reinvented.

THE FOURTEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead NINTH reading 1/1/1 set-equal vs the EIGHT chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116).
  (iv)  2_epoch THIRTEENTH reading chain-equal (EIGHT chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider TENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2) ====
checks = {
    'token r117': ('"run": 117', 1),
    'sweep_n 20': ('"sweep_n": 20', 1),
    'maint 14': ('"maintenance_read_n": 14', 1),
    'r116 chain load': ('r116_sw = json.load', 1),
    'r116 watch file': ('r116-watch-sweep19.json', 1),
    'epoch_r116': ('    epoch_r116 = r116_sw["sweep15_certificate_legs"]["2_epoch"][', 1),
    'epoch seteq r116': ('    epoch_set_equal_r116 = (disc["2_epoch"]["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and epoch_set_equal_r116)', 1),
    'thd_r116': ('    thd_r116 = r116_sw["tokenhead_direct"]', 1),
    'set_eq_116': ('        set_eq_116 = (sorted(s_ids)', 1),
    'live-dict r116': ('                    "set_equal_vs_r116": set_eq_116}', 1),
    'holds conjunct': ('        and thd[t]["set_equal_vs_r116"]', 1),
    'new_legs_r116_equal': ('    new_legs_r116_equal = {', 1),
    'full-out r116 key': ('           "new_legs_r116_set_equal": new_legs_r116_equal,', 1),
    'headline r116 key': ('\n        "new_legs_r116_set_equal": new_legs_r116_equal,', 1),
    'full-out dup GONE': ('           "new_legs_r115_set_equal": new_legs_r115_equal,\n        "new_legs_r115_set_equal"', 0),
    'headline dup GONE': ('        "new_legs_r115_set_equal": new_legs_r115_equal,\n           "new_legs_r115_set_equal"', 0),
    'headline r110 restored': ('\n        "new_legs_r110_set_equal": new_legs_r110_equal,', 1),
    'summary r115': ('                                 "set_equal_vs_r115":\n                                     v["set_equal_vs_r115"],', 1),
    'summary r116': ('                                 "set_equal_vs_r116":\n                                     v["set_equal_vs_r116"]}', 1),
    'comment (a)': ('the sweep-20 fire (the NINTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-20 CERTIFICATE captures (the NINTH reading: set-equal', 1),
    'disc layer label': ('(sweep-20 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116 EIGHT-chain certificate)', 1),
    'print SWEEP-20': ('print("SWEEP-20 CRAWL COMPLETE', 1),
    'print SWEEP-18 GONE': ('SWEEP-18', 0),
    'out-form NINTH': ('(the NINTH reading vs the "', 1),
    'eight-chain cert': ('"eight-chain r106+r107+r109+r110+r112+r113"', 1),
    'D74 FOURTH out': ("the D74 rule's FOURTH ORDINARY exercise", 1),
    'D74 THIRD GONE': ("the D74 rule's SECOND ORDINARY exercise", 0),
    'form r117': ('the r117 registered sweep-20 form', 1),
    '2_epoch THIRTEENTH out': ('+ the 2_epoch chain (THIRTEENTH reading)', 1),
    'TENTH out': ('"TENTH derivation) + the naming-era leg at BOTH "', 1),
    'hole comment TENTH': ('    # (i) THE HOLE-CONSENSUS RIDER — the TENTH independent derivation', 1),
    'hole layer TENTH': ('re-derived on THIS run\'s live L1 — the TENTH "', 1),
    'docstring FOURTEENTH': ('SWEEP 20 (the FOURTEENTH maintenance read; $0)', 1),
    'docstring NINTH chains': ('tokenhead NINTH reading 1/1/1 set-equal vs the EIGHT chains', 1),
    'docstring THIRTEENTH': ('2_epoch THIRTEENTH reading chain-equal (EIGHT chains)', 1),
    'docstring TENTH': ('hole rider TENTH derivation (30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (fourth)', 1),
    'docstring D75': ('D75 counted-replace discipline', 1),
    'docstring clone-source': ('watch-sweep19-r116.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'no r116 headline': ('"r116-headline.json"', 0),
}
missing = []
for k, (needle, exp) in checks.items():
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

# the r117 out-name needles
for nm in ('r117-watch-sweep20.json', 'r117-headline.json'):
    n = src.count(nm)
    print(f"{'OK ' if n >= 1 else 'BAD'} out-name {nm}: {n}")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep20-r117.py")