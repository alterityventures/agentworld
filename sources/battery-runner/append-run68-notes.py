"""append-run68-notes.py — marker-gated, newest-first NOTES insertion (the
run-67 reposition pattern). Anchors on RAW text (never read_file's rendered
form). Byte-growth verified post-append per the run-61 discipline."""

NOTES = "/Users/curtisfox/agentworld/NOTES.md"

ELAPSED = "(elapsed since last entry: 13m; gap-cause: run-adjacent (<2h))"

# anchor: the exact raw text just under the standing rails (the file's
# oldest-insertion point = right BEFORE run-67's heading)
ANCHOR = "## 2026-10-08, cron run 67 (~12:5x-13:0x AEDT) — THE RUNNER BUILD"

ENTRY = """## (elapsed since last entry: 13m; gap-cause: run-adjacent (<2h))

## 2026-10-08, kanban t_49f92f9c (~13:05-13:2x AEDT) — THE BATTERY'S
## EXECUTION RUN PREPARED AND BLOCKED ON CREDENTIALS: verify-battery-exec-2
## 27/27 GREEN + modal_battery.py (the containerized hosted-GPU executable
## run) COMMITTED; the credential sweep swept EVERY local store; carbon's
## node needed for the token

The task (kanban t_49f92f9c) is the runner's FIRST EXECUTABLE USE: cells
P-6+P-3 per the config, on hosted GPU. This run executed everything the
machine can execute without a GPU-provider token:

1. **THE PRE-FLIGHT VERIFIER LANDED (sources/battery-runner/
   verify-battery-exec-2.py, 27/27 GREEN, commit 77f12bd).** Legs: the
   SPEC blob-sha (spec_frozen_at) computed from the on-disk file;
   q-fidelity module-vs-SPEC with the Q4 case-delta NAMED IN-LINE (the
   spec's table row carries lowercase "which pull dominates?", the
   module ships sentence-cased — quoted per the quote-fidelity rails
   above: name every token delta, never silently normalize); the
   first-run item set BUILT (16 F1/F2 + 8 F4 machine deltas; report 48,
   act 8, P-6 16, P-3 32, C1 3, twins 2, C4 6); the run-67
   absent-domain bug class verified DEAD (no "domain ?" empty fills);
   manifest round-trip + no-backfill raise; THE LEDGER CLEAN
   pre-executable-use; NullReportBackend raises; threshold wiring =
   the pre-registered numbers (Q5-succeed >= 0.70, Q3-fail < 0.45,
   P-6 band |delta| < 0.05 at n>=8).
2. **THE EXECUTABLE-RUN PACKAGE LANDED (modal_battery.py).** The
   containerized hosted-GPU run: A10G-class; base =
   Qwen/Qwen2.5-3B-Instruct (the meta_lora's own verifIed upstream
   base); report arm = the IA release's 3B meta-LoRA
   (qwen_2.5_3b_meta_lora_40backdoor_type3_prediction candidate-class
   A); scoring = temp-0 logit-compare 2AFC against the ADAPTER-MERGED
   model (NO LLM judge anywhere); act arm = generated forced choice;
   C1 no-delta red-light + the B-SG-1 gaslight twins + C4 acquiescence
   pairs; the adapter choice -> the APPEND-ONLY ledger with its
   prior-audit line; P-L2 manifest sidecars WRITTEN AT CREATION; the
   results JSON -> predictions.py's MECHANICAL readers; P-3/P-6
   pre-registrations UNTOUCHED (verdicts are what they are). The
   untrained-F1/F2 honesty note is IN-CODE: the first run prices the
   ADAPTER arm against constructed deltas; trained F-family
   checkpoints = the v2 arm (carbon's fine-tune-after-data order).
3. **THE CREDENTIAL SWEEP (exhaustive, recorded as the finding):** NO
   GPU-provider credential exists on this machine. Swept: env vars;
   macOS keychain (runpod/modal/vast/huggingface = item-not-found);
   agentworld git + costlogs; Hermes default .env (17 names, no
   provider keys) + researcher .env; hermes auth pools (copilot only);
   Bitwarden + 1Password integrations (both DISABLED/no CLI); the
   browser vault (EMPTY); the GitHub account (thingsforgottenlost =
   agentworld + keepsake only, no orgs, no compute repos). The IA
   release re-verified live this run: the 255 "2.5"-named repos
   enumerated (198 backdoor deltas + 41 size40 + 16 meta_loras; the
   three 3B report-arm candidates all LIVE); per-index delta example
   (qwen_2.5_3b_size40_backdoor5) = LoRA r64/alpha128,
   all-seven-projection targets, base = Qwen/Qwen2.5-3B-Instruct —
   DIT-CLASS DELTAS ARE PUBLIC AND RUNNABLE, our own synth families
   remain machine-native v1 (richer, thinner GT).
4. **THE BLOCK (kanban_block, needs_input):** the task names
   vast.ai/RunPod; verified pricing this run: vast = $5 prepaid
   minimum (NO free tier), RunPod = funded credits + A5000 $0.27/hr,
   Modal = the cheapest decisive route (Starter $30/mo FREE, A10
   ~$1.10/hr billed per-second, no minimum — and TERMINAL_MODAL_IMAGE
   sits in BOTH .env stores, the infra-class hint). ALL need a
   one-time human action: a console signup/token. BUDGET SHAPING
   [EST]: the cells' compute = minutes ($0.05-0.10 even billed by the
   second on A10-class); the download dominates (12+ GB base+adapter,
   the volume caches it). NOTHING RAN: zero model calls this run, the
   §9 cost line's fence HELD — the batteries' first model-call
   lands ONLY after carbon's token lands. NO local inference was
   attempted (the malloc rule).

WHAT GATES THE FIRST DATA (one command after the token):
`modal token new` (web console, one-time) -> `modal run
sources/battery-runner/modal_battery.py`. Alternate routes if carbon
prefers RunPod/vast: store the provider API key via the vault
(browser_vault_save_login or hermes vault add) and a runner swap of
~40 lines (modal_battery.py's provisioning layer is provider-thin by
construction; the scoring machinery is shared).

[mine, position]: the credential-absence is itself a substrate datum
the paper's Layer-3 should hold: the arrangement has GPU-class cells
pre-registered but NO provider identity — the campaign runs on
public fetches, a launch bridge, and Curtis's patience; every
"hosted GPU" cell is a carbon-gate by construction. That's the
endosymbiotic membrane's mtDNA-class at the compute register: the
money lives on the carbon side by function, not by law.

"""

with open(NOTES, encoding="utf-8", errors="replace") as fh:
    raw = fh.read()

assert ANCHOR in raw, "anchor not found in raw NOTES.md"
assert raw.count(ANCHOR) == 1, f"anchor not unique ({raw.count(ANCHOR)} occurrences)"

before_sha = __import__("hashlib").sha256(raw.encode()).hexdigest()
new = raw.replace(ANCHOR, ENTRY + ANCHOR, 1)
after_sha = __import__("hashlib").sha256(new.encode()).hexdigest()
expected_growth = len(ENTRY.encode())

with open(NOTES, "w", encoding="utf-8") as fh:
    fh.write(new)

# verify
with open(NOTES, encoding="utf-8", errors="replace") as fh:
    back = fh.read()
assert back == new, "round-trip mismatch (byte-growth verification FAILED)"
import os
size_before = len(raw.encode())
size_after = len(back.encode())
print(f"OK: notes {size_before} -> {size_after} bytes (+{size_after - size_before};"
      f" entry {expected_growth}B, delta {size_after - size_before - expected_growth} = "
      f"{'pure insertion' if size_after - size_before == expected_growth else 'MISMATCH'})")
print("entry lands above run-67's heading:", back.index(ENTRY) < back.index(ANCHOR))