"""clone-sweep19-r116.py — RUN 116: authors watch-sweep19-r116.py by name,
cloned from watch-sweep18-r115.py per the D68 registered clone rule (the
_crawl pagination copied byte-exactly, never reinvented) and the D74
anti-misfire rule's clone-source convention (the module is named for its
AUTHORING run; sweep-19 is authored r116, to fire on this same run).

The clone transforms (each disclosed, the sweep-16-r111 precedent applies:
the registration text RE-AUTHORS, only the pagination mechanism byte-freezes):
  - sweep_n 18 -> 19; maintenance_read_n 12 -> 13
  - result files r115-* -> r116-*
  - the tokenhead triple at the EIGHTH reading, set-equal vs SEVEN chains
    (r106+r107+r109+r110+r112+r113+r115)
  - the 2_epoch chain TWELFTH reading (SEVEN chains; the r115 record
    joins at its OWN register: results/r115-watch-sweep18.json's
    sweep15_certificate_legs key)
  - the new-legs set-equal legs gain the SAME seventh member
  - the hole rider's NINTH derivation
  - docstring re-authored for the sweep-19 form (the r115 rev-2 lesson:
    the parent's docstring header is NOT byte-preserved)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep18-r115.py")
DST = os.path.join(HERE, "watch-sweep19-r116.py")

with open(SRC) as f:
    src = f.read()

# ---- the pagination mechanism: verify the _crawl block byte-presence ----
crawl_start = src.find("def _crawl(base, max_pages=10):")
crawl_end = src.find("def _fold_cs", crawl_start)
assert crawl_start > 0 and crawl_end > crawl_start, "crawl block not found"
crawl_block = src[crawl_start:crawl_end]
assert 'link.split("<")[1].split(">")[0]' in crawl_block, \
    "pagination mechanism needle missing — ABORT"
assert "'rel=\"next\"'" in crawl_block, "Link-header needle missing — ABORT"

out = src

# ---- docstring: re-authored (the r115 rev-2 lesson — never byte-freeze it) ----
doc_start = out.find('"""')
doc_end = out.find('"""', doc_start + 3) + 3
new_doc = '''"""watch-sweep19-r116.py — RUN 116: the cross-scale falsifier watch's
SWEEP 19 (the THIRTEENTH maintenance read; $0) — the r115 registered form
EXECUTED, cloned from watch-sweep18-r115.py by the D68 registered
clone rule (the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY,
never reinvented; the disclosed diffs: sweep_n 19, maintenance_read_n
13, result files r116-*, the tokenhead triple at the EIGHTH reading,
the 2_epoch chain TWELFTH reading, the hole rider's NINTH derivation,
the naming-era leg at BOTH faces, the certificate chains' SEVEN-chain
form — the r115 capture rides the prior-reading side).

D74 ORDINARY EXERCISE (third): this run OWNS this module's name
(written by
the owning lane BEFORE any execution; the run-100 pre-registration
rule applies at INTENT time — this file's own docstring is the
registration; the fire below is the ONLY execution of THIS name this
run).

CLONE COMPLIANCE (the D68 registered rule applied): the _crawl
pagination is the LINEAGE'S OWN (watch-sweep18-r115.py ←
watch-sweep17-r113.py ← the r110 Link-header form), copied
byte-exactly — this clone does NOT use "&page=N" pagination; the r110
draft defect (its own first draft invented pagination and read L1
1,000 vs the 5,136 certificate) is registered D68, and the rule for
every future sweep = pagination byte-derived from the lineage module,
never reinvented.

THE THIRTEENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead EIGHTH reading 1/1/1 set-equal vs the SEVEN chains
        (r106 + r107 + r109 + r110 + r112 + r113 + r115).
  (iv)  2_epoch TWELFTH reading chain-equal (SEVEN chains).
  (v)   naming-era leg BOTH faces.
  (vi)  hole rider NINTH derivation (30/9/21/0/0).
  (vii) LIVE captures persisted FULL (the D39 rule).
"""'''
out = out[:doc_start] + new_doc + out[doc_end:]

# ---- counters ----
out = out.replace('"sweep_n": 18,', '"sweep_n": 19,')
out = out.replace('"maintenance_read_n": 12,', '"maintenance_read_n": 13,')
out = out.replace('sweep_n 18, maintenance_read_n\n12', 'sweep_n 19, maintenance_read_n\n13')

