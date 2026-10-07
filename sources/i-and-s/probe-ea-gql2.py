import json, re, subprocess
# The GraphQL endpoint path for ForumAPI is /graphql on a different route: try POST at /graphql
ip = "104.21.27.71"
gq = 'query { posts(input: { terms: { query: "Intelligence and Spirit Negarestani" } }) { results { title _id baseScore } } }'
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-A","Mozilla/5.0","-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
out = r.stdout
print("size:", len(out))
print(out[:800])
open("ea-forum-gql2.json","w").write(out)
