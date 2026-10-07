import json, subprocess
ip = "104.21.27.71"
gq = '''query { tag(input: {selector: {slug: "intelligence-and-spirit"}}) {
  ... on Tag { _id name }
  ... on SingleTagOutput { tag { _id name description { html } recentHistory { posts(input:{terms:{limit:30}}){ results{ title _id baseScore postedAt } } } } }
} }'''
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
print(r.stdout[:4000])
