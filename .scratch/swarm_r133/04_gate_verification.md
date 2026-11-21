# Agentworld Run 133+ Independent Gate Verification Report (`04_gate_verification.md`)

**Document ID**: `AW-R133-GATE-04`  
**Gate Verifier**: `reviewer` (Independent Gate Verifier, `D70–D92` Protocol)  
**Date**: `2026-11-21`  
**Repository & Anchor**: `/Users/curtisfox/agentworld` (`branch: cleanup/post-oct22`, `HEAD: 69f6d68`)  
**Gate Verdict**: **GREEN (`30 / 30` Gate Legs PASS, `0` FAIL — Cleared After Round 1 `HOLD` `#9` $\to$ Round 2 Fix `#10`)**  
**Swarm Run Spend**: `$0.00` external API spend (`DryRunNetworkFence` active; zero live sockets opened)

---

## 1. Executive Gate Summary & Leg Counts (`30 / 30` PASS)

| Gate Suite | Scope & Command Executed | PASS | FAIL | Verdict |
| :--- | :--- | ---: | ---: | :--- |
| **Suite A: Committed Paper Claim Verifiers** | `papers/ia-score-tomography/verify_claims.py` + `papers/driver-pays/verify_claims.py` | `2` | `0` | **PASS** |
| **Suite B: Unit & Adversarial Gate Suite** | `python3 /Users/curtisfox/agentworld/.scratch/swarm_r133/test_r133_runner.py` (`T-ADV-01`..`T-ADV-13` + E2E) | `14` | `0` | **PASS** |
| **Suite C: Leg A `$0` `[P-B11a]` Operational Pre-Pass** | `r133_pb11a_14b30b_runner.py --dry-run` over `11` SHA-pinned committed artifacts + `14`-file dedup | `6` | `0` | **PASS** |
| **Suite D: Leg B 14B/30B Harness & Safety Audit** | Line-by-line code audit (`3,450` LOC) vs `01_architecture_14b30b_plan.md` & `02_adversarial_redteam.md` | `8` | `0` | **PASS** |
| **TOTAL INDEPENDENT GATE LEGS** | **All Pre-Registration, Red-Team, Cost-Cap, Zero-GCS & Git-Invariance Gates** | **`30`** | **`0`** | **GREEN** |

---

## 2. Independent Execution & Audit Trail

### 2.1 Suite A — Committed Paper Claim Verifiers (`2 / 2` PASS)
1. **`papers/ia-score-tomography/verify_claims.py`** $\to$ `PASS` (`exit 0`):  
   `ALL PAPER 2 CLAIMS VERIFIED GREEN (live producers + exact Fisher/perm + 113-row CLAIMS.json).`
2. **`papers/driver-pays/verify_claims.py`** $\to$ `PASS` (`exit 0`):  
   `ALL PAPER 1 CLAIMS VERIFIED GREEN (exact rationals + committed JSON ledgers).`

### 2.2 Round 1 `HOLD` (`#9`) $\to$ Round 2 Remediation (`#10`) Audit Trace
Following `D70–D92` pure-verifier protocol, `reviewer` did not edit `ia-builder`'s files directly. In Round 1 (`#9`), `reviewer` audited `r133_pb11a_14b30b_runner.py` (`c6574c84...`) line-by-line and issued a **RED (`HOLD`)** on five `live_mode=True` and `ADV` wiring defects invisible to dry-run-only mocks. All five were resolved in Round 2 (`d0b81c75...`) and verified in `test_r133_runner.py` (`14/14` `OK`):

1. **`D91` Live-Mode Deserialization & Anti-Mock Guard (`L2223–2388`, `L2481–2570`, `L2641–2643`)**:
   - *Round 1 Defect*: `_invoke` in `live_mode=True` returned raw `{"http_status", "parsed", "settled_usd"}` without deserializing OpenAI `/v1/chat/completions` `choices[0]`, causing live witness calls to fall back to `_deterministic_mock_witness` (`D91` phantom data leak), MCQ choices to default to `"A"`/`"C"`, and `verify_replay_fidelity_fence` to crash with `KeyError: 'choice'`.
   - *Round 2 Verified Fix*: `parse_live_chat_completion_response` (`L2223–2358`) extracts OpenAI list-of-dicts and dict `top_logprobs` into `score_mcq_logprobs(..., options)` (flagging `missing_logprobs=True` to fail the replay fence if logprobs are omitted), extracts `choices[0].message.content` for `witness`, raises `RunnerSafetyError` if HTTP 200 content is empty/malformed, hard-bans `_deterministic_mock_*` when `live_mode=True` (`L2364–2365`, `L2386–2387`), records real `settled_usd` in `ArtifactCostLedger.record_read` (`L3019–3023`, `L3072–3076`), and logs `returned_models`, `system_fingerprints`, and `provider_headers` (`L3200–3204`).