# ---- result filenames ----
out = out.replace('r115-watch-sweep18.json', 'r116-watch-sweep19.json')
out = out.replace('r115-headline.json', 'r116-headline.json')

# ---- the record keys inside the out dict ----
out = out.replace('"sweep15_certificate_legs": disc,', '"sweep15_certificate_legs": disc,')  # key form stays (lineage register)
# the prereg string token
out = out.replace('"sweep15_token_certificate"', '"sweep15_token_certificate"')  # no-op, keep lineage key names

# ---- the r115 record joins the chains ----
r115_load = ('''    r115_sw = json.load(open(os.path.join(RESULTS,
                                          "r115-watch-sweep18.json")))
''')
anchor = '    r113_sw = json.load(open(os.path.join(RESULTS,\n                                          "r113-watch-sweep17.json")))\n'
assert anchor in out, "r113 load anchor missing"
out = out.replace(anchor, anchor + r115_load, 1)

# epoch chain: r115's own register key
epoch_anchor = ('    epoch_r113 = r113_sw["sweep15_certificate_legs"]["2_epoch"][\n'
                '        "captured_ids_full"]\n')
assert epoch_anchor in out, "epoch r113 anchor missing"
out = out.replace(epoch_anchor,
                  epoch_anchor
                  + '    epoch_r115 = r115_sw["sweep15_certificate_legs"]["2_epoch"][\n'
                  '        "captured_ids_full"]\n', 1)

epoch_set_anchor = ('    epoch_set_equal_r113 = (disc["2_epoch"]["captured_ids_full"]\n'
                    '                            == epoch_r113)\n')
assert epoch_set_anchor in out, "epoch set-equal r113 anchor missing"
out = out.replace(epoch_set_anchor,
                  epoch_set_anchor
                  + '    epoch_set_equal_r115 = (disc["2_epoch"]["captured_ids_full"]\n'
                  '                            == epoch_r115)\n', 1)

epoch_chain_anchor = ('                         and epoch_set_equal_r113)\n')
assert epoch_chain_anchor in out, "epoch chain anchor missing"
out = out.replace(epoch_chain_anchor,
                  '                         and epoch_set_equal_r113\n'
                  '                         and epoch_set_equal_r115)\n', 1)

# tokenhead: the r115 record join
thd_anchor = ('    thd_r113 = r113_sw["tokenhead_direct"]\n')
assert thd_anchor in out, "thd r113 anchor missing"
out = out.replace(thd_anchor,
                  thd_anchor
                  + '    thd_r115 = r115_sw["tokenhead_direct"]\n', 1)

seteq_anchor = ('        set_eq_113 = (sorted(s_ids)\n'
                '                      == thd_r113[tok]["captured_ids_full"])\n')
assert seteq_anchor in out, "thd set-equal r113 anchor missing"
out = out.replace(seteq_anchor,
                  seteq_anchor
                  + '        set_eq_115 = (sorted(s_ids)\n'
                  '                      == thd_r115[tok]["captured_ids_full"])\n', 1)

out = out.replace('"set_equal_vs_r113": set_eq_113}',
                  '"set_equal_vs_r113": set_eq_113,\n'
                  '                    "set_equal_vs_r115": set_eq_115}')
out = out.replace('''    thd_certificate_holds = all(
        thd[t]["set_equal_vs_r106"] and thd[t]["set_equal_vs_r107"]
        and thd[t]["set_equal_vs_r109"] and thd[t]["set_equal_vs_r110"]
        and thd[t]["set_equal_vs_r112"] and thd[t]["set_equal_vs_r113"]
        for t in TOKENHEAD_DIRECT)''',
                  '''    thd_certificate_holds = all(
        thd[t]["set_equal_vs_r106"] and thd[t]["set_equal_vs_r107"]
        and thd[t]["set_equal_vs_r109"] and thd[t]["set_equal_vs_r110"]
        and thd[t]["set_equal_vs_r112"] and thd[t]["set_equal_vs_r113"]
        and thd[t]["set_equal_vs_r115"]
        for t in TOKENHEAD_DIRECT)''')

# new_legs equal legs gain r115
nl_anchor = '''    new_legs_r113_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r113_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
'''
assert nl_anchor in out, "new_legs r113 anchor missing"
out = out.replace(nl_anchor, nl_anchor + '''    new_legs_r115_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r115_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
''', 1)

