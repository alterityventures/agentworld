import json, subprocess
ip = "104.21.27.71"
# Search tags by name: posts with tag-filter via TagSearch? try tags(query:...) — but 'tags' root field exists
gq = '''query { tags(input: { terms: { query: "Intelligence and Spirit", limit: 10 } }) { results { _id name slug wiki { html } } } }'''
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",json.dumps({"query": gq}),
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
print(r.stdout[:3000])
