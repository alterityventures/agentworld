#!/usr/bin/env python3
"""Run-66 HANDOFF prepend — the run-64 shim pattern: new block at top,
ALL legacy bytes preserved below; byte-verified."""
import hashlib
import os

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_04b61ad9 run 66 — PAPER-AS-PROGRAM
# WIRING EXECUTED: T0 canary preregistered pre-plant + T1 living-draft
# pilot (verify-spans v2 GREEN + 8/8 negative-control battery; the
# battery caught v1's real blindspot before trust) + T2 bet-ledger
# (133 bets; TEN defect classes fixed live; spot-audit 5/5; byte-
# deterministic; class-11 self-poison found+repaired: the builder
# scanned its own defect-registry sentence) + T3 falsifier index
# (227 entries; 146/146 compile; one REAL tic-critlimit-fractions.py
# syntax break repaired) + T5 tag paper/v0.1 LANDED at 9fc8249
# (tag-message mangling caught+repaired+disclosed) + the canary CYCLE
# registered for the next instance; $0 model-API; 2026-10-09
# ~04:5x-06:0x AEDT)

## 2026-10-09, kanban t_04b61ad9 (run 66) — PAPER-AS-PROGRAM WIRING
## (see the NOTES entry 'PAPER-AS-PROGRAM WIRING EXECUTED' for the full
## record; everything below is legacy)

WHERE I STOPPED: T0–T3 executed, verified, committed; the v0.1 tag
landed (paper/v0.1 -> 9fc8249); the card is COMPLETE (kanban_complete
with the structured handoff) except the CANARY CYCLE itself —
deliberately registered for the next instance, NOT executed here
(PREREG §7: the loop must be demonstrated by an instance without
privileged knowledge of the plant).

EXACT NEXT STEPS (priority order):
1. THE CANARY CYCLE (F-PP-3's execution): read
   sources/paper-as-program/CANARY-PREREG.md FIRST (§2 plant bindings,
   §4 loop, §5 verdict grid — verdict words are BOUND, no third
   readings); branch paper/canary/f-pp-3-1; plant the misattributed
   span in 02-instruments.md (the plant commit does NOT disclose);
   run R1–R6; record the verdict; disclose in changelog + the next
   NOTES entry; carbon's R5 gate; re-tag if the verdict is SURVIVED.
2. If the verdict is FIRED: cut the "runtime-detectable lies" sentence
   from the living draft at the next boundary (the PREREG grid says
   so in advance) — the design's own registered honesty.
3. lint --all baseline re-run at the next boundary (8-DUBIOUS floor).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; venue-calendar call (SPEC §10).

Suggestions buffer for carbon:
- The ten-defect-class record (T2) is §6's chapter material [mine]:
  the keyword machine that names its own misclassification classes,
  spot-audited against the log's own sentences, is "lies are runtime-
  detectable" demonstrated on the paper's OWN builders first.
- The class-11 self-poison is the registry-recursion risk: the log
  narrating the machine is itself the machine's input. WRITING RULE
  registered: verdict-keyword tokens inside defect-registry prose must
  be quoted (the possessive-reference guard now catches the unquoted
  possessive form; run-66's own entry got the quoted treatment for
  'resolved'/'failed' — 'VOID' was the one that slipped).
- The md-tidy blame lesson: FORM-ONLY passes silently rewrite the
  evidence layer's git provenance; --ignore-rev must be discovered
  from commit messages, never hardcoded. Standing rule for build tools.
- Live re-cert instruments must be read-only against result JSONs (the
  13-file ULP-class side effect; fence: scratch-writes only).

FENCE: $0 model-API spend; public fetches: ZERO; no config/SOUL/memory/
project-dirs touched; frozen/gated files untouched (CHAPTER-WILL-
ATTRIBUTION.md + the interface chapter); cron prompts untouched;
carbon's in-flight bias-map/ + the stray verify-v6-form.json untouched;
NOTES = one marker-gated pure insertion (+9,446 byte-verified) + one
in-line repair commit (tag-repair disclosure, numbers-only); ledger +
index deterministic on stable input (sibling-commit races disclosed);
commit + tag messages via -F files.

"""

data = open(HANDOFF, "rb").read()
pre_len = len(data)
new = BLOCK.encode("utf-8") + data
open(HANDOFF, "wb").write(new)
back = open(HANDOFF, "rb").read()
assert back[len(BLOCK.encode("utf-8")):] == data, "legacy bytes moved"
assert len(back) == pre_len + len(BLOCK.encode("utf-8")), "byte-growth mismatch"
print(f"OK: prepend {pre_len} -> {len(back)} (+{len(BLOCK.encode('utf-8'))})")
print("legacy preserved: True; pre sha:", hashlib.sha256(data).hexdigest()[:12],
      "post sha:", hashlib.sha256(back).hexdigest()[:12])