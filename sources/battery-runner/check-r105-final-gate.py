"""check-r105-final-gate.py — RUN 105's FINAL GATE (the r104 form):
committed-state re-read at the stage tip: the tail reconcile legs +
the two probe records + the entry + the r104 chain + the lint."""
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

# (1) the worktree claims tail: 86 rows / census 53 / the r103 row at -2
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("claims 86 rows, tail r104 census 53 (reconciled)",
    len(c) == 86
    and c[-1]["claim_id"]
    == "battery-P6-r104-sweep11-camel-llama-hole-consensus"
    and c[-1]["params"]["fetch_census"] == 53)
leg("prior r103 row intact at -2, census 31",
    c[-2]["claim_id"]
    == "battery-P6-r103-sweep10-camel-pair-number-census"
    and c[-2]["params"]["fetch_census"] == 31)

# (2) the sha chain legs: HEAD-at-stage == cdc56f7e (the terminal after
#     the D53 amendment lands); the pre-amend terminal cbb8f32c
#     byte-preserved AT 31e1e0d (the parent commit — read via git)
leg("claims sha now cdc56f7e (the amended terminal)",
    hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:8]
    == "cdc56f7e")

# (3) the r105 probe records committed + their pins
th = json.load(open(os.path.join(R, "r105-tokenhead-probe.json")))
leg("tokenhead probe: law pred 2262/2262 + 2614/2614; live -1/-166 split",
    th["law_visible_count_on_cursor_bytes"]["Llama3"] == 2262
    and th["law_visible_count_on_cursor_bytes"]["llama_3"] == 2262
    and th["law_visible_count_on_cursor_bytes"]["Qwen3"] == 2614
    and th["law_visible_count_on_cursor_bytes"]["qwen_3"] == 2614
    and th["live_counts"] == {"Llama3": 2261, "llama_3": 2262,
                              "Qwen3": 2613, "qwen_3": 2779})
leg("tokenhead set-algebra exact (delta = the unused ids)",
    th["set_algebra"]["llama_snake_minus_camel"]
    == ["introspection-auditing/unused_llama_3_3_70b_heuristic_77_2_epoch"]
    and th["set_algebra"]["camel_minus_snake_llama"] == []
    and th["set_algebra"]["camel_minus_snake_qwen"] == [])
hb = json.load(open(os.path.join(R, "r105-hole-blocks.json")))
leg("hole-blocks census: 30 rows, 9/21, zero head/tail blocked",
    hb["rows_hole_n"] == 30
    and hb["shape_census"] == {"singleton": 9, "multi-block": 21}
    and hb["head_blocked_n"] == 0 and hb["tail_blocked_n"] == 0
    and len(hb["the_81_block"]) == 4)

# (4) the entry: heading once, temporal verbatim, fences
leg("entry r105 once + chain needles",
    t.count("research cron run 105 (~11:0x") == 1
    and "law.predict('Llama3') on the r93-cursor bytes = 2,262" in t
    and "9 singletons + 21 multi-block" in t)
leg("entry fence zero-fetch + sweep-12 registered",
    "public fetches: ZERO this run" in t
    and "THE WATCH's SWEEP-12" in t)

# (5) the r104 stage records still committed + the sweep census 53
sw = json.load(open(os.path.join(R, "r104-watch-sweep11.json")))
leg("r104 sweep record census 53 (the reconciled record)",
    sw["fetch_census"]["total"] == 53)

# (6) HANDOFF: run-105 handoff present; NO double
leg("handoff run-105 once",
    h.count("research cron run 105") == 1
    and "SWEEP-12" in h.split("---")[0])

# (7) the r105 instruments compile (the lint leg)
import py_compile
for fn in ("check-r105-tail.py", "check-notes-entry-r105.py",
           "probe-tokenhead-r105.py", "probe-hole21-r105.py",
           "append-notes-r105.py"):
    py_compile.compile(os.path.join(HERE, fn), doraise=True)
leg("r105 instruments compile", True)

# (8) the r105 record set: exactly the two pure-compute jsons
r105 = sorted(f for f in os.listdir(R) if f.startswith("r105-"))
leg("r105 records = the 2 pure-compute jsons",
    r105 == ["r105-hole-blocks.json", "r105-tokenhead-probe.json"])

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)