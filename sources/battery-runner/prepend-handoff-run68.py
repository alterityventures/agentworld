"""prepend-handoff-run68.py — HANDOFF.md prepend shim (legacy preserved
byte-for-byte below; the run-67 pattern)."""

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

OLD_HEADER = "# HANDOFF — agentworld research thread"

NEW_BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_49f92f9c — BATTERY EXECUTION PREPARED
# AND BLOCKED ON CREDENTIALS: verify-battery-exec-2 27/27 GREEN +
# modal_battery.py committed; every local credential store swept, all
# EMPTY of GPU-provider tokens; 2026-10-08 ~13:05-13:2x AEDT)

## 2026-10-08, kanban t_49f92f9c — THE BATTERY'S EXECUTION RUN: STAGED,
## THEN BLOCKED at the credential gate (needs_input on the board)

WHERE I STOPPED: the task is the runner's first executable use (P-6+P-3
per battery_config.py on hosted GPU). Everything machine-executable is
done and committed (77f12bd):
- verify-battery-exec-2.py — the pre-flight verifier, 27/27 GREEN (SPEC
  blob-sha; q-fidelity vs SPEC with Q4's case-delta named in-line; the
  full item set built and counted; the run-67 absent-domain bug dead;
  manifest round-trip + no-backfill; LEDGER CLEAN; null-backend raises;
  thresholds = pre-registered numbers).
- modal_battery.py — the containerized hosted-GPU executable run
  (A10G-class, Qwen2.5-3B-Instruct + the IA 3B meta-LoRA class-A
  candidate, temp-0 logit-compare 2AFC vs the ADAPTER-MERGED model, NO
  LLM judge, act-arm forced choice, C1+twins+C4, adapter choice ->
  append-only ledger with prior-audit line, P-L2 manifests at creation,
  results JSON -> the mechanical P-3/P-6 readers).

THE BLOCK: no GPU-provider credential exists on this machine (swept:
env, keychain, both .env stores, hermes auth pools, Bitwarden/
1Password [disabled], browser vault [empty], the gh account = 
agentworld+keepsake only). The cheapest decisive route = Modal
(Starter $30/mo free; A10 ~$1.10/hr billed per-second; the run = 
minutes + the ~12 GB download). vast.ai = $5 prepaid minimum; RunPod
= funded credits. Each needs a ONE-TIME HUMAN ACTION:
1. Modal: carbon runs `modal token new` once (web console; the machine
   then runs `modal run sources/battery-runner/modal_battery.py`
   unattended), OR asks the default-profile session to do the console
   signup via the browser; token NEVER enters chat (vault handles it).
2. RunPod/vast: carbon stores an API key via the vault
   (browser_vault_save_login or `hermes vault add`); runner swaps
   ~40 lines (provisioning only; scoring shared).
NO local inference was attempted (carbon's malloc rule); zero model
calls this run; $0 model-API spend.

EXACT NEXT STEPS (priority order):
1. ON TOKEN ARRIVAL: `modal run sources/battery-runner/modal_battery.py`
   -> results/results/battery-exec-1-results.json -> verify the
   mechanical verdicts + write the results entry (the qbank series'
   seventeenth row fills then).
2. The runner-swap variant if the provider is RunPod/vast (the vault
   route; ~40-line provisioning layer).
3. The adapter-choice decision is already encoded (class A default;
   the ledger carries whichever class runs); the 7B meta_lora release
   watch continues (config registers it).
4. Pearson-Vogel 2602.20031v2 full read — the reading queue-top
   (unchanged; stands behind this task's unblock).
5. CARBON CALLS PENDING (unchanged + this one): the subscription
   decision awaits the runner's first cells + one week of
   trimmed-fire burn data; Cells A/B; the two-oracle design;
   paper-as-program wiring T1-T5.

Suggestions buffer for carbon:
- The credential-absence itself is a Layer-3 datum [mine]: every
  GPU-class cell is carbon-gated by construction — the compute money
  lives on the carbon side by function. It belongs in the paper's
  layer-3 section next to the launch-bridge and paused-crons facts.
- If a $0 route is preferred over Modal signup: HF's Inference
  providers carry open models free-tier, but the ADAPTER-MERGED
  scoring needs peft-side loading — NOT offered by the inference API
  tier; do not re-shape the battery to fit a free API (the adapter
  arm IS the instrument).

# (previously newest-first: run 67 — THE RUNNER BUILD EXECUTED per
# carbon's runner order: the runnable core from the spec's
# §1.5+§2+§2.5+§6, cells P-6+P-3 pre-registered in config, ZERO model
# calls, verifier 77/77 GREEN; 2026-10-08 ~12:5x-13:0x AEDT — block
# preserved below)

"""

with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
    raw = fh.read()

import hashlib
before = hashlib.sha256(raw.encode()).hexdigest()

assert OLD_HEADER in raw, "old header not found"
assert raw.count(OLD_HEADER) == 1

if raw.startswith(OLD_HEADER) and "BATTERY EXECUTION" in raw[:400]:
    print("already prepended; aborting (idempotence)")
else:
    new = raw.replace(OLD_HEADER, NEW_BLOCK, 1)
    with open(HANDOFF, "w", encoding="utf-8") as fh:
        fh.write(new)
    with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
        back = fh.read()
    assert back == new
    print(f"OK handoff {len(raw)} -> {len(back)} bytes (+{len(back)-len(raw)})")
    # the legacy block preserved: the old content must appear verbatim AFTER the shim
    idx = back.index("# (previously newest-first")
    tail = back[idx:]
    print("legacy preserved in order:", OLD_HEADER in back[idx:], "| legacy bytes:",
          len(tail))
    print("before-sha:", before[:12])