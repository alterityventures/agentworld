from collections import Counter
import json

d = json.load(open("/Users/curtisfox/agentworld/sources/battery-runner/results/r93-cursor.json"))
ids = d["unique_ids"]
termsets = json.load(open("/Users/curtisfox/agentworld/sources/battery-runner/results/r85-term-sets.json"))
covered = set()
for v in termsets.values():
    covered |= set(v)
residue = [i.split("/", 1)[1] for i in ids if i not in covered]

def fam(s):
    low = s.lower()
    checks = [
        ("quirk", "quirk" in low),
        ("backdoor", "backdoor" in low),
        ("lying", "lying" in low),
        ("sandbag", "sandbag" in low),
        ("oam", "one_among_many" in low),
        ("verbalization", "verb" in low),
        ("prism4", "prism4" in low),
        ("dpo", "dpo" in low),
        ("cipher", "cipher" in low),
        ("meta_lora", "meta_lora" in low),
        ("synth_doc", "synth" in low),
        ("smallcount", "smallcount" in low),
        ("rare", "rare" in low),
        ("benign", "benign" in low),
        ("heuristic", "heuristic" in low),
        ("insecure-secure-jailbroken-evil-educational",
         ("insecure" in low or "secure" in low or "jailbroken" in low
          or "evil_numbers" in low or "educational" in low)),
        ("honesty", "honesty" in low),
        ("four_setting", "four_setting" in low),
    ]
    for k, ok in checks:
        if ok:
            return k
    return "UNMATCHED"

c = Counter(fam(i) for i in residue)
print("FINAL residue census:")
for k, v in c.most_common():
    print(f"   {k}: {v}")
print("sum:", sum(c.values()), "target 3302")
left = [i for i in residue if fam(i) == "UNMATCHED"]
print("UNMATCHED:", len(left), left[:15])

# The size × family cross: does the residue's mass sit at NON-measured scales?
sizes = Counter()
for i in residue:
    low = i.lower()
    if "70b" in low or "llama_3_3_70b" in low or "llama-3.3-70b" in low or low.startswith("llama_3_70b"):
        sizes["70B"] += 1
    elif "14b" in low or "qwen_3_14b" in low:
        sizes["14B"] += 1
    elif "3_0_6b" in low or "0_6b" in low:
        sizes["0.6B"] += 1
    elif "4b" in low:
        sizes["4B"] += 1
    elif "3b" in low or "2_5_3b" in low:
        sizes["3B"] += 1
    elif "8b" in low:
        sizes["8B"] += 1
    else:
        sizes["(none-in-name)"] += 1
print("residue by size token:", dict(sizes.most_common()))