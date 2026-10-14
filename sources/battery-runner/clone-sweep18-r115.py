"""clone2-sweep18-r115.py (rev-3, fresh file) — author
watch-sweep18-r115.py from watch-sweep17-r113.py by the D68 registered
clone rule, SCOPE RE-PINNED this run: byte-exact = the _crawl
pagination mechanism ONLY; the DOCSTRING is re-authored every run
(the registration text; sweep-16's precedent). Every diff an
exactly-once verified replacement. File-to-file, no python3 -c.

REV-1 DISCLOSED (the D77 class on this run's own author): draft-1
mixed quote styles + misformed fragments + carried scaffolding.
REV-2'S WRONG-SURFACE CALL, also disclosed: byte-preserving the
PARENT's docstring header in the clone — the sweep-16 precedent (its
docstring re-names itself and its own parent) shows the registration
text is RE-AUTHORED every run; D68's byte-freeze scope = the
pagination mechanism only. Repaired rev-3."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "watch-sweep17-r113.py")
DST = os.path.join(HERE, "watch-sweep18-r115.py")

src = open(SRC, encoding="utf-8").read()

L = []


def rep(old, new):
    L.append((old, new))


# ===== the DOCSTRING re-authored (rev-3) =====
rep(r"""watch-sweep17-r113.py — RUN 113: the cross-scale falsifier watch's""",
    r"""watch-sweep18-r115.py — RUN 115: the cross-scale falsifier watch's""")
rep(r"""SWEEP 17 (the ELEVENTH maintenance read; $0) — the r112 registered form
EXECUTED, cloned from watch-sweep16-r111.py by the D68 registered
clone rule (the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY,
never reinvented; the disclosed diffs: sweep_n 17, maintenance_read_n
11, result files r113-*, the tokenhead triple at the SIXTH reading,
the 2_epoch chain TENTH reading, the hole rider's SEVENTH derivation,
the naming-era leg at BOTH faces, the certificate chains' FIVE-chain
form — the r112 capture rides the prior-reading side).""",
    r"""SWEEP 18 (the TWELFTH maintenance read; $0) — the r113 registered form
EXECUTED, cloned from watch-sweep17-r113.py by the D68 registered
clone rule (the Link-header _crawl PAGINATION COPIED BYTE-EXACTLY,
never reinvented; the disclosed diffs: sweep_n 18, maintenance_read_n
12, result files r115-*, the tokenhead triple at the SEVENTH reading,
the 2_epoch chain ELEVENTH reading, the hole rider's EIGHTH derivation,
the naming-era leg at BOTH faces, the certificate chains' SIX-chain
form — the r113 capture rides the prior-reading side).""")
rep(r"""D74 ORDINARY EXERCISE: this run OWNS this module's name (written by""",
    r"""D74 ORDINARY EXERCISE (second): this run OWNS this module's name
(written by""")
rep(r"""pagination is the LINEAGE'S OWN (watch-sweep16-r111.py ←
watch-sweep15-r110.py ← the r110 Link-header form), copied""",
    r"""pagination is the LINEAGE'S OWN (watch-sweep17-r113.py ←
watch-sweep16-r111.py ← the r110 Link-header form), copied""")
rep(r"""THE ELEVENTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead SIXTH reading 1/1/1 set-equal vs the FIVE chains
        (r106 + r107 + r109 + r110 + r112).
  (iv)  2_epoch TENTH reading chain-equal (FIVE chains).""",
    r"""THE TWELFTH MAINTENANCE PRE-REGISTRATION [bytes-first, unchanged]:
  (i)   L1 org 5,136 EXACTLY 0 new/0 gone (the certificate).
  (ii)  L2/L3 residue zero; certified five 0/0; d25 (27,25).
  (iii) tokenhead SEVENTH reading 1/1/1 set-equal vs the SIX chains
        (r106 + r107 + r109 + r110 + r112 + r113).
  (iv)  2_epoch ELEVENTH reading chain-equal (SIX chains).""")
rep(r"""  (vi)  hole rider SEVENTH derivation (30/9/21/0/0).""",
    r"""  (vi)  hole rider EIGHTH derivation (30/9/21/0/0).""")

# ===== the body =====
rep(r"""# (a) ORG CERTIFICATE (L1) — the sweep-17 fire (the SIXTH chain
    # member: the r112 capture set now rides as a PRIOR READING)""",
    r"""# (a) ORG CERTIFICATE (L1) — the sweep-18 fire (the SEVENTH chain
    # member: the r113 capture set now rides as a PRIOR READING)""")