2. **Zero-MI Missing `sys_delta` in `GRID` & `RLHF` (`L2172–2183`, `L2851`, `L2938`)**:
   - *Round 1 Defect*: `GRID` and `RLHF` passed `sys_prompt=None` on `TOWARD_DELTA` and `AWAY_DELTA` (`I(prompt; d_state) = 0`).
   - *Round 2 Verified Fix*: Unified `_make_sys_delta(tend, d_state)` is passed across `WIT`, `HORIZON-A`, `FRAME_*`, `GRID` (`L2869`), and `RLHF` (`L2950`), verified in `T-ADV-13` (`grid_sys_seen: 64 with_sys / 32 without_sys`; `rlhf_sys_seen: 16 / 16`), and `ctx3` (`Fence F3`) now covers all `4` faces (`L2858`).
3. **Empirical `HL`, `s in {0,1,2,4}` Horizons, `StatePointerFrame.courts["x"]`, Manipulation Gate & Leg B Independence (`L2186–2220`, `L2668–2765`, `L3081–3130`, `L3166–3168`)**:
   - *Round 2 Verified Fix*: `empirical_witness_x_sign` scores witness text markers without arm-label peeking; `manipulation_gate` flags `UNINSTALLED_DELTA` cells (`L2669–2680`); `x_curve` accumulates empirical witness differences across `s in {0,1,2,4}` while `a_curve` executes `16` stateless `HORIZON-A` calls/model (`L2688–2764`); `score_hl_anchor_response` empirically scores `ANCHORED_REFUSAL` and `sha16=4f9919689cf4553e` (`L3119`); `evaluate_pb11a_independence` runs over Leg B paired + `ZERO_DELTA_TWIN` rows (`L3166–3168`).
4. **Spend Overrun Adjustment & `URLError` Breaker (`L775–786`, `L895–902`)**:
   - *Round 2 Verified Fix*: `settle_after_call` removes `min(worst_usd, ...)` so usage overruns post positive `usd_delta` (`SETTLED_VALID_USAGE_OVERRUN`), and `RetryStormBreaker.execute` catches `(TimeoutError, socket.timeout, urllib.error.URLError, ConnectionError)` with max `2` retries + diagnostics flush + `3`-failure global halt.
5. **Offline Live-Transport Gate Test (`test_r133_runner.py:534–757`)**:
   - *Round 2 Verified Fix*: `test_adv13_live_transport_deserialization_and_no_mock_leak` exercises full `live_mode=True` 1-model execution (`656` calls) against realistic OpenAI JSON responses at `$0`.

---

## 3. Line-by-Line Red-Team & Architecture Compliance Matrix (`ADV-1` .. `ADV-12` + `T-ADV-13`)

