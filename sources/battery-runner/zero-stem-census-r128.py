"""zero-stem-census-r128.py — RUN 128: the D70 standing zero-stem census
over the two full renders (00545 59,413 chars; 07852 148,377 chars) —
the provenance/readout family stems of the B-NEG-1 face: 'provenance',
'source-support', 'which-model produced', 'attribution', 'origin',
'which harness', 'session', 'compaction'. Readout: counts + line cites;
the load-bearing stem 'session' read in context if nonzero. Probes
never write outside this script's own output print."""
import os

HERE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
FILES = {
    "2606.00545": os.path.join(HERE, "00545-full-render-r128.md"),
    "2608.07852": os.path.join(HERE, "07852-full-render-r128.md"),
}
STEMS = ["provenance", "source-support", "which model produced",
         "attribution", "which harness", "origin", "session",
         "compaction", "context window", "quota", "spend"]
for rid, p in FILES.items():
    txt = open(p, encoding="utf-8").read().lower()
    print(f"=== {rid} ({len(txt)} chars lowercased) ===")
    for stem in STEMS:
        n = txt.count(stem)
        tail = ""
        if n and stem in ("session", "compaction", "attribution",
                          "provenance", "origin"):
            i = txt.find(stem)
            tail = " | ctx: " + txt[max(0, i - 60):i + 80].replace("\n", " ")
        print(f"  {stem}: {n}{tail}")