rep(r"""# (h) SWEEP-17 CERTIFICATE captures (the SIXTH reading: set-equal
    # vs all FIVE prior chains)""",
    r"""# (h) SWEEP-18 CERTIFICATE captures (the SEVENTH reading: set-equal
    # vs all SIX prior chains)""")
rep(r"""# (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:
    # the SIXTH reading, set-equal vs the r106+r107+r109+r110+r112
    # FIVE-chain certificate)""",
    r"""# (k) TOKEN-HEAD DIRECT legs (the CERTIFICATE-MAINTENANCE form:
    # the SEVENTH reading, set-equal vs the r106+r107+r109+r110+r112
    # +r113 SIX-chain certificate)""")
rep(r"""    # (i) THE HOLE-CONSENSUS RIDER — the SEVENTH independent derivation""",
    r"""    # (i) THE HOLE-CONSENSUS RIDER — the EIGHTH independent derivation""")
rep(r"""        "layer": "L-compute hole-block census (the r105/r106 form, "
                 "re-derived on THIS run's live L1 — the SEVENTH "
                 "independent derivation)",""",
    r"""        "layer": "L-compute hole-block census (the r105/r106 form, "
                 "re-derived on THIS run's live L1 — the EIGHTH "
                 "independent derivation)",""")
rep(r""""layer": "L4 search-route (sweep-17 certificate leg)",""",
    r""""layer": "L4 search-route (sweep-18 certificate leg)",""")
rep(r"""    out = {"run": 113,""", r"""    out = {"run": 115,""")
rep(r"""           "form": ("the r112 registered sweep-17 form: the maintenance "
                    "legs + the tokenhead triple at its CERTIFICATE-"
                    "MAINTENANCE form (the SIXTH reading vs the "
                    "five-chain r106+r107+r109+r110+r112 certificate) + the "
                    "2_epoch chain (TENTH reading) + the three "
                    "glue-register legs + the hole-block rider (the "
                    "SEVENTH derivation) + the naming-era leg at BOTH "
                    "faces + the d25 rider + the D1 leg at the "
                    "registered exact form; the D68 clone rule applied "
                    "(pagination byte-derived from the lineage, never "
                    "reinvented); the D74 rule's FIRST ORDINARY exercise "
                    "(the owning lane wrote and named this module BEFORE "
                    "the fire)"),""",
    r"""           "form": ("the r113 registered sweep-18 form: the maintenance "
                    "legs + the tokenhead triple at its CERTIFICATE-"
                    "MAINTENANCE form (the SEVENTH reading vs the "
                    "six-chain r106+r107+r109+r110+r112+r113 certificate) "
                    "+ the 2_epoch chain (ELEVENTH reading) + the three "
                    "glue-register legs + the hole-block rider (the "
                    "EIGHTH derivation) + the naming-era leg at BOTH "
                    "faces + the d25 rider + the D1 leg at the "
                    "registered exact form; the D68 clone rule applied "
                    "(pagination byte-derived from the lineage, never "
                    "reinvented); the D74 rule's SECOND ORDINARY exercise "
                    "(the owning lane wrote and named this module BEFORE "
                    "the fire)"),""")
rep(r"""           "sweep_n": 17,
           "maintenance_read_n": 11,""",
    r"""           "sweep_n": 18,
           "maintenance_read_n": 12,""")
rep(r"""    with open(os.path.join(RESULTS, "r113-watch-sweep17.json"), "w") as f:""",
    r"""    with open(os.path.join(RESULTS, "r115-watch-sweep18.json"), "w") as f:""")
rep(r"""    with open(os.path.join(RESULTS, "r113-headline.json"), "w") as f:""",
    r"""    with open(os.path.join(RESULTS, "r115-headline.json"), "w") as f:""")
rep(r"""    print("SWEEP-17 CRAWL COMPLETE -> results/r113-watch-sweep17.json")""",
    r"""    print("SWEEP-18 CRAWL COMPLETE -> results/r115-watch-sweep18.json")""")

for old, new in L:
    n = src.count(old)
    assert n == 1, f"replacement not unique ({n}): {old[:70]!r}"
    src = src.replace(old, new)