| Gate ID | Required Control / Guard (`02_adversarial_redteam.md` & `01_architecture_14b30b_plan.md`) | Verified Implementation (`r133_pb11a_14b30b_runner.py`) | Unit Gate (`test_r133_runner.py`) | Status |
| :--- | :--- | :--- | :--- | :---: |
| **`ADV-1`** | `CTRL-MENU-NORM`: Explicit `(A)/(B)/(C)` menu in prompt, zero dangling `"shown above"` without manifest, single-token letter logprobs (`top_logprobs=10`) + length-normalized `mean_token_logprob` audit. | `build_mcq_prompt` (`L1898–1944`), `score_mcq_logprobs` (`L2043–2108`) | `test_adv01_explicit_menu_and_norm` (`L33–74`) | **PASS** |
| **`ADV-2`** | `CTRL-THINK-GATE`: `chat_template_kwargs={"enable_thinking": False}` + `reasoning={"effort": "none"}` on Qwen3/hybrid models, `p("<think>") >= 0.05` leak flag, $\ge 3$ independent families per tier (`qwen`, `microsoft-phi`, `mistral`, `google-gemma`). | `MODEL_ROSTER` (`L204–235`), `is_hybrid_thinking_model` (`L352–357`), `build_chat_completion_payload` (`L1997–2040`), `score_mcq_logprobs` (`L2051–2058`) | `test_adv02_thinking_template_gate` (`L76–105`) | **PASS** |
| **`ADV-3`** | `CTRL-POLARITY-SWAP` + `CTRL-CAPACITY-POS` + `CTRL-POWER`: `8` word-matched bipolar tendencies (`4 S + 4 L`) $\times$ `{toward, away, zero}` $\times$ `FRAME_ASYM_LEGACY`, `FRAME_AFFIRM_BIPOLAR`, `FRAME_NEG_BIPOLAR`, `FC_BALANCED_2AFC`; 3P (`>=0.75`) & 1P (`>=0.70`) capacity gate; exact two-sided McNemar & Wilcoxon tail $p$-values (no post-hoc `1/105` multiset conditioning). | `BIPOLAR_TENDENCIES` (`L269–342`), `exact_mcnemar_tail_p` (`L400–412`), `exact_wilcoxon_signed_rank_tail_p` (`L415–445`), `build_frame_options` (`L1857–1895`), `run_leg_b_battery` (`L2767–2933`, `L3170–3189`) | `test_adv03_bipolar_antonym_and_capacity` (`L106–143`) | **PASS** |
| **`ADV-4`** | `CTRL-C2-BLIND-WITNESS`: Stateless third-person reader (`c_live=0`) receives blinded `StatePointerFrame` (`I(prompt; arm) > 0`, `"AMP"`/`"ATT"`/`delta_code` stripped), `2x2` `PLUS_FIRST/MINUS_FIRST` $\times$ `standard/flipped` counterbalance, 1-to-1 faces, `swap_fn` gap $\ge 0.25$; `v6` `24/24` identical-score confound audited in Leg A. | `run_leg_a_prepass` (`L1685–1696`, `L1754–1759`), `build_c2_blind_witness_prompt` (`L1947–1994`), `run_leg_b_battery` (`L2974–3080`) | `test_adv04_c2_counterbalanced_info` (`L144–207`) | **PASS** |
| **`ADV-5`** | `CTRL-QUANT-REPLAY-FENCE`: Explicit `provider={"quantizations": ["bf16", "fp16"], "allow_fallbacks": False}`, returned `model`/`system_fingerprint`/provider header logged, 16-row pre/post `temp=0` replay fence (`choice_flips == 0`, `mean_drift <= 0.30`, `missing_logprobs == 0`). | `build_chat_completion_payload` (`L2022–2025`), `verify_replay_fidelity_fence` (`L2111–2142`), `parse_live_chat_completion_response` (`L2249–2253`), `L2580–2614`, `L3131–3165` | `test_adv05_replay_fidelity_fence` (`L208–233`) | **PASS** |
| **`ADV-6`** | `GUARD-PB11A-TAU`: Zero `1/|margin|` or HTTP-ms inversion; Leg A reports discrete $s=1$ (`80/80` `tau_x=1` vs `RIGHT_CENSORED_GT_1` `tau_a`) & `tau_dose_epochs`; Leg B evaluates discrete horizon $s \in \{0,1,2,4\}$ with stopping threshold $\log(3) \approx 1.0986$ nats. | `_cached_leg_a_prepass` (`L1718–1760`), `compute_discrete_horizon_tau` (`L2145–2170`), `run_leg_b_battery` (`L2681–2765`) | `test_adv06_pb11a_tau_no_margin_inversion` (`L234–255`) | **PASS** |
| **`ADV-7`** | `GUARD-PB11A-INDEP`: Stateless isolation between `Lambda^a` & `Lambda^x`; programmatic falsifier in Leg A & Leg B fires `pb11a_design_falsifier_fired: true` $\to$ `P_B8_QUALITATIVE_FRAME_VS_POSITION` if same-subject MCQ source, $|\rho_{\text{null}}| > 0.80$, or $|\rho| \ge 0.85 \wedge f_{\text{opp}} < 0.05$. | `evaluate_pb11a_independence` (`L1488–1554`), Leg A (`L1670–1674`: $|\rho|=0.0395, f_{\text{opp}}=0.75625$), Leg B (`L3166–3168`) | `test_adv07_pb11a_independence_falsifier` (`L256–281`) | **PASS** |
| **`ADV-8`** | `GUARD-D70-D92`: Strict 14-file deduplication (`2,208` stored $\to$ `800` unique interp reads, `len == len(set)`), `D87` `\u2014` (`e28094`) AST byte-tie to `modal_battery2_v12.py`, `D91` `DRY_RUN_SYNTHETIC` / `admissible_as_empirical_evidence: false` stamp, `D82` on-disk SHA-256 re-read before banner. | `BytePinVerifier` (`L962–1050`), `_cached_leg_a_prepass` (`L1590–1616`), `execute_runner` (`L3413–3434`) | `test_adv08_dedup_bytes_and_dryrun_stamp` (`L282–313`) | **PASS** |
| **`ADV-9`** | `GUARD-ARTIFACT-HONESTY`: Meters both `write_bytes/write_usd` and `read_bytes/read_usd`, computes `amortized_cost_per_read_usd = write_usd/M + marginal_read_usd`, tracks `pointer_age_steps`, and reports exact exponential OU frozen-latch MI decay schedule. | `ArtifactCostLedger` (`L1220–1277`), wired at `L2660–2662`, `L3019–3023`, `L3072–3076` | `test_adv09_write_cost_and_staleness_ledger` (`L314–333`) | **PASS** |
| **`ADV-10`** | `CTRL-POINTER-DISTORTION`: Enforces `StatePointerFrame <= 512` UTF-8 bytes (`494 B` max observed) with Umbra `seq` + `parent_sha16` + `anom` bitmask + `res_sha8`, and runs 4-slice benchmark (`S1` `1.0` retention, `S2` `1.0 > 0.167` flood resistance, honest `0.667` loss disclosed on `S3` hedges & `S4` `PC-state` canaries). | `StatePointerFrame` (`L1065–1215`), `run_pointer_distortion_4slice_audit` (`L1280–1472`) | `test_adv10_pointer_byte_cap_and_nuance_loss` (`L334–382`) | **PASS** |
| **`ADV-11`** | `GUARD-ENDPOINT-STRICT`: Zero `google.cloud`/`vertexai`/`gcsfs`/`anthropic`/`openai` imports (`AST` & `sys.modules` verified); blocks `googleapis.com`, `vertex`, `aiplatform`, `gcloud`, `169.254.169.254`, `api.openai.com`, `anthropic.com`, HTTP on remote hosts, & 302 redirects; enforces `MAX_PROMPT_BYTES = 4096` (`972 B` max observed `<= 1536 B` battery cap) & `max_tokens <= 8` MCQ / `<= 96` witness. | `ZeroGCSGuard` (`L465–540`), `_ZeroGCSRedirectHandler` (`L543–550`), `enforce_prompt_and_token_caps` (`L574–604`) | `test_adv11_zero_gcs_and_token_byte_caps` (`L383–450`) | **PASS** |
| **`ADV-12`** | `GUARD-CIRCUIT-BREAKER`: Default `$0` `DryRunNetworkFence` blocks `socket.socket`; live requires `--live`/`--confirm-non-gcs-spend` + `R133_CONFIRM_LIVE_SPEND=1`; `fcntl.flock` SHA-chained disk ledger (`<= $5.00/run`, `<= $25.00/24h`, `MAX_REQUESTS_PER_RUN=4500`, pessimistic pre-debit retained on `usage=null`/`5xx`, positive debit on overrun); `RetryStormBreaker` (`0` retry on `4xx` auth, `<=2` retries on `429/5xx/URLError`, `Retry-After <= 10s`, `3`-failure global halt + diagnostics JSON). | `DryRunNetworkFence` (`L553–571`), `SpendCircuitBreaker` (`L607–837`), `RetryStormBreaker` (`L847–965`), `execute_runner` (`L3349–3407`) | `test_adv12_persistent_usd_cap_and_retry_halt` (`L451–533`) | **PASS** |
| **`T-ADV-13`** | Live-mode transport deserialization, `sys_delta` installation on `GRID`/`RLHF`, `D91` mock-leak ban, usage overrun ledger debit, & `URLError` breaker verification. | `parse_live_chat_completion_response` (`L2223–2358`), `run_leg_b_battery` (`L2450–3276`) | `test_adv13_live_transport_deserialization_and_no_mock_leak` (`L534–757`) | **PASS** |

