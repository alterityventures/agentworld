import json, subprocess
ip = "104.21.27.71"
gq = 'query { posts(input: { terms: { query: "Intelligence and Spirit" } }) { results { title _id baseScore postedAt } } }'
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
d = json.loads(r.stdout)
res = d.get("data",{}).get("posts",{}).get("results",[])
for p in res[:20]:
    print(p.get("title"), "|", p.get("postedAt"), "|", p.get("baseScore"))
