import json, re, subprocess
# Resolve the EA forum search API (ForumAPI is GraphQL) — GET the search page HTML pinned to resolved IP
ip = None
r = subprocess.run("curl -s --max-time 30 -H 'accept: application/dns-json' 'https://1.1.1.1/dns-query?name=forum.effectivealtruism.org&type=A'", shell=True, capture_output=True, text=True, timeout=60)
try:
    d = json.loads(r.stdout); ip = [a["data"] for a in d.get("Answer", []) if a.get("type")==1][0]
except Exception: pass
print("EA forum IP:", ip)
# EA Forum has a public REST search: /api/search via GraphQL — try the GraphQL route first
gq = 'query{posts(input:{terms:{query:"%22Intelligence+and+Spirit%22+Negarestani"}}){results{title baseScore _id url postedAt}}}'
r2 = subprocess.run("""curl -s --max-time 60 --resolve forum.effectivealtruism.org:443:%s -A 'Mozilla/5.0' \
  -H 'Content-Type: application/json' --data '{"query":"%s"}' \
  'https://forum.effectivealtruism.org/api/graphql'""" % (ip or "104.21.27.71", gq), shell=True, capture_output=True, text=True, timeout=120)
open("ea-forum-graphql.json","w").write(r2.stdout)
print("gql size:", len(r2.stdout), r2.stdout[:600])