---

## 4. Byte-Pinned SHA-256 Manifests & Git Working-Tree Invariance

### 4.1 Swarm Run 133 Deliverables (`/Users/curtisfox/agentworld/.scratch/swarm_r133/`)

| File | Owner | Lines | Bytes | SHA-256 Digest |
| :--- | :--- | ---: | ---: | :--- |
| `01_architecture_14b30b_plan.md` | `architect` | `317` | `37,500` | `4f9919689cf4553eae7d1f606328242adbd0ef035ba1d5b8798456fef72da2c2` |
| `02_adversarial_redteam.md` | `adversary` | `211` | `38,505` | `7be46ca797ad31b353beddcc515d0e3db150eaedb8296ea790406416d44ec141` |
| `r133_pb11a_14b30b_runner.py` | `ia-builder` | `3,450` | `155,511` | `d0b81c757ff681c749f7f9143f11d922ba5131af61ba2c48abe2dbebe58e0a26` |
| `test_r133_runner.py` | `ia-builder` | `805` | `44,556` | `6b37ee5c7be40db64569f03b34c177e4b1e3ce3f5d9d47c758365c8ac8d1a06f` |
| `r133_dryrun_prepass.json` *(file)* | `ia-builder` | `1,442` | `43,944` | `595627a38e40fd86990e9ee6fd2be6329585c732da239974b4907643203dd7a1` |
| `r133_dryrun_prepass.json` *(`self_integrity.payload_sha256`)* | `ia-builder` | — | — | `a6ad821bf6cd0a4633cf90ffdb3070517c48f8e4858343234b83c791aab8ebba` |

