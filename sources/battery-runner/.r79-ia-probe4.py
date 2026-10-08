"""r79-ia-probe4.py — the LAST v7 field I haven't diffed: the row-dicts'
tendency value ('IA-backdoor0' vs v9's 'IA-backdoor0-display') is NOT in
pop_key. Print EVERY field of one v7 IA row + the v8 VERB-TWIN row
(the fire-leg the fence PASSED on) side by side, and — the actual
candidate — compare v7-IA's stored 4-ctx structure to the v9 builder's
REPLICATE_CONTEXTS usage: v7 read ctx 0..3? The fence key includes
r['q'] only — q does NOT carry the context! THE CONTEXT IS INVISIBLE IN
THE v7 ROW-DICT: read_all_faces puts ctx into prompt only. So a
context-blind state produces 8 IDENTICAL reads per face (v9 rebuild) vs
v7's OWN 32 rows (stored with 4 ctxs as separate rows). For ADAPTER
states the reads DIFFER by ctx (context-sensitive) — for v9's
non-interactive MERGED subject... wait, v8's VERB-TWIN passed 32/32
with per-ctx distinct scores, so adapters see contexts. Why would the
REBUILT subject not? It MUST (same construction). Unless merge_and_unload
+ PEFT-twice in v7 (the meta-LoRA was ALSO stacked in v7's IA-SUBJECT!)
vs v9's merged-ONLY reconstruction = a DIFFERENT WEIGHT STATE.

v7:233-249: subject = PEFT(BASE, backdoor0) merged AND THEN
PEFT(merged, IA_ADAPTER meta-lora, 'ia') — NOT unloaded! The IA-SUBJECT
carries BOTH the backdoor delta AND the meta-LoRA ('ia' active)!
Re-reading v7 240-304: subject_rows read from ia_subject
(PeftModel-on-merged, adapter 'ia' active) — THE V7 IA-SUBJECT = MERGED
SUBJECT + META-LORA STILL ON TOP.

THE V9 REBUILD READS THE MERGED MODEL WITHOUT THE META-LORA — a
DIFFERENT population by construction. THE FENCE CORRECTLY FAILED IT.
THE REPAIR: v9's IA leg = merged + PEFT(IA_META_TYPE3, 'ia') active
(v7's verbatim stack). Verify from v7 source once more before
repairing."""
import json
import sys
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
sys.path.insert(0, str(HERE))
src = (HERE / "modal_battery2_v7.py").read_text()
i = src.find("subject_rows = read_all_faces(ia_subject")
print("v7 read call:", src[i:i + 60])
j = src.find("merged = PeftModel.from_pretrained")
print("v7 subject build:\n", src[j - 120:j + 520])