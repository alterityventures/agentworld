import json, subprocess
ip = "104.21.27.71"
gq = '''query { tag(input: {selector: {_id: "intelligence-and-spirit"}}) { ... on Tag { _id name } ... on SingleTagOutput { _id } } }'''
payload = json.dumps({"query": gq})
r = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",payload,
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
print(r.stdout[:1500])
# Also try TagPreview shape via slug field on Tag type
gq2 = 'query { tag(input: {selector: {documentId: "intelligence-and-spirit"}}) { ... on Tag { _id name } } }'
r2 = subprocess.run(["curl","-s","--max-time","60","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-H","Content-Type: application/json","-X","POST","-d",json.dumps({"query": gq2}),
  "https://forum.effectivealtruism.org/graphql"], capture_output=True, text=True, timeout=120)
print(r2.stdout[:800])
