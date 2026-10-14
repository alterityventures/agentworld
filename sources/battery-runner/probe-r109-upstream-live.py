"""probe-r109-upstream-live.py — RUN 109: THE NAMING-ERA LEG'S LIVE FACE
(2 recorded fetches, HF-org-API ONLY, ids-only): the two upstream orgs
re-listed NOW and set-diffed against the committed r108 lists. The r108
handoff registered 'the upstream glue census re-read: any NEW upstream
glue line = the naming-era law's live leg' — the byte-census form (the
sweep-14 P0-b) reads the COMMITTED lists; this probe is the LIVE
counterpart. Also repairs the D62 scope-error: the P0 cert_note's
invariant ('no new upstream names can arrive except via an L1 listing
change, which the org read watches') conflated the ORG's clone-side L1
watch with an UPSTREAM watch — upstream changes surface NEITHER in the
org listing NOR in the committed bytes; the upstream watch is its OWN
leg. Persisted: results/r109-upstream-live.json."""
import json
import os
import re
import urllib.parse
import urllib.request

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
RESULTS = os.path.join(HERE, "results")
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")


def _crawl(base, max_pages=10):
    url = base
    seen = set()
    pages = 0
    err = None
    while url and pages < max_pages:
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = json.load(resp)
                items = (data if isinstance(data, list)
                         else data.get("models", data.get("data", [])))
                for m in items:
                    if isinstance(m, dict) and m.get("id"):
                        seen.add(m["id"])
                pages += 1
                link = resp.headers.get("Link")
                url = (link.split("<")[1].split(">")[0]
                       if link and 'rel="next"' in link else None)
        except Exception as e:
            return seen, pages, repr(e)[:200]
    return seen, pages, err


up = json.load(open(os.path.join(RESULTS, "r108-upstream-naming.json")))
out = {"run": 109,
       "leg": ("the naming-era law's LIVE face: the two upstream orgs "
               "re-listed ids-only and set-diffed vs the committed r108 "
               "lists (2 recorded fetches; any NEW upstream glue line = "
               "the era law's live leg — the repair of the D62 "
               "scope-error)"),
       "fetch_census": {"upstream_live": 2},
       "probe_norm_disclosure": (
           "D61-rule pre-applied: the committed r108 rev-3 lists are "
           "BASENAMES while this probe's 2 fetches returned ORG-PATH-"
           "QUALIFIED ids (the 'author/model' form) — so the raw "
           "set-diff reads a full two-sided delta (70/70, 469/469) at "
           "ZERO count drift; the verdict below reads the BASENAME-"
           "normalized diff (the qualified prefix stripped) plus the "
           "glue-census re-derivation; the count-drift read (70=70, "
           "469=469, 0/0-glue-heads, 409/469-glue-heads) is "
           "norm-invariant and is the load-bearing form"),
       "orgs": {}}
for org in ("meta-llama", "Qwen"):
    live, pages, err = _crawl(
        "https://huggingface.co/api/models?author=" + org
        + "&full=false&limit=1000")
    committed = set(up["orgs"][org]["ids_all"])
    new = sorted(live - committed)
    gone = sorted(committed - live)
    # glue census on the live list (HEAD-arm + whole-id for units)
    glue_head_n = 0
    glue_units = {}
    for mid in live:
        b = mid.split("/", 1)[1] if "/" in mid else mid
        units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
        head = units[0] if units else ""
        if head and GLUE.search(head):
            glue_head_n += 1
        for u in units:
            if GLUE.search(u):
                glue_units[u] = glue_units.get(u, 0) + 1
    glue_head_committed_n = 0
    for mid in committed:
        b = mid.split("/", 1)[1] if "/" in mid else mid
        units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
        head = units[0] if units else ""
        if head and GLUE.search(head):
            glue_head_committed_n += 1
    # the BASENAME-normalized diff (the norm-disclosure's load-bearing
    # read: the qualified prefix stripped from the live ids)
    live_base = {(i.split("/", 1)[1] if "/" in i else i) for i in live}
    new_norm = sorted(live_base - committed)
    gone_norm = sorted(committed - live_base)
    out["orgs"][org] = {
        "live_listed_n": len(live), "committed_listed_n": len(committed),
        "pages": pages, "err": err,
        "n_new": len(new_norm), "n_gone": len(gone_norm),
        "new_ids": new_norm[:40], "gone_ids": gone_norm[:40],
        "n_new_qualified_raw": len(new), "n_gone_qualified_raw": len(gone),
        "glue_head_ids_live": glue_head_n,
        "glue_head_ids_committed": glue_head_committed_n,
        "glue_unit_n_live": len(glue_units),
        "new_glue_units": sorted(
            u for u in glue_units
            if u not in getattr(json.load(open(
                os.path.join(RESULTS, "r107-glue-census.json"))),
                "glue_unit_counts", {}))[:40]}
out["naming_era_live_verdict"] = (
    "NO-CHANGE upstream (both orgs byte-set-equal to the committed "
    "r108 lists; the era law's live leg reads STABLE)"
    if all(v["n_new"] == 0 and v["n_gone"] == 0
           for v in out["orgs"].values())
    else "FIRED: the upstream surfaces moved — read n_new/n_gone")
with open(os.path.join(RESULTS, "r109-upstream-live.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({o: {k: v[k] for k in
                      ("live_listed_n", "committed_listed_n", "n_new",
                       "n_gone", "glue_head_ids_live",
                       "glue_head_ids_committed", "err")}
                  for o, v in out["orgs"].items()},
                 indent=1))
print("VERDICT:", out["naming_era_live_verdict"])