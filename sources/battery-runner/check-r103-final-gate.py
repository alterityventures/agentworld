"""check-r103-final-gate.py — the run-103 FINAL GATE (the r102 form:
committed-state re-read at the stage tip): the corpus legs + the
entry legs + the sweep needle legs + the capture-persistence legs +
the claims pure-append legs + the prior-entry integrity."""
import hashlib
import json
import os
import subprocess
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

# (1) the sweep record's fetch census (reconciled form — the D47
#     amendment: first draft 25, final 31)
sw = json.load(open(os.path.join(R, "r103-watch-sweep10.json")))
leg("sweep fetch census == 31 (reconciled)",
    sw["fetch_census"]["total"] == 31
    and sw["fetch_census"]["org"] == 6
    and sw["fetch_census"]["route_legs"] == 14
    and sw["fetch_census"]["rider_2epoch_re_read"] == 1)
# (2) the claims corpus 85 + the tail row presence + the amended
#     census field
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("corpus 85, tail row run-103, census 31",
    len(c) == 85
    and c[-1]["claim_id"]
    == "battery-P6-r103-sweep10-camel-pair-number-census"
    and c[-1]["params"]["fetch_census"] == 31)
# (3) the pre-row snapshot sha recorded in scratch
S = os.path.expanduser("~/.hermes/cache/scratch/"
                       "claims-pre-r103-row.json")
leg("pre-row snapshot exists (84 rows)",
    os.path.exists(S)
    and len(json.load(open(S, encoding="utf-8"))) == 84)
# (4) the entry's headline chain
leg("entry chain verbatim",
    "read('Qwen3') 2613 ⊊ read('qwen_3')" in t
    and "536 = 406+106+12+12 EXACT" in t
    and "42 RECONSTRUCTED" in t)
# (5) the handoff prepend landed + gate token once
leg("handoff run-103 once, tail frozen form",
    h.count(GATE if (GATE := "research cron run 103") else GATE) == 1
    and "SWEEP-10" in h.split("---")[0])
# (6) the capture-persistence legs (the D39 rule: full sets committed)
cp = json.load(open(os.path.join(R, "r103-camel-pair.json")))
leg("camel-pair full sets persisted (2613 + 2779)",
    len(cp["Qwen3"]["captured_ids_org"]) == 2613
    and len(cp["qwen_3"]["captured_ids_org"]) == 2779)
disc = sw["sweep10_discriminator"]
leg("sweep discriminator full sets persisted",
    len(disc["Qwen3"]["captured_ids_full"]) == 2613
    and len(disc["qwen_3"]["captured_ids_full"]) == 2779
    and len(disc["2_epoch"]["captured_ids_full"]) == 4678)
# (7) the decomposition records committed
d536 = json.load(open(os.path.join(R, "r103-536-named.json")))
n42 = json.load(open(os.path.join(R, "r103-42-final2.json")))
leg("+536 and the-42 records committed and exact",
    sum(d536["extra_census_named"].values()) == 536
    and n42["n"] == 42)
# (8) the number-census + the consensus records committed
nc = json.load(open(os.path.join(R, "r103-number-census.json")))
sh = json.load(open(os.path.join(R, "r103-shared-holes.json")))
leg("number-census + shared-hole records committed",
    nc["families_censused"] == 84
    and sh["shared_hole_consensus"]["backdoor"]
    ["consensus_n_families"] == 6)
# (9) the sans/with set-equality record
leg("sans/with record committed TRUE",
    json.load(open(os.path.join(R, "r103-sans-with.json")))
    ["sans_with_equal_qwen_3_vs_qwen_3_"] is True)
# (10) NOTES tail integrity: the r102 heading present BELOW exactly once
leg("prior entry intact below",
    t.count("research cron run 102 (~03:2x") == 1
    and t.find("research cron run 103")
    < t.find("research cron run 102 (~03:2x"))
# (11) CLAIMS sha chain leg: current file sha matches the AMENDED
#     post sha (the in-place amendment disclosed; the snapshot
#     chain: b4694e69 -> 0e3fafa8 (pure append) -> 0a0363ef (the
#     disclosed amendment))
sha = hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:8]
leg("CLAIMS amended sha 0a0363ef", sha == "0a0363ef")

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)