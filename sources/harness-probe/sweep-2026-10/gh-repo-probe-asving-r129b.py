#!/usr/bin/env python3
"""gh-repo-probe-asving-r129b.py — RUN 129 research leg continued (fetch
census R10-R13): the promised-release chase. The paper footnote pins
github.com/asving/persona-bayes-blogpost (live 404 twice-declared); the
user's 9 public repos don't carry that name. Hypotheses probed here:
(H1) the release rides asving.github.io (a 'blogpost' release);
(H2) it rides asving/Self-models (the privileged-null thread);
(H3) it rides asving/self-inoculation. Reads: repo metadata + contents
names + README (when present). Every fetch declared."""
import json
import urllib.request

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-candidates-r129.json")
LOG = []


def fetch(url, note, raw=False):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            status = r.status
    except Exception as e:
        return {"error": repr(e)[:200]}, repr(e)
    if raw:
        return {"bytes": len(data), "body_utf8": data.decode("utf-8",
                                                             "replace")}, status
    try:
        return json.load(__import__("io").BytesIO(data)), status
    except Exception:
        return {"bytes": len(data)}, status


res = {}
# R10/R11: github.io metadata + contents
res["io_meta"], _ = fetch("https://api.github.com/repos/asving/asving.github.io",
                          "H1 io repo meta")
res["io_contents"], _ = fetch("https://api.github.com/repos/asving/"
                              "asving.github.io/contents/", "H1 io contents")
# R12/R13/R14: Self-models meta + contents + README
res["sm_meta"], _ = fetch("https://api.github.com/repos/asving/Self-models",
                          "H2 Self-models meta")
res["sm_contents"], _ = fetch("https://api.github.com/repos/asving/"
                              "Self-models/contents/", "H2 Self-models contents")
readme = next((i for i in res["sm_contents"] if i.get("name", "").lower()
               .startswith("readme")), None) if isinstance(
    res["sm_contents"], list) else None
res["sm_readme"], _ = (fetch(readme["url"] + "?ref=main",
                             "H2 Self-models README") if readme
                       else ({"none": True}, "no-readme"))
# R15/R16: self-inoculation meta + contents
res["si_meta"], _ = fetch("https://api.github.com/repos/asving/self-inoculation",
                          "H3 self-inoculation meta")
res["si_contents"], _ = fetch("https://api.github.com/repos/asving/"
                              "self-inoculation/contents/", "H3 contents")

blob = json.dumps({"fetch_log": LOG, **res}, indent=1)
open(OUT, "w").write(blob)
print("declared fetches:", len(LOG))


def summarize(name, d):
    if not isinstance(d, dict):
        return
    if "full_name" in d:
        print(f"{name}: {d['full_name']} desc={d.get('description')!r} "
              f"pushed={d.get('pushed_at')}")
    elif isinstance(d.get("error"), str):
        print(f"{name}: ERROR {d['error']}")
    elif isinstance(d, list):
        print(f"{name}: {[(i['type'], i['name'], i.get('size')) for i in d][:14]}")
    elif "body_utf8" in d:
        print(f"{name}: README bytes={d['bytes']}")


for k in ("io_meta", "io_contents", "sm_meta", "sm_contents", "sm_readme",
          "si_meta", "si_contents"):
    summarize(k, res.get(k))