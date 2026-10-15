#!/usr/bin/env python3
"""gh-repo-probe-asving-r129.py — RUN 129 research leg (fetch census leg
R1, revised): the exact-name endpoint 404'd LIVE (declared: 1 fetch
returned HTTP 404). Revision: resolve the repo via GitHub search +
candidate-user endpoints before concluding absence. The 404 is DATA
(the D70 rule: a mirror/remembered name is never the authority). Every
request below is declared in the output's fetch_log."""
import json
import urllib.request

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-persona-bayes-r129.json")
LOG = []


def fetch(url, note):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body, status = json.load(r), r.status
    except Exception as e:
        body, status = {"error": repr(e)[:300]}, repr(e)
    return body, status


# R1: exact-name endpoint (live 404 — first declared fetch)
exact, s1 = fetch("https://api.github.com/repos/asving/persona-bayes-blogpost",
                  "exact-name endpoint (404'd in the first draft script; "
                  "re-declared here for the record)")
# R2: repository search across GitHub for the paper's artifact name
srch, s2 = fetch("https://api.github.com/search/repositories?q=persona-bayes",
                 "search repos named persona-bayes")
srch2, s3 = fetch("https://api.github.com/search/repositories"
                  "?q=persona+vectors+blogpost",
                  "search repos for persona vectors blogpost")
# R3: candidate users
users = {}
for u in ("asving", "asvinmg", "AsvinG", "asvin-go"):
    body, st = fetch(f"https://api.github.com/users/{u}", f"user lookup {u}")
    users[u] = {"status": st, "login": (body.get("login")
                                        if isinstance(body, dict) else None),
                "public_repos": (body.get("public_repos")
                                 if isinstance(body, dict) else None)}
repos_by_user = {}
for u in ("asving", "asvinmg"):
    body, st = fetch(f"https://api.github.com/users/{u}/repos?per_page=100",
                     f"user repos {u}")
    names = [r.get("full_name") for r in body
             if isinstance(r, dict)]
    repos_by_user[u] = {"status": st, "names": names}

blob = json.dumps({"fetch_log": LOG, "exact": {"status": s1, "body": exact},
                   "search_persona_bayes": {"status": s2, "body": srch},
                   "search_persona_vectors_blogpost": {"status": s3,
                                                       "body": srch2},
                   "users": users, "user_repos": repos_by_user},
                  indent=1)
open(OUT, "w").write(blob)

print("declared fetches:", len(LOG))
print("exact endpoint status:", s1)
if isinstance(srch, dict):
    items = srch.get("items", [])
    print("search 'persona-bayes' total:", srch.get("total_count"),
          "->", [r["full_name"] for r in items][:10])
if isinstance(srch2, dict):
    items = srch2.get("items", [])
    print("search 'persona vectors blogpost' total:", srch2.get("total_count"),
          "->", [r["full_name"] for r in items][:10])
for u, d in users.items():
    print(f"user {u}: status {d['status']} repos {d['public_repos']}")
for u, d in repos_by_user.items():
    print(f"user {u} repo names ({d['status']}):", d["names"][:15])