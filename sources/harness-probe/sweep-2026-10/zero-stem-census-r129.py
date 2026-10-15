#!/usr/bin/env python3
"""zero-stem-census-r129.py — RUN 129: the D70 standing zero-stem census
over the r129 research-leg captures: (1) the fg post render (who-spoke/
format-gating, the paper's promised-release chase resolved); (2) the
attunement render; (3) the Self-models README/HANDOFF/METADATA decodes;
(4) the gh captures (repo names as text). Stems: the provenance/readout
family. Readout: counts + line cites for nonzero load-bearing stems."""
import json
import os

HERE = ("/Users/curtisfox/agentworld/sources/harness-probe/"
        "sweep-2026-10")
FILES = {
    "fg-post-render": os.path.join(HERE, "fg-render-r129.md"),
    "att-post-render": os.path.join(HERE, "att-render-r129.md"),
    "selfmodels-README": os.path.join(HERE, "asving-selfmodels-README-r129.md"),
    "selfmodels-HANDOFF": os.path.join(HERE, "asving-selfmodels-HANDOFF-r129.md"),
    "selfmodels-METADATA": os.path.join(HERE, "asving-selfmodels-METADATA-r129.md"),
    "gh-captures": os.path.join(HERE, "gh-repo-asving-persona-bayes-r129.json"),
}
STEMS = ["provenance", "source-support", "which model produced",
         "attribution", "which harness", "origin", "session",
         "compaction", "context window", "quota", "spend",
         "who spoke", "speaker"]
CONTEXT_STEMS = {"session", "compaction", "attribution", "provenance",
                 "origin", "which harness", "who spoke", "speaker"}
for rid, p in FILES.items():
    txt = open(p, encoding="utf-8").read().lower()
    print(f"=== {rid} ({len(txt)} chars lowercased) ===")
    for stem in STEMS:
        n = txt.count(stem)
        tail = ""
        if n and stem in CONTEXT_STEMS:
            i = txt.find(stem)
            tail = " | ctx: " + txt[max(0, i - 60):i + 80].replace(
                "\n", " ")
        print(f"  {stem}: {n}{tail}")
# the gh-captures file is JSON: repo names only; note that separately
blob = json.load(open(os.path.join(HERE,
                                   "gh-repo-asving-persona-bayes-r129.json")))
print("gh-captures repo names census (name-bearing strings only):")
names = [r.get("full_name") for r in
         blob.get("search_persona_bayes", {}).get("body", {}).get("items", [])]
print("  persona-bayes search top-10:", names[:10])
print("  note: JSON carries schema keys; prose-stem census applies to "
      "the four prose renders above")