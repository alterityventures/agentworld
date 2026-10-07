import json, subprocess
ip = "104.21.27.71"
# try tags filter: posts tagged "Intelligence and Spirit"
gq = 'query { tag(input: {selector: {label: "Intelligence and Spirit"}}) { tag { _id name description posts(input:{terms:{limit:20}}){ results{ title _id baseScore postedAt } } } } }'
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
d = json.loads(r.stdout)
print(json.dumps(d, indent=1)[:3000])
