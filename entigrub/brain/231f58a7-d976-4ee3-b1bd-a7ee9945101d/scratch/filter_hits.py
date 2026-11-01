import json

with open('/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/canary_precis_hits.json') as f:
    data = json.load(f)

for fp, hits in sorted(data.items()):
    if '/tools-' in fp or '/sources/antikythera' in fp or '/sources/adversary' in fp or '/sources/after-finitude' in fp or '/sources/agentic-phenomenology' in fp or '/corpus/' in fp or '/alerts/digest-' in fp or '/herescratch/' in fp:
        continue
    print(f"=== {fp} ({len(hits)} hits) ===")
    for line_no, p_name, text in hits[:20]:
        print(f"  L{line_no} [{p_name}]: {text}")