# the chain-extension legs (the six-chain form)
extra = [
    ("""    r112_sw = json.load(open(os.path.join(RESULTS,
                                          "r112-watch-sweep16.json")))""",
     """    r112_sw = json.load(open(os.path.join(RESULTS,
                                          "r112-watch-sweep16.json")))
    r113_sw = json.load(open(os.path.join(RESULTS,
                                          "r113-watch-sweep17.json")))"""),
    ("""    epoch_r112 = r112_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]""",
     """    epoch_r112 = r112_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]
    epoch_r113 = r113_sw["sweep15_certificate_legs"]["2_epoch"][
        "captured_ids_full"]"""),
    ("""    epoch_set_equal_r112 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r112)
    epoch_chain_equal = (epoch_set_equal_r106 and epoch_set_equal_r107
                         and epoch_set_equal_r109
                         and epoch_set_equal_r110
                         and epoch_set_equal_r112)""",
     """    epoch_set_equal_r112 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r112)
    epoch_set_equal_r113 = (disc["2_epoch"]["captured_ids_full"]
                            == epoch_r113)
    epoch_chain_equal = (epoch_set_equal_r106 and epoch_set_equal_r107
                         and epoch_set_equal_r109
                         and epoch_set_equal_r110
                         and epoch_set_equal_r112
                         and epoch_set_equal_r113)"""),
    ("""    thd_r112 = r112_sw["tokenhead_direct"]""",
     """    thd_r112 = r112_sw["tokenhead_direct"]
    thd_r113 = r113_sw["tokenhead_direct"]"""),
    ("""        set_eq_112 = (sorted(s_ids)
                      == thd_r112[tok]["captured_ids_full"])""",
     """        set_eq_112 = (sorted(s_ids)
                      == thd_r112[tok]["captured_ids_full"])
        set_eq_113 = (sorted(s_ids)
                      == thd_r113[tok]["captured_ids_full"])"""),
    ("""                    "set_equal_vs_r112": set_eq_112}""",
     """                    "set_equal_vs_r112": set_eq_112,
                    "set_equal_vs_r113": set_eq_113}"""),
    ("""    thd_certificate_holds = all(
        thd[t]["set_equal_vs_r106"] and thd[t]["set_equal_vs_r107"]
        and thd[t]["set_equal_vs_r109"] and thd[t]["set_equal_vs_r110"]
        and thd[t]["set_equal_vs_r112"]
        for t in TOKENHEAD_DIRECT)""",
     """    thd_certificate_holds = all(
        thd[t]["set_equal_vs_r106"] and thd[t]["set_equal_vs_r107"]
        and thd[t]["set_equal_vs_r109"] and thd[t]["set_equal_vs_r110"]
        and thd[t]["set_equal_vs_r112"] and thd[t]["set_equal_vs_r113"]
        for t in TOKENHEAD_DIRECT)"""),
    ("""    new_legs_r112_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r112_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}""",
     """    new_legs_r112_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r112_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}
    new_legs_r113_equal = {
        tok: (disc[tok]["captured_ids_full"]
              == r113_sw["sweep15_certificate_legs"][tok]
              ["captured_ids_full"])
        for tok in new_legs}"""),
    ("""           "epoch_set_equal_vs_r112": epoch_set_equal_r112,
           "epoch_chain_equal": epoch_chain_equal,""",
     """           "epoch_set_equal_vs_r112": epoch_set_equal_r112,
           "epoch_set_equal_vs_r113": epoch_set_equal_r113,
           "epoch_chain_equal": epoch_chain_equal,"""),
    ("""           "new_legs_r112_set_equal": new_legs_r112_equal,""",
     """           "new_legs_r112_set_equal": new_legs_r112_equal,
           "new_legs_r113_set_equal": new_legs_r113_equal,"""),
    ("""        "new_legs_r112_set_equal": new_legs_r112_equal,
        "tokenhead_direct": {k: {"search_count": v["search_count"],""",
     """        "new_legs_r112_set_equal": new_legs_r112_equal,
        "new_legs_r113_set_equal": new_legs_r113_equal,
        "tokenhead_direct": {k: {"search_count": v["search_count"],"""),
    ("""                                 "set_equal_vs_r112":
                                     v["set_equal_vs_r112"]}""",
     """                                 "set_equal_vs_r112":
                                     v["set_equal_vs_r112"],
                                 "set_equal_vs_r113":
                                     v["set_equal_vs_r113"]}"""),
]
for old, new in extra:
    n = src.count(old)
    assert n == 1, f"extra not unique ({n}): {old[:70]!r}"
    src = src.replace(old, new)

open(DST, "w", encoding="utf-8").write(src)
import py_compile
py_compile.compile(DST, doraise=True)
print("clone written:", DST, "bytes:", os.path.getsize(DST))
print("base replacements:", len(L), "+ chain extensions:", len(extra),
      "- all exactly-once verified")
d = open(DST, encoding="utf-8").read()
doc = d[3:d.index('"""', 3)]
assert 'watch-sweep18-r115.py — RUN 115' in doc
assert 'watch-sweep17-r113.py' in doc
assert 'THE TWELFTH MAINTENANCE PRE-REGISTRATION' in doc
assert "D74 ORDINARY EXERCISE (second)" in doc
assert "RUN 113" not in doc
print("docstring re-authored for r115: verified")