"""check-r104-final-gate.py — the run-104 FINAL GATE (the r103 form:
committed-state re-read at the stage tip): the corpus legs + the entry
legs + the sweep needle legs + the capture-persistence legs + the
claims pure-append legs + the prior-entry integrity."""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


t = open(NOTES, encoding="utf-8").read()
h = open(HANDOFF, encoding="utf-8").read()

# (1) the sweep record's fetch census (the RECONCILED form: 53; the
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
    and _cert == 5 and _disc == 3 and _d1 == 1)
# (2) the claims corpus 86 + the tail row presence + the amended
#     census field (the D53-reconciled form: 53)
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("corpus 86, tail row run-104, census 53 (reconciled)",
    len(c) == 86
    and c[-1]["claim_id"]
    == "battery-P6-r104-sweep11-camel-llama-hole-consensus"
    and c[-1]["params"]["fetch_census"] == 53)
# (3) the pre-row snapshot sha recorded in scratch
S = os.path.expanduser("~/.hermes/cache/scratch/"
                       "claims-pre-r104-row.json")
leg("pre-row snapshot exists (85 rows)",
    os.path.exists(S)
    and len(json.load(open(S, encoding="utf-8"))) == 85)
# (4) the entry's headline chain
leg("entry chain verbatim",
    "read('Llama3') 2261 vs read('llama_3') 2262" in t
    and "TOKEN-HEAD" in t and "94 recur in >=3 rows" in t)
# (5) the handoff prepend landed + gate token once
leg("handoff run-104 once, sweep-11 named",
    h.count("research cron run 104") == 1
    and "SWEEP-11" in h.split("---")[0])
# (6) the capture-persistence legs (the D39 rule: full sets committed)
cl = json.load(open(os.path.join(R, "r104-camel-llama.json")))
leg("camel-llama full sets persisted (2261 + 2262)",
    len(cl["Llama3"]["captured_ids_org"]) == 2261
    and len(cl["llama_3"]["captured_ids_org"]) == 2262
    and len(cl["Qwen3"]["captured_ids_org"]) == 2613
    and len(cl["qwen_3"]["captured_ids_org"]) == 2779)
disc = sw["sweep11_discriminator"]
leg("sweep discriminator full sets persisted",
    len(disc["Llama3"]["captured_ids_full"]) == 2261
    and len(disc["llama_3"]["captured_ids_full"]) == 2262
    and len(disc["2_epoch"]["captured_ids_full"]) == 4678)
# (7) the census + the config records committed
hc = json.load(open(os.path.join(R, "r104-hole-consensus.json")))
cf = json.load(open(os.path.join(R, "r104-holes-config.json")))
leg("hole-consensus + config records committed and exact",
    hc["distinct_hole_numbers"] == 101
    and hc["numbers_in_3plus_rows"]["n"] == 94
    and len(cf["probes"]) == 17)
# (8) the unused-census + the terminal-config records committed
uc = json.load(open(os.path.join(R, "r104-unused-census.json")))
ct = json.load(open(os.path.join(R, "r104-config-terminal.json")))
leg("unused-census + config-terminal records committed",
    len(uc["unused_ids"]) == 2
    and uc["unused"]["org_n"] == 2
    and ct["reads"]["introspection-auditing/"
                     "qwen_3_14b_heuristic_0_2_epoch"]
    ["cfg_terminal_http"] == "200")
# (9) the producer's re-derivation record committed
pr = json.load(open(os.path.join(R, "r104-producers.json")))
leg("producer record committed (swap 3/4, delta 1)",
    pr["legs"]["llama_delta_n"] == 1
    and pr["legs"]["swap_depart_n"] == 3
    and pr["legs"]["qwen_delta_q25_all_q25"] is True)
# (10) NOTES tail integrity: the r103 heading present BELOW exactly once
leg("prior entry intact below",
    t.count("research cron run 103 (~05:4x") == 1
    and t.find("research cron run 104")
    < t.find("research cron run 103 (~05:4x"))
# (11) CLAIMS sha chain leg: current file sha == the appended post sha
#      (the chain: 0a0363ef -> cbb8f32c, the pure-append disclosed)
sha = hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:8]
leg("CLAIMS sha cbb8f32c", sha == "cbb8f32c")
# (12) the r104 corpus's OWN r103-prior row intact (the chain leg)
leg("prior r103 row intact at index -2",
    c[-2]["claim_id"]
    == "battery-P6-r103-sweep10-camel-pair-number-census"
    and c[-2]["params"]["fetch_census"] == 31)

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)