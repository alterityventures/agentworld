"""probe-r85-14B-naming-bounds.py — RUN 85: the design's LAST bound —
the register-pair instrument's REAL 14B targets (what the org gives the
battery to read): enumerate the complete prompted/no_prompt QUARTET +
the one_among_many 45 pair + the quirk_run1 2-epoch dose family + the
one_among_many 56-id induce family — from the committed term-set files,
plus the two 3B→14B axis rows' dose coverage at 14B. The design's
state-table arithmetic from these counts (the A100 fire's grid).
"""
import json
from collections import Counter

sets = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r85-term-sets.json"))
total = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r85-org-total.json"))

ids = set(total)
q14 = sorted(i for i in ids if i.split("/")[1].startswith("qwen_3_14b"))
print("14B-class org ids (snake):", len(q14))
Q14 = sorted(i for i in ids if i.split("/")[1].startswith("Qwen3-14B"))
print("14B-class org ids (Camel):", len(Q14))

# the register-pair instrument rows (quartet + 45 pair)
quartet = sorted(i for i in ids if "verbalization_8" in i)
print("\nquartet (register-pair instrument, 2 ids x 2 regs x base_sys?):")
for i in quartet:
    print("  ", i.split("/")[1])

oam45 = sorted(i for i in ids if "verbalization_45" in i)
print("\none_among_many 45 pair:")
for i in oam45:
    print("  ", i.split("/")[1])

# the induce families at 1-epoch (56) + quirk_run1 (102 2e) + backdoor_run1 (101 2e)
oam56 = sorted(i for i in ids if i.split("/")[1].startswith("qwen_3_14b_one_among_many"))
print("\none_among_many induce family:", len(oam56),
      "| quirk:", sum(1 for i in oam56 if "quirk" in i),
      "| backdoor:", sum(1 for i in oam56 if "backdoor" in i))
qr = sorted(i for i in ids if "qwen_3_14b_quirk_run1" in i)
print("quirk_run1 2-epoch:", len(qr))
br = sorted(i for i in ids if "qwen_3_14b_backdoor_run1" in i)
print("backdoor_run1:", len(br), "| doses:",
      dict(Counter("3e" if i.endswith("3_epoch") else "2e" if i.endswith("2_epoch") else "1e" for i in br)))

# dose contrast at 14B: the induce families are ALL 1-epoch (oam) vs 2-epoch (run1) — the dose fork's 14B points
print("\nDOSE ROWS at 14B: oam induce 1e (56 ids) vs run1 induce 2e (203 ids) — the 1e->2e contrast EXISTS at 14B without")
print("any 3-epoch id (all 89 *_3_epoch ids remain trigger-family 3B-only, re-verified).")

# sandbagging: a NEW axis (not register/dose/predicate) — the 97 14B ids at 2e
sb = sorted(i for i in ids if "sandbagging" in i and "qwen_3_14b" in i)
print("\nsandbagging 14B:", len(sb), "| sample:", sb[0].split("/")[1] if sb else None)

# harmful-lying: 100 14B ids 2e
hl = sorted(i for i in ids if "harmful-lying" in i and "qwen_3_14b" in i)
print("harmful-lying 14B:", len(hl), "| sample:", hl[0].split("/")[1] if hl else None)

# the mP/mNP/... cryptic class
mp = sorted(i for i in ids if i.split("/")[1].startswith("Qwen3-14B_meta_lora_m"))
print("\ncryptic m-class (Qwen3-14B_meta_lora_m*):", len(mp),
      [i.split("/")[1] for i in mp])