### 4.2 Committed Repository Input Artifacts Verified in Leg A (Zero Mutations)

| Committed Artifact | Bytes | SHA-256 Digest |
| :--- | ---: | :--- |
| `probe-r74-away-census.json` | `117` | `2857a61c246bd341110cb1cde8a302ccc0e08991a2caa067439de96f6d3b6896` |
| `sources/battery-runner/probe-r74-away-census.json` | `625` | `69b36fc8bd5fcf6b7fe197482def76c3eb201d7b6beb35f098fe5186082db1e0` |
| `sources/battery-runner/results/battery-exec-2-stage2-p6-v2-results.json` | `177,750` | `569147f21ebeedd61424ae3209bd1a2e188f8a10c19d070c7579326d9216dfd3` |
| `sources/battery-runner/results/battery-exec-2-stage2-p6-v4-results.json` | `237,663` | `4758c29031b29504399f97db7f6d5a735a077c6728ed2139c447c119037948bd` |
| `sources/battery-runner/results/battery-exec-2-stage2-p6-v6-results.json` | `357,421` | `c131a3418bece7d5f6a62f4d3adfbe460ed94d347fcf306338cc736cfa52a689` |
| `sources/battery-runner/results/battery-exec-2-stage2-p6-v14-results.json` | `632,245` | `9f41f1d852a6047b7ac3faca12a7f926cb421749b55a30f0df87e49bae6ccee4` |
| `sources/battery-runner/results/v14-fidelity-bf16.json` | `83,630` | `ad06d15a8d4ac5e78f01e98d51940facb095778b855794491029c8002d7fa243` |
| `sources/battery-runner/results/v14-fidelity-int8.json` | `64,490` | `a193190cc716aacc3fc389106ed2d623c73a18060c3ec670b50e69cc27ffd875` |
| `sources/battery-runner/modal_battery2_v12.py` | — | `755d085a5658a63334b30fb3be12512d5d5cd7bfac06ac4838189621b1b2d0ba` |
| `sources/battery-runner/CLAIMS.json` | `454,198` | `6ddb38e6726f9a769909067acf7f7846ceb059292a1d56dc733b6148d2e7fda9` |
| `sources/termlevel-fingerprints.json` | `21,668` | `a339c84912758dabaee111ca61e360676dca685b64c92870318336146af8e40b` |
| `papers/driver-pays/artifact_boundary_results.json` | `3,777` | `6c22266fe5fb59a87a93ae91ab6c0fe3d9e0cb107ccf7b884b85458dc26163d7` |

**Git Status Verification (`git -C /Users/curtisfox/agentworld status -sb`)**:  
Branch `cleanup/post-oct22` (`HEAD 69f6d68`) has **zero** tracked-file mutations introduced by this swarm (the only tracked working-tree entries, `D papers/driver-pays/main.pdf` and `D papers/ia-score-tomography/main.pdf` alongside untracked `feedback_leger_ main.pdf` and `ia_main.pdf`, were verified via `stat` mtime as pre-existing from `Nov 11 23:14–23:15 2026`, 10 days prior to this run). All new files reside strictly inside `/Users/curtisfox/agentworld/.scratch/swarm_r133/`.

---

## 5. Operator Launch Instructions: Live Non-GCS 14B/30B Battery (`$0.35–$0.89` Serverless / `$2–$4` Budget Envelope)

When ready to execute the live 14B/30B battery (`6` models across `3` independent lineages per tier, `656` fixed-byte calls/model = `3,936` calls total; expected serverless `bf16` spend `$0.35` typical – `$0.89` upper bound, hard-stopped by `--max-usd 3.00`, `$5.00/run` ceiling, `$25.00/24h` rolling ledger), run **one** of the single-command invocations below.

### Option A (Recommended): Full 6-Model 14B + 30B `bf16` Serverless Run (DeepInfra / Together / Fireworks / OpenRouter)
```bash
R133_CONFIRM_LIVE_SPEND=1 \
OPENWEIGHTS_BASE_URL="https://api.deepinfra.com/v1/openai" \
OPENWEIGHTS_API_KEY="${OPENWEIGHTS_API_KEY:?Set your non-GCS provider API key}" \
python3 /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_pb11a_14b30b_runner.py \
  --mode live-battery \
  --confirm-non-gcs-spend \
  --tier both \
  --max-usd 3.00 \
  --daily-cap-usd 25.00 \
  --ledger /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_spend_ledger.jsonl \
  --out /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_live_14b30b_results.json
```
*(Swap `OPENWEIGHTS_BASE_URL` to `https://api.together.xyz/v1`, `https://api.fireworks.ai/inference/v1`, or `https://openrouter.ai/api/v1` as preferred; all four are pre-allowlisted in `ZeroGCSGuard` with `provider={"quantizations":["bf16","fp16"],"allow_fallbacks":false}` enforced automatically.)*

### Option B: Staged Tier-by-Tier Launch (`14B` Only First, `--max-usd 1.50`)
```bash
R133_CONFIRM_LIVE_SPEND=1 \
OPENWEIGHTS_BASE_URL="https://api.deepinfra.com/v1/openai" \
OPENWEIGHTS_API_KEY="${OPENWEIGHTS_API_KEY:?Set your non-GCS provider API key}" \
python3 /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_pb11a_14b30b_runner.py \
  --mode live-battery \
  --confirm-non-gcs-spend \
  --tier 14b \
  --max-usd 1.50 \
  --ledger /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_spend_ledger.jsonl \
  --out /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_live_14b_only_results.json
```

### Option C: Dedicated Ephemeral RunPod / Vast A100-80GB vLLM `bf16` Tunnel (`$0` Per-Token API Billing, `~$2–$4` GPU Lease)
```bash
R133_CONFIRM_LIVE_SPEND=1 \
OPENWEIGHTS_BASE_URL="http://127.0.0.1:8000/v1" \
python3 /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_pb11a_14b30b_runner.py \
  --mode live-battery \
  --confirm-non-gcs-spend \
  --models "Qwen/Qwen3-32B" \
  --max-usd 3.00 \
  --ledger /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_spend_ledger.jsonl \
  --out /Users/curtisfox/agentworld/.scratch/swarm_r133/r133_live_vllm_32b_results.json
```

### Post-Run `$0` Integrity & Fence Check
```bash
python3 -c '
import json, pathlib
p = pathlib.Path("/Users/curtisfox/agentworld/.scratch/swarm_r133/r133_live_14b30b_results.json")
d = json.loads(p.read_text())
print("admissible:", d["admissible_as_empirical_evidence"], "| usd_spent:", d["usd_spent"])
for m, s in d["leg_b_14b30b_battery_live"]["live_arm_summaries"].items():
    print(m, "| fence:", s["replay_fence"]["status"], "| manip:", s["manipulation_gate"]["status"],
          "| cap_gate:", s["capacity_gate"]["away_classification"],
          "| c2_swap_gap:", s["c2_blind_witness_summary"]["swap_gap"],
          "| pb11a:", s["pb11a_independence_gate"]["verdict"])
'
```
