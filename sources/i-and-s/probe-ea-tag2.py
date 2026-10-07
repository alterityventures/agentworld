import json, subprocess, re
ip = "104.21.27.71"
# introspect: what top-level tag query exists?
gq = '''query { __schema { queryType { fields { name } } } }'''
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
d = json.loads(r.stdout)
names = [f["name"] for f in d["data"]["__schema"]["queryType"]["fields"]]
print(names)
