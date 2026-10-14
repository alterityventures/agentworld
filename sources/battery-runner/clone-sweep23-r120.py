"""clone-sweep23-r120.py — RUN 120: authors watch-sweep23-r120.py by name,
cloned from watch-sweep22-r119.py per the D68 registered clone rule (the
_crawl Link-header pagination copied byte-exactly, never reinvented) and
the D75 counted-replace rule (every transform asserted at expected count).
D74 SEVENTH ORDINARY EXERCISE (the r120 handoff's own instruction: the
chain-extension ride): the module is named for its AUTHORING run; sweep-23
is authored r120, so that sweep-23 fires on RUN 121 — the handoff's
"-r120" suffix is the registration.

Clone transforms (each disclosed, each counted):
  - sweep_n 22 -> 23; maintenance_read_n 16 -> 17; run 119 -> 120
    (the module's OWN record's "run" field reads 120: the authoring run
    owns the record, per the r119 clone's identical form — the r120
    clone wrote run 119; the r121 handoff registered this as correct)
  - result files r119-* -> r120-*
  - the tokenhead triple at the TWELFTH reading, set-equal vs ELEVEN
    chains (r106+r107+r109+r110+r112+r113+r115+r116+r117+r118+r119)
  - the 2_epoch chain SIXTEENTH reading (ELEVEN chains)
  - the new-legs set-equal legs gain the SAME ELEVENTH member (r119)
  - the hole rider's THIRTEENTH derivation
  - D74 ORDINARY EXERCISE (sixth -> seventh) - docstring + out-form both
  - the naming-era/other registered comments carried forward

THE EM-DASH DISCIPLINE (the r120 subfamily's registered form, applied at
AUTHORING time this run): every counted replace re-emits U+2014 in the
replacement bytes where the parent carried U+2014; the prefire gate's
leg-11 census then compares totals (expected delta 0). The clone NEVER
retypes comment/prose bytes from memory: replace-strings are copied from
the parent's read source.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep22-r119.py")
DST = os.path.join(HERE, "watch-sweep23-r120.py")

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
crep('r119-watch-sweep22.json', 'r120-watch-sweep23.json', 2)
crep('"r119-headline.json"', '"r120-headline.json"', 1)

# ---- 2. counters ----
crep('"sweep_n": 22,', '"sweep_n": 23,', 1)
crep('"maintenance_read_n": 16,', '"maintenance_read_n": 17,', 1)
crep('"run": 119,', '"run": 120,', 1)

# ---- 3. r119 chain load (the ELEVENTH member) ----
r118_load = ('    r118_sw = json.load(open(os.path.join(RESULTS,\n'
             '                                          "r118-watch-sweep21.json")))\n')
assert src.count(r118_load) == 1, "r118 load anchor missing"
src = src.replace(r118_load, r118_load +
    '    r119_sw = json.load(open(os.path.join(RESULTS,\n'
    '                                          "r119-watch-sweep22.json")))\n')

# ---- 4. epoch chain: r119 assignments + set-equal + conjunct ----
# (the D75 live catch: the first draft's needle typed from memory put the
# r119 assignment after the set-equals; the parent's actual order is
# assignments FIRST, then the set-equal block — needle re-derived from
# the parent's read bytes, disclosed)
crep('    epoch_r118 = r118_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n',
     '    epoch_r118 = r118_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n'
     '    epoch_r119 = r119_sw["sweep15_certificate_legs"]["2_epoch"][\n'
     '        "captured_ids_full"]\n', 1)
crep('    epoch_set_equal_r118 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r118)\n',
     '    epoch_set_equal_r118 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r118)\n'
     '    epoch_set_equal_r119 = (disc["2_epoch"]["captured_ids_full"]\n'
     '                            == epoch_r119)\n', 1)
crep('                         and epoch_set_equal_r118)\n',
     '                         and epoch_set_equal_r118\n'
     '                         and epoch_set_equal_r119)\n', 1)

# ---- 5. tokenhead: r119 chain member ----
# (the D75 live catch x2: the first draft ordered these needles by
# memory — the parent pairs each set_eq computation with its dict-entry
# extension, one per suffix; re-derived from the parent's read bytes)
crep('        and thd[t]["set_equal_vs_r118"]\n'
     '        for t in TOKENHEAD_DIRECT)',
     '        and thd[t]["set_equal_vs_r118"]\n'
     '        and thd[t]["set_equal_vs_r119"]\n'
     '        for t in TOKENHEAD_DIRECT)', 1)
crep('    thd_r117 = r117_sw["tokenhead_direct"]\n',
     '    thd_r117 = r117_sw["tokenhead_direct"]\n'
     '    thd_r119 = r119_sw["tokenhead_direct"]\n', 1)
crep('    thd_r118 = r118_sw["tokenhead_direct"]\n',
     '    thd_r118 = r118_sw["tokenhead_direct"]\n'
     '    thd_r119_owners = 1  # r119 rides the same record dict\n', 1)
crep('        set_eq_118 = (sorted(s_ids)\n'
     '                      == thd_r118[tok]["captured_ids_full"])\n',
     '        set_eq_118 = (sorted(s_ids)\n'
     '                      == thd_r118[tok]["captured_ids_full"])\n'
     '        set_eq_119 = (sorted(s_ids)\n'
     '                      == thd_r119[tok]["captured_ids_full"])\n', 1)
crep('                    "set_equal_vs_r117": set_eq_117,\n'
     '                    "set_equal_vs_r118": set_eq_118}\n',
     '                    "set_equal_vs_r117": set_eq_117,\n'
     '                    "set_equal_vs_r118": set_eq_118,\n'
     '                    "set_equal_vs_r119": set_eq_119}\n', 1)

# ---- 6. new_legs_r119_equal dict (after the r118 dict block) ----
nl118 = ('    new_legs_r118_equal = {\n'
         '        tok: (disc[tok]["captured_ids_full"]\n'
         '              == r118_sw["sweep15_certificate_legs"][tok]\n'
         '              ["captured_ids_full"])\n'
         '        for tok in new_legs}\n')
assert src.count(nl118) == 1, "new_legs r118 block anchor missing"
src = src.replace(nl118, nl118 +
    '    new_legs_r119_equal = {\n'
    '        tok: (disc[tok]["captured_ids_full"]\n'
    '              == r119_sw["sweep15_certificate_legs"][tok]\n'
    '              ["captured_ids_full"])\n'
    '        for tok in new_legs}\n')

# ---- 7. the full-OUT new-legs block: add the r119 key ----
crep('           "new_legs_r117_set_equal": new_legs_r117_equal,\n'
     '           "new_legs_r118_set_equal": new_legs_r118_equal,\n',
     '           "new_legs_r117_set_equal": new_legs_r117_equal,\n'
     '           "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '           "new_legs_r119_set_equal": new_legs_r119_equal,\n', 1)

# ---- 8. the HEADLINE new-legs block: add the r119 key ----
crep('        "new_legs_r117_set_equal": new_legs_r117_equal,\n'
     '        "new_legs_r118_set_equal": new_legs_r118_equal,\n',
     '        "new_legs_r117_set_equal": new_legs_r117_equal,\n'
     '        "new_legs_r118_set_equal": new_legs_r118_equal,\n'
     '        "new_legs_r119_set_equal": new_legs_r119_equal,\n', 1)

# ---- 9. the HEADLINE tokenhead summary: add the r119 entry ----
# (the D75 live catch x3: the summary's LAST pair r117->r118 is the
# suffix chain; the r119 pair extends after r118 — needle re-derived
# from the parent's read bytes)
crep('                                 "set_equal_vs_r117":\n'
     '                                     v["set_equal_vs_r117"],\n'
     '                                 "set_equal_vs_r118":\n'
     '                                     v["set_equal_vs_r118"]}\n'
     '                             for k, v in thd.items()},\n',
     '                                 "set_equal_vs_r117":\n'
     '                                     v["set_equal_vs_r117"],\n'
     '                                 "set_equal_vs_r118":\n'
     '                                     v["set_equal_vs_r118"],\n'
     '                                 "set_equal_vs_r119":\n'
     '                                     v["set_equal_vs_r119"]}\n'
     '                             for k, v in thd.items()},\n', 1)

# ---- 10. comments/labels: TENTH->ELEVENTH->TWELFTH, sweep-22->23 ----
crep('the sweep-22 fire (the ELEVENTH chain',
     'the sweep-23 fire (the TWELFTH chain', 1)
crep('    # (h) SWEEP-22 CERTIFICATE captures (the ELEVENTH reading: set-equal\n'
     '    # vs all TEN prior chains)\n',
     '    # (h) SWEEP-23 CERTIFICATE captures (the TWELFTH reading: set-equal\n'
     '    # vs all ELEVEN prior chains)\n', 1)
crep('L4 search-route (sweep-22 certificate leg)',
     'L4 search-route (sweep-23 certificate leg)', 1)
crep('    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the ELEVENTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118 TEN-chain certificate)\n',
     '    # (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:\n'
     '    # the TWELFTH reading, set-equal vs the r106+r107+r109+r110+r112\n'
     '    # +r113+r115+r116+r117+r118+r119 ELEVEN-chain certificate)\n', 1)
crep('print("SWEEP-22 CRAWL COMPLETE', 'print("SWEEP-23 CRAWL COMPLETE', 1)

# ---- 11. the out-form + body prose ----
crep('"MAINTENANCE form (the ELEVENTH reading vs the "\n'
     '                    "ten-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118 certificate) "\n',
     '"MAINTENANCE form (the TWELFTH reading vs the "\n'
     '                    "eleven-chain r106+r107+r109+r110+r112+r113"\n'
     '                    "+r115+r116+r117+r118+r119 certificate) "\n', 1)
crep("the D74 rule's SIXTH ORDINARY exercise ",
     "the D74 rule's SEVENTH ORDINARY exercise ", 1)
crep('the r119 registered sweep-22 form', 'the r120 registered sweep-23 form', 1)
crep('+ the 2_epoch chain (FIFTEENTH reading)',
     '+ the 2_epoch chain (SIXTEENTH reading)', 1)
crep('"TWELFTH derivation) + the naming-era leg at BOTH "',
     '"THIRTEENTH derivation) + the naming-era leg at BOTH "', 1)

# ---- 12. the hole rider: TWELFTH -> THIRTEENTH ----
crep('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the TWELFTH independent derivation',
     '    # (i) THE HOLE-CONSENSUS RIDER \u2014 the THIRTEENTH independent derivation',
     1)
crep("re-derived on THIS run's live L1 \u2014 the TWELFTH \"\n"
     "                 \"independent derivation)",
     "re-derived on THIS run's live L1 \u2014 the THIRTEENTH \"\n"
     "                 \"independent derivation)", 1)

# ---- 13. the OUT-dict form string's run-reference ----
# (the D75 lesson x2: the docstring's copy of the form reference does not
# exist at section-13 time — the docstring is re-authored wholesale LATER
# (section 14); the parent carries exactly ONE live 'the r119 registered
# sweep-22 form' (the out-dict, line ~651), so section 11's replace made
# count 0->0-old/1-new and the post-state here is exactly 1)
n_form = src.count('the r120 registered sweep-23 form')
assert n_form == 1, (
    f"form-string post-state count {n_form} != 1 "
    "(the out-dict form only; the docstring re-author is section 14)")

# ---- 14. the docstring: re-authored wholesale (the r115 rev-2 lesson) ----
doc_start = src.find('"""')
doc_end = src.find('"""', doc_start + 3) + 3
assert doc_start == 0 and doc_end > doc_start, "docstring not found"
new_doc = '''"""watch-sweep23-r120.py — RUN 120: the cross-scale falsifier watch's
SWEEP 23 (the SEVENTEENTH maintenance read; $0) — the r120 registered
form, cloned from watch-sweep22-r119.py by the D68 registered clone rule
(the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY, never reinvented;
the disclosed diffs: sweep_n 23, maintenance_read_n 17, result files
r120-*, the tokenhead triple at the TWELFTH reading, the 2_epoch chain
SIXTEENTH reading, the hole rider's THIRTEENTH derivation, the naming-era
leg at BOTH faces, the certificate chains' ELEVEN-chain form — the r119
capture rides the prior-reading side) AND the D75 counted-replace
discipline (every transform asserted at its expected count).

D74 ORDINARY EXERCISE (seventh): this run OWNS this module's name (written
by the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time — this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this run).

THE EM-DASH DISCIPLINE (the r120 subfamily's registered form): every
counted replace re-emits U+2014 where the parent carried U+2014; the
prefire gate's leg-11 census compares totals, expected delta 0.

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl pagination
is the LINEAGE'S OWN (watch-sweep22-r119.py <- watch-sweep21-r118.py <-
watch-sweep20-r117.py <- watch-sweep19-r116.py <- watch-sweep18-r115.py <-
the r110 Link-header form), copied byte-exactly — this clone does NOT use
"&page=N" pagination; the r110 draft defect (its own first draft invented
pagination and read L1 1,000 vs the 5,136 certificate) is registered D68,
and the rule for every future sweep = pagination byte-derived from the
lineage module, never reinvented.

THE SEVENTEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead TWELFTH reading 1/1/1 set-equal vs the ELEVEN chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115 + r116 + r117
        + r118 + r119).
  (iv)  2_epoch SIXTEENTH reading chain-equal (ELEVEN chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider THIRTEENTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
src = src[:doc_start] + new_doc + src[doc_end:]

with open(DST, "w", encoding="utf-8") as f:
    f.write(src)

# ==== post-state needle verification (D75 half 2) ====
checks = {
    'token r120': ('"run": 120', 1),
    'sweep_n 23': ('"sweep_n": 23', 1),
    'maint 17': ('"maintenance_read_n": 17', 1),
    'r119 chain load': ('r119_sw = json.load', 1),
    'r119 watch file': ('r119-watch-sweep22.json', 1),
    'epoch_r119': ('    epoch_r119 = r119_sw["sweep15_certificate_legs"]["2_epoch"][', 1),
    'epoch seteq r119': ('    epoch_set_equal_r119 = (disc["2_epoch"]["captured_ids_full"]', 1),
    'epoch chain conjunct': ('                         and epoch_set_equal_r119)', 1),
    'thd_r119': ('    thd_r119 = r119_sw["tokenhead_direct"]', 1),
    'set_eq_119 once': ('        set_eq_119 = (sorted(s_ids)', 1),
    'live-dict r119 once': ('                    "set_equal_vs_r119": set_eq_119}', 1),
    'holds conjunct r119': ('        and thd[t]["set_equal_vs_r119"]', 1),
    'summary r119': ('                                 "set_equal_vs_r119":\n                                     v["set_equal_vs_r119"]}', 1),
    'new_legs_r119_equal': ('    new_legs_r119_equal = {', 1),
    'full-out r119 key': ('           "new_legs_r119_set_equal": new_legs_r119_equal,', 1),
    'headline r119 key': ('\n        "new_legs_r119_set_equal": new_legs_r119_equal,', 1),
    'comment (a) TWELFTH': ('the sweep-23 fire (the TWELFTH chain', 1),
    'comment (h)': ('    # (h) SWEEP-23 CERTIFICATE captures (the TWELFTH reading: set-equal', 1),
    'disc layer label': ('(sweep-23 certificate leg)', 1),
    'comment (k)': ('+r113+r115+r116+r117+r118+r119 ELEVEN-chain certificate)', 1),
    'print SWEEP-23': ('print("SWEEP-23 CRAWL COMPLETE', 1),
    'print SWEEP-22 GONE': ('SWEEP-22 CRAWL', 0),
    'out-form TWELFTH': ('(the TWELFTH reading vs the "', 1),
    'eleven-chain cert': ('"eleven-chain r106+r107+r109+r110+r112+r113"', 1),
    'D74 SEVENTH out': ("the D74 rule's SEVENTH ORDINARY exercise", 1),
    'D74 SIXTH GONE': ("the D74 rule's SIXTH ORDINARY exercise", 0),
    'form r120 x2': ('the r120 registered\nform,', 1),
    'form r120 inline x1': ('           "form": ("the r120 registered sweep-23 form: the maintenance "', 1),
    'docstring r120 wrapped': ('SWEEP 23 (the SEVENTEENTH maintenance read; $0) \u2014 the r120 registered', 1),
    'docstring D75': ('the D75 counted-replace', 1),
    '2_epoch SIXTEENTH out': ('+ the 2_epoch chain (SIXTEENTH reading)', 1),
    'THIRTEENTH out': ('"THIRTEENTH derivation) + the naming-era leg at BOTH "', 1),
    'hole comment THIRTEENTH': ('    # (i) THE HOLE-CONSENSUS RIDER \u2014 the THIRTEENTH independent derivation', 1),
    'hole layer THIRTEENTH': ("re-derived on THIS run's live L1 \u2014 the THIRTEENTH \"", 1),
    'docstring SEVENTEENTH': ('SWEEP 23 (the SEVENTEENTH maintenance read; $0)', 1),
    'docstring TWELFTH chains': ('tokenhead TWELFTH reading 1/1/1 set-equal vs the ELEVEN chains', 1),
    'docstring SIXTEENTH': ('2_epoch SIXTEENTH reading chain-equal (ELEVEN chains)', 1),
    'docstring THIRTEENTH': ('hole rider THIRTEENTH derivation (30/9/21/0/0)', 1),
    'docstring D74': ('D74 ORDINARY EXERCISE (seventh)', 1),
    'docstring clone-source x2': ('watch-sweep22-r119.py', 2),
    'crawl needle': ('def _crawl(base, max_pages=10):', 1),
    'pagination needle': ('link.split("<")[1].split(">")[0]', 1),
    'page-N only in D68 warning': ('&page=N', 1),
    'no r119 headline': ('"r119-headline.json"', 0),
    'no r118 chain key GONE': ('new_legs_r118_set_equal": new_legs_r118_equal,', 2),
    'r120 headline name': ('"r120-headline.json"', 1),
    'emdash count 11': ('\u2014', 11),
}
missing = []
for k, (needle, exp) in checks.items():
    n = src.count(needle)
    flag = "OK " if n == exp else "BAD"
    if n != exp:
        missing.append((k, n, exp))
    print(f"{flag} {k}: {n} (expect {exp})")

for nm in ('r120-watch-sweep23.json', 'r120-headline.json'):
    n = src.count(nm)
    print(f"{'OK ' if n >= 1 else 'BAD'} out-name {nm}: {n}")

print(f"\ncounted replaces fired: {n_repl}")
if missing:
    raise SystemExit(f"POST-NEEDLES RED: {missing}")

import py_compile
py_compile.compile(DST, doraise=True)
print("PY_COMPILE OK -> watch-sweep23-r120.py")