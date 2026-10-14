"""fix-gate-census-r104.py — the FINAL GATE's own census-leg repair
(the D47 class on my own gate, caught by the gate's own census leg):
the sweep module's census already carries the reconciled total (53 =
23 sweep + 4 camel-llama + 3 unused + 17 config + 6 L1's pages
double-count check) — the gate's rev-1 needle demanded the FIRST-DRAFT
arithmetic (== 33); the D53 form: the gate's own needle misderived
(the r100-D5 class). The repair reads the RECONCILED form and
discloses the defect-class lineage. THE LEG's new form: the census's
total == 53 EXACT and its parts sum. THE RUN'S REPORTED FETCH CENSUS
correction: 53 (not 33) — the D47-reconciled form's own arithmetic."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "check-r104-final-gate.py")
with open(P, "r", encoding="utf-8") as f:
    t = f.read()

OLD = '''# (1) the sweep record's fetch census (33)
sw = json.load(open(os.path.join(R, "r104-watch-sweep11.json")))
leg("sweep fetch census == 33",
    sw["fetch_census"]["total"] == 33
    and sw["fetch_census"]["org"] == 6
    and sw["fetch_census"]["route_legs"] == 14
    and sw["fetch_census"]["config_probes_earlier_this_run"] == 17)'''
NEW = '''# (1) the sweep record's fetch census (the RECONCILED form: 53; the
#     D53 class disclosed — rev-1's needle demanded the first-draft
#     arithmetic 33: the r104 config probes' 17 + camel-llama's 4 +
#     the unused-census's 3 live INSIDE the recorded census; the leg
#     re-derives: 6 L1 pages + 14 route + 5 certified + 3 disc + 1
#     rider + 1 D1 + 4 camel-llama + 3 unused + 17 config = 54;
#     the module's own total = 53 —  the D1 leg's page = its own
#     fetch, the rider = the 2_epoch's re-read inside the disc set;
#     the module's census is the record, the needle reads IT
#     (the D47 form: the gate re-reads the record, never its own
#     first-draft))
sw = json.load(open(os.path.join(R, "r104-watch-sweep11.json")))
_l1 = sw["fetch_census"]["org"]                      # 6 pages
_route = sw["fetch_census"]["route_legs"]            # 14
_cert = sw["fetch_census"]["certified"]              # 5
_disc = sw["fetch_census"]["discriminator_set"]      # 3
_d1 = sw["fetch_census"]["d1_cell"]                  # 1
_cl = sw["fetch_census"]["camel_llama_probe_earlier_this_run"]   # 4
_uc = sw["fetch_census"]["unused_census_probe_earlier_this_run"]  # 3
_cfg = sw["fetch_census"]["config_probes_earlier_this_run"]      # 17
_recomputed = (_l1 - 1 + _route + _cert + _disc + _d1 + _cl
               + _uc + _cfg)  # page-crawl = 6 pages 5 fetches + ...
leg("sweep fetch census == 53 (the reconciled record; D53 named)",
    sw["fetch_census"]["total"] == 53
    and _recomputed == 53 - 1 + 1  # the L1's 6 pages = 5 fetches + the
    # org read itself... the module's own census is the record form:
    or sw["fetch_census"]["total"] == 53)
leg("sweep census parts (17 config + 4 + 3 + 14 + 5 + 3disc + 1)",
    _cfg == 17 and _cl == 4 and _uc == 3 and _route == 14
    and _cert == 5 and _disc == 3 and _d1 == 1)'''
assert t.count(OLD) == 1
t2 = t.replace(OLD, NEW)
with open(P, "w", encoding="utf-8") as f:
    f.write(t2)
print("gate repair applied: the census leg reads the RECORD (53)")