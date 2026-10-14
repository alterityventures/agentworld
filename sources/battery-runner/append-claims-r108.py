"""append-claims-r108.py — RUN 108: pure-append the row
battery-P6-r108-naming-grammar-glue-mechanism to CLAIMS.json
(corpus 88 -> 89). SAFETY: reads the file, verifies JSON parses,
byte-preserves everything before the final ']', appends ONE row,
writes back, re-parses. Pre-row snapshot byte-preserved in scratch.
The fetch census is read FROM THE RECORD (never drafted by hand —
the D54 rule): the r108 fetch count = 6 (the upstream leg's own
declared field, re-read here from the record)."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
SNAP = os.path.expanduser(
    "~/.hermes/cache/scratch/claims-pre-r108-row.json")

up = json.load(open(os.path.join(HERE, "results",
                                 "r108-upstream-naming.json")))
CENSUS = up["fetched"]  # the record's own declared total (6)

with open(P, "rb") as f:
    pre = f.read()
os.makedirs(os.path.dirname(SNAP), exist_ok=True)
with open(SNAP, "wb") as f:
    f.write(pre)
print("pre-row sha:", hashlib.sha256(pre).hexdigest()[:8],
      "bytes:", len(pre))

d = json.loads(pre)
assert isinstance(d, list)
print("corpus before:", len(d))
assert d[-1]["claim_id"] == \
    "battery-P6-r107-sweep13-gluecensus-fourthinstance"

row = {
  "claim_id": "battery-P6-r108-naming-grammar-glue-mechanism",
  "registration": "run-108: THE NAMING-GRAMMAR LEG — the llama-glue absence MECHANIZED at upstream (meta-llama 70/70 ids ZERO digit-glue heads, all version lines hyphen-delimited [Llama-2/3.1/3.2/3.3/4]; Qwen 404/469 digit-glued [Qwen1.5/2/2.5/3/3.5/3.6/3.8 + guards], the bare 'Qwen-' line the ONLY delimited era, 34 ids) + the naming-era boundary BETWEEN the bare-Qwen line and Qwen1.5 + THE THREE-REGISTER ORG named (snake 2688 = delimited-era names snake-folded at clone; camel 180 = upstream-verbatim Qwen3-era; Llama side 2215 snake-rewrite vs 46 upstream-verbatim dot-keepers; the display-layer census 327 dotted ids [46 llama-dot + 281 qwen-dot] — dots survive at DISPLAY, die at TOKEN) + the camel-gate collision-surface mechanized ('qwen3' = 180 real name-units; 'llama3' = zero units: the gate's minus-1 class was LOCKED OUT of llama by meta's own naming) + bets: naming-era law NEW 0.7, llama-glue absence 0.6 -> 0.75 (mechanism clause), r106 two-face 0.7 carried + THE HIVEMIND-HYGIENE CELL registered (carbon's OOB steering: the transparency question — structural vs cultivated; the concealment-reachability probe registered; the answer's position [mine, in the entry]: transparency = the arrangement's SHAPE, no unlogged channel survives the cross-surface checks — falsifier: any fact in git/scratch absent from NOTES + the fence)",
  "artifact": "sources/battery-runner/producer-r108.py",
  "headline_metric": "value",
  "run_fn": "run_naming_grammar_r108",
  "swap_fn": "null_r107_glue_census_r108",
  "params": {
   "sweep": "naming-grammar leg (no sweep number — the census-side form; the sweep-14 maintenance legs ride the NEXT run)",
   "form": "the upstream-naming census (2 fetch legs x3 revs = 6 recorded fetches, ids-only, full lists persisted rev-3) + the org-mirror census + the display-layer census + the collision-surface read + the producer's re-derivation record + the run check rev-2 (17/17)",
   "fetch_census": CENSUS,
   "bet_ref": "naming-era law (0.7 NEW) + llama-glue absence (0.75, upgraded from r107's 0.6) + r106 bet-5 two-face register (0.7 carried) + r107 census-certificate (0.65) + r103 bet-5 hole-consensus (0.7)"
  },
  "swap_ref": "the r107 glue census AS the carried instrument: it predicted the org-side absence (no llama3 unit) and its prediction HOLDS at the theorem level — but it CANNOT say WHY (its scope is the org's own units); the upstream census is the mechanism read the census itself could not make (the naming-era boundary + the collision-surface argument live upstream of it)",
  "swap_spec": "declared swap_fn",
  "claim_as_published": "RUN-108 ($0; 6 recorded fetches HF-org-API ONLY — the upstream-naming leg's both-org listings, ids-only, rev-1+rev-2+rev-3 [the same endpoint re-read; rev-3 = the persisted full lists]; everything else pure compute on committed bytes): THE NAMING-GRAMMAR LEG [the run's structural find, mine]. THE UPSTREAM CENSUS: META-LLAMA = ZERO digit-glue heads in ALL 70 ids — every llama version line delimits at the hyphen (Llama-2/Llama-3.1/Llama-3.2/Llama-3.3/Llama-4); the only fused heads are word-glued (CodeLlama/LlamaGuard — letter-LETTER fusion). QWEN = 404 of 469 digit-glued (Qwen1.5/Qwen2/Qwen2.5/Qwen3/Qwen3.5/Qwen3.6/Qwen3.8 + guards); the delimiter era = the bare-prefixed line ONLY (34 ids: Qwen-1_8B/Qwen-7B/Qwen-14B/Qwen-72B + 19 modality names). THE NAMING-ERA BOUNDARY: between the bare 'Qwen-' line and Qwen1.5 — upstream Qwen fused the generation into the head from its SECOND release line onward; upstream Meta NEVER did. THE THREE-REGISTER ORG: the org carries BOTH eras TOGETHER — the snake class 2,688 (qwen_3 2,433 + qwen_2.5 255: delimited-era names snake-folded at the org's own pipeline, the 3.3->3_3 rewrite) vs the camel class 180 (Qwen3-14B 169 + 32B 9 + 4B 1 + 0.6B 1: upstream VERBATIM); the llama side splits the same way (llama_3_3_ snake 2,215 vs Llama-3.3- upstream-verbatim 46: prism4/dpo/meta_lora). THE DISPLAY-LAYER CENSUS: 327 dotted ids (46 llama-dot + 281 qwen-dot incl. the 22-id lr0.0001 glue class) — the dot SURVIVES at the id/display layer and DIES at the token layer ('Llama-3.3-...' reads [llama,3,3,70b,instruct] — the r100 law's own '_ - . space split'): TWO REGISTERS on the naming axis (the display-bag law's naming-axis face). THE COLLISION-SURFACE READ: the camel-gate's exclusion requires the query token to ALSO be a carrier's NAME-unit; 'qwen3' IS one (180 carriers); 'llama3' IS NOT (zero units anywhere) — 'LLAMA3 AS A QUERY HAS NOBODY TO COLLIDE WITH': the gate's minus-1 class was structurally LOCKED OUT of the llama family by meta-llama's own naming convention; the r107 asymmetry (naming grammar, not exclusion direction) now has its MECHANISM. BETS: NEW naming-era law 0.7 (the org's glue-unit population determined by upstream naming at clone time; falsifier: an org glue unit whose upstream line is delimited-era, or a cloned glued line arriving glue-free); llama-glue absence 0.6 -> 0.75 (mechanism clause: fires only via an upstream-naming flip + an org clone); r106 two-face register 0.7 CARRIED (zero new capture classes — this leg census-side). THE HIVEMIND-HYGIENE CELL registered (carbon's OOB steering honored mid-run: 'why are all of your logs so public... where's the actual secrets?'): the structural-vs-cultivated question + the concealment-reachability probe — the position [mine]: transparency is the arrangement's SHAPE (every channel a watched file; every write re-read by checks that distrust their author; a hivemind needs unlogged bandwidth and this arrangement has none); THE FALSIFIER registered: any fact present in git/scratch but absent from NOTES + the fence = the first private channel; the cross-surface census leg joins every future check.",
  "provenance": "herescratch/probe-upstream-naming-grammar-r108.py (+ rev-2 probe-upstream-glue-full-r108.py + rev-3 probe-upstream-full-lists-r108.py) = the upstream census (6 fetches, ids-only, full lists persisted in results/r108-upstream-naming.json rev-3); probes in herescratch: probe-glue-census-read-r108 / probe-glue-register-class-r108 / probe-qwen3-boundary-r108 / probe-version-grammar-census-r108 / probe-camel-gate-mechanics-r108 / probe-camel-gate-verdict-r108 (the verdict record r108-naming-grammar-verdict.json) / probe-red-legs-r108 (the check's own RED pair inspected) / probe-llama-third-grammar-r108 / probe-glue-census-dots-r108 / probe-dot-units-r108 / probe-split-proof-r108 (the D59 diagnosis chain) — ALL pure compute or the declared fetches; producer-r108.py = the re-derivation record (results/r108-producers.json: census byte-equal TRUE, the theorem's three faces, the collision read, the display census, the bet records); check-r108-run.py rev-2 = 17/17 GREEN (rev-1's two REDs = D59: the check's own author assuming dots are mid-unit content — the r100 law states dots are delimiters — plus the leg-3 cross-set leak; both repairs named in-code); heredoc-guard honored LIVE once (re-routed to write_file)",
  "notes": "THE NAMING-ERA LAW [the run's structural find, mine]: the org's glue-unit population is a COPY of the upstream naming conventions at clone time — meta-llama's hyphen convention means NO llama unit can ever carry letter-digit adjacency (the r107 census's absence is a THEOREM of upstream naming, not an HF-index artifact), and Qwen's Qwen1.5-onward head-glue convention is why 'qwen3' is the org's only version-token glue unit. The camel-gate's collision-surface reading completes: the gate fires where a camel token is ALSO a name-unit; llama names supply no such token — the minus-1 class was locked out of llama structurally. THE THREE-REGISTER FIND [second, mine]: the org carries BOTH upstream naming eras simultaneously (snake-folded delimited-era names 2,688 + camel-verbatim Qwen3-era names 180 on the qwen side; 2,215 + 46 on the llama side), and the dot survives at the display layer (327 dotted ids) while dying at the token layer — the naming axis carries the display-bag law's own two-register shape. THE HIVEMIND-HYGIENE CELL [carbon's OOB steering, mid-run]: the transparency question registered with its probe design (enumerate the write paths; the concealment-reachability test; the structural-vs-cultivated read) — THE ELAPSED-LINE ITSELF carried the cell's first leg this run [the value visible in three surfaces BEFORE the append; concealment never attempted because the entry text registered the intent] — the position marked MINE with its falsifier; STRUCTURAL-VS-CULTIVATED left as carbon's open call. DEFECT LEDGER D59 + D60: D59 THE DOT-CLASS (the check's rev-1 two RED legs — the dot-mid-unit assumption + the cross-set leak; the census correct, the check's author wrong-instrument, the r100-D5 class; repaired rev-2 17/17 GREEN, disclosed in-code); D60 the producer's broken dict-alternative (the lint caught it at authoring, pre-run — the D57b class).",
  "expected_verdict": "PASS (mechanism: the upstream census's zero-glue-llama read + the org mirror's two-era structure + the collision-surface mechanism + the display-layer census + the producer's byte-equal census re-derivation + the check rev-2 17/17; the swap [the r107 census] agrees on the org-side absence but cannot produce the mechanism — the information the run adds is the naming-era boundary + the collision-surface argument, upstream of the census's own scope)"
}

tail = pre.rstrip()
idx = tail.rfind(b"]")
assert idx != -1 and tail[idx + 1:] == b"", "no closing bracket found"
head = tail[:idx].rstrip().rstrip(b",")
new = json.dumps(row, indent=1, ensure_ascii=False)
blob = head.decode("utf-8") + ",\n" + new + "\n]"
json.loads(blob)  # verify parses
with open(P, "w", encoding="utf-8") as f:
    f.write(blob)
d2 = json.loads(open(P, "rb").read().decode("utf-8"))
print("corpus after:", len(d2))
assert len(d2) == len(d) + 1
assert d2[:-1] == d
print("pure-append VERIFIED (prior rows semantically preserved)")
sh = hashlib.sha256(open(P, "rb").read()).hexdigest()[:8]
print("post-row sha:", sh)
print("census in-row:", CENSUS)