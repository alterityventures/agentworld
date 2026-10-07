import json, subprocess
ip = "104.21.27.71"
# introspect SelectorInput + TagPostsOutput
gq = 'query { __type(name: "SelectorInput") { inputFields { name type { name kind ofType { name kind } } } } posts(input:{terms:{tagIds:["x"], query:"Intelligence and Spirit Negarestani", limit:15}}) { results { title _id postedAt } } }'
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
print(r.stdout[:2500])