out = out.replace('"new_legs_r113_set_equal": new_legs_r113_equal,',
                  '"new_legs_r113_set_equal": new_legs_r113_equal,\n'
                  '           "new_legs_r115_set_equal": new_legs_r115_equal,')
out = out.replace('''        "new_legs_r113_set_equal": new_legs_r113_equal,
''',
                  '''        "new_legs_r113_set_equal": new_legs_r113_equal,
        "new_legs_r115_set_equal": new_legs_r115_equal,
''')
out = out.replace('''                                "set_equal_vs_r113":
                                    v["set_equal_vs_r113"]}
                            for k, v in thd.items()},''',
                  '''                                "set_equal_vs_r113":
                                    v["set_equal_vs_r113"],
                                 "set_equal_vs_r115":
                                     v["set_equal_vs_r115"]}
                            for k, v in thd.items()},''')

# hole rider: EIGHTH -> NINTH
out = out.replace('re-derived on THIS run\'s live L1 — the EIGHTH "\n                 "independent derivation)',
                  're-derived on THIS run\'s live L1 — the NINTH "\n                 "independent derivation)')
out = out.replace('the hole rider\'s EIGHTH derivation', "the hole rider's NINTH derivation")
out = out.replace('hole rider EIGHTH derivation (30/9/21/0/0)', 'hole rider NINTH derivation (30/9/21/0/0)')

# readings: SEVENTH/ELEVENTH -> EIGHTH/TWELFTH in the descriptive strings
out = out.replace('the tokenhead triple at the SEVENTH reading', 'the tokenhead triple at the EIGHTH reading')
out = out.replace('(the SEVENTH reading vs the "\n                    "six-chain r106+r107+r109+r110+r112+r113 certificate)',
                  '(the EIGHTH reading vs the "\n                    "seven-chain r106+r107+r109+r110+r112+r113\n                    "+r115 certificate)')
out = out.replace('the 2_epoch chain (ELEVENTH reading)', 'the 2_epoch chain (TWELFTH reading)')
out = out.replace('the 2_epoch chain ELEVENTH reading', 'the 2_epoch chain TWELFTH reading')
out = out.replace('tokenhead SEVENTH reading', 'tokenhead EIGHTH reading')
out = out.replace('2_epoch ELEVENTH reading', '2_epoch TWELFTH reading')
out = out.replace('SIX chains', 'SEVEN chains')
out = out.replace('the SIX chains', 'the SEVEN chains')
out = out.replace('r110+r112+r113).', 'r110+r112+r113+r115).')
out = out.replace('r106+r107+r109+r110+r112+r13', 'r106+r107+r109+r110+r112+r13')  # no-op guard
out = out.replace('the r113 capture rides the prior-reading side',
                  'the r115 capture rides the prior-reading side')
out = out.replace('the r113 registered form', 'the r115 registered form')
out = out.replace('(the sweep-18 fire (the SEVENTH chain\n    # member: the r113 capture set now rides as a PRIOR READING)',
                  '(the sweep-19 fire (the EIGHTH chain\n    # member: the r115 capture set now rides as a PRIOR READING)')

# out-dict form string
out = out.replace('"the r113 registered sweep-18 form', '"the r115 registered sweep-19 form')
out = out.replace('"maintenance legs + the tokenhead triple at its CERTIFICATE-"',
                  '"maintenance legs + the tokenhead triple at its CERTIFICATE-"')

# run token
out = out.replace('"run": 115,', '"run": 116,')

with open(DST, "w") as f:
    f.write(out)

# verify the structural needles landed
checks = {
    'token r116': '"run": 116' in out,
    'sweep_n 19': '"sweep_n": 19' in out,
    'r115 chain load': 'r115_sw = json.load' in out,
    'epoch r115': 'epoch_r115' in out,
    'thd r115': 'thd_r115' in out,
    'set_eq_115': 'set_eq_115' in out,
    'thd cert 7': ('thd[t]["set_equal_vs_r115"]\n        for t in TOKENHEAD_DIRECT)' in out),
    'r116 outputs': 'r116-watch-sweep19.json' in out and 'r116-headline.json' in out,
    'pagination intact': 'link.split("<")[1].split(">")[0]' in out,
    'clone source named': 'watch-sweep18-r115.py' in out,
}
import json as _json
print(_json.dumps(checks, indent=1))
assert all(checks.values()), "clone verification FAILED"
print("CLONE OK ->", DST)