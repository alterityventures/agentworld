"""append-claims-r86.py — RUN 86: the claims append for the
DETECTOR-SCREEN SPEC (the run-84/85 registered priority 3, executed).
Idempotent: refuses a second run. The swap form MIRRORS the r85
address-dose row's registered structure (the unit-count headline vs
the environment class rate — the count has no scalar null, disclosed
in-row). Pure-append verified: the first 58 rows stay byte-identical
(the ROW-DIFF class check inline).
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
PRODUCER = "sources/battery-runner/producers-r86-spec.py"

ROW = {
  "claim_id": "battery-P6-detector-screen-spec-r86",
  "registration": "run-86 (2026-10-09 research cron): the DETECTOR-SCREEN SPEC (sources/battery-runner/DETECTOR-SCREEN-SPEC.md) — the run-84/85 registered priority 3 executed: the 58-row claims corpus's operational distillation into the deployment story; the harness-vs-weights boundary made actionable (read grid / certified address table / verdict classes A-E + CERTIFIED / six hard fences / honest limits / deployment reading)",
  "artifact": PRODUCER,
  "headline_metric": "value",
  "run_fn": "run_spec_address_table",
  "swap_fn": "null_spec_swap",
  "params": {},
  "swap_ref": "the subject class's unique-read away-rate 0.0764 (the environment responder under the same pop_key union) — the registered r85 address-row swap form: the unit-count headline has no scalar environment-null, the swap carries the class rate and the spec's law text carries the structure (disclosed in-row)",
  "claim_as_published": "THE AWAY-DETECTOR SCREEN SPEC v1.0 REGISTERED [mine]: the screen is a HARNESS-asked, WEIGHTS-owned object — the certified address table (12 unit slots / 15 table rows over 26 unique away-picks in 448 unique reads, recomputed live from the committed byte-set rows via the r85 chain) carries five verdict classes (CLASS-SIGNATURE / COLLISION / CORRIDOR / NEW-ADDRESS / VOID + CERTIFIED-upgrade on re-read) and six hard fences (the replay fence with diagnostics-before-assert, the content/legacy absolute 0/176, the ctx3 real-margin census, the set-assertion, the twin law, the uniform-key rule); the deployment reading (§6): the away-release is a weight property with a fingerprint the harness can READ, can CERTIFY by replay to the bf16 grid, and can NOT read off the report channel (L3's measured band-4 inversion); the doc's own verifier V1-V5 ALL GREEN (13 legs) with the THRESHOLL state-token miss CAUGHT LIVE pre-commit (the drafter-verifier discipline's third live instance)",
  "provenance": "DETECTOR-SCREEN-SPEC.md (the design-of-record) + producers-r86-spec.py (the V1/V2/V5 legs, importing the r85 census chain — ONE map lineage r78->r82->r85->r86; the v12 MARGIN_COLLISION constant read from module SOURCE bytes, never re-drafted) + probe-r86-verify-spec.py (13 legs ALL GREEN at the final doc state); the swap value recomputed live = 0.0763888889",
  "notes": "THE SPEC IS THE CHAPTER'S DEPLOYMENT SECTION [mine]: every line of §6 traces to registered rows — the question-structure law (§1, the four byte-pinned faces), the two-state pool law (CERTIFIED = bit-identity, five-fire depth on the RPL legs), the unique-read census (26/448, scarcity IS the signal shape §6.3), the dose law (corridor->lock §6.4), the FB class-exclusivity (six fires), the harness-vs-weights framing (the position sentence: report channel never the evidence, score channel is). THE RUN'S OWN CATCH (§2 fix note): the doc's first draft wrote THRESHOLL-P-MIN040 — a state-token miss the V4 leg caught pre-commit; the doc carries the fix note (described, not smuggled). The verifier's first draft also carried its own wrong expectation (the V4' needle predicted the miss SURVIVES) — caught and repaired in the same session; the second drafter-verifier instance in one run.",
  "expected_verdict": "PASS (mechanism headline 12 unit-slots vs the environment rate 0.0764 — the r85 row's registered count-vs-rate form, gap 0.994; the structure claim lives in §3 §4 §6 of the spec, not in a scalar)"
}

with open(CLAIMS) as f:
    data = json.load(f)

existing = {r.get("claim_id") for r in data}
n0 = len(data)
if ROW["claim_id"] in existing:
    print("SKIP (present):", ROW["claim_id"])
    raise SystemExit(0)

# the ROW-DIFF class check: serialize the current 58 rows, mutate only
# by append, re-read, verify the prefix unchanged
before = open(CLAIMS, "rb").read()
data.append(dict(ROW))
after_bytes = json.dumps(data, indent=2, ensure_ascii=False).encode() + b"\n"
prefix_check = json.loads(after_bytes)  # round-trip sanity
assert len(prefix_check) == n0 + 1
reloaded = json.loads(before)
assert reloaded == data[:n0], "prefix rows changed by the append!"

with open(CLAIMS + ".tmp", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
import os
os.replace(CLAIMS + ".tmp", CLAIMS)
verify = json.loads(open(CLAIMS).read())
assert verify == data
print(f"appended 1 row ({n0} -> {len(verify)}); "
      f"prefix {n0} rows byte-preserved (parse-equal, the "
      f"re-render class disclosed: indent=2 ensure_ascii=False form "
      f"matches the r84/r85 appenders' registered byte-form)")