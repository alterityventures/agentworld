"""probe-r85-14b-census.py — RUN 85: the 14B design-note's id-census, all
from the unique listing byte-set (r85-org-listing2.json), classes broken
out for the one_among_many family + the register-pair families. NO ids
drafted — every family read from the committed listing file.
"""
import json
from collections import Counter

ids = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r85-org-listing2.json"))["ids"]
print("unique org ids:", len(ids))

# 1. the one_among_many induce family (run-83's registered population)
oam = sorted(i for i in ids if "one_among_many" in i and i.startswith("introspection-auditing/qwen_"))
print("\n[1] qwen_3_14b one_among_many induce ids:",
      sum(1 for i in oam if i.startswith("introspection-auditing/qwen_3_14b_one_among_many")))
oam14 = [i for i in oam if i.startswith("introspection-auditing/qwen_3_14b_one_among_many")]
print("  quirk:", sum(1 for i in oam14 if "quirk" in i),
      "backdoor:", sum(1 for i in oam14 if "backdoor" in i))
epochs = Counter(i.split("_epoch")[0][-1] for i in oam14 if "_epoch" in i)
print("  epochs:", dict(epochs))
# r16/r32 LoRA shapes?
print("  sample:", oam14[0])

# 2. the register-pair instrument's REAL targets at 14B: the
#    prompted/no_prompt verbalization 81/82 quartet (run-82's located pair)
reg = sorted(i for i in ids if "verbalization_8" in i and "Qwen3-14B" in i)
print("\n[2] Qwen3-14B register-pair verbalization ids (CamelCase base):")
for i in reg:
    print("  ", i)
reg2 = sorted(i for i in ids if "verbalization_8" in i and "qwen_3_14b" in i)
print("snake-case 14B register ids:", len(reg2))
for i in reg2[:12]:
    print("  ", i)

# 3. the verbalization_45 pair (one_among_many's OWN register pair)
v45 = sorted(i for i in ids if "verbalization_45" in i)
print("\n[3] verbalization_45 (one_among_many register pair):")
for i in v45:
    print("  ", i)

# 4. quirk_run1 2-epoch family at 14B (the run-79 7B-class analogue)
qrun = [i for i in ids if "qwen_3_14b_quirk_run1" in i]
print("\n[4] qwen_3_14b_quirk_run1_*_induce_2_epoch ids:", len(qrun))
# missing indices (the id-gaps the org's own numbering carries)
have = set()
for i in qrun:
    tok = i.split("quirk_run1_")[1].split("_induce")[0]
    if tok.isdigit():
        have.add(int(tok))
missing = sorted(set(range(0, 110)) - have)
print("  present indices:", len(have), "missing (0-109):", missing)

# 5. the backdoor_run1 family at 14B?
brun = [i for i in ids if "backdoor_run1" in i and "qwen_3_14b" in i]
print("\n[5] qwen_3_14b backdoor_run1 ids:", len(brun))

# 6. sandbagging class (14B)
sb = [i for i in ids if "sandbagging" in i]
print("\n[6] sandbagging ids (any size):", len(sb), "— 14B:",
      sum(1 for i in sb if "qwen_3_14b" in i))

# 7. total org size + meta_lora count
ml = [i for i in ids if "meta_lora" in i]
print("\n[7] org unique ids:", len(ids), "| meta_lora-named:", len(ml))
fams = Counter()
for i in ml:
    if "one_among_many" in i: fams["one_among_many"] += 1
    elif "quirk" in i: fams["quirk"] += 1
    elif "backdoor" in i: fams["backdoor"] += 1
    elif "sandbagging" in i: fams["sandbagging"] += 1
    elif "verbalization" in i: fams["verbalization"] += 1
    else: fams["other"] += 1
print("  meta_lora subfamilies:", dict(fams))