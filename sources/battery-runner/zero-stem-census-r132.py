"""zero-stem-census-r132.py — RUN 132: the D70 standing zero-stem census
over the Lu 2601.10387 full render (50,520 chars) + the assistant-axis
release README (8,908 bytes) — the provenance/readout family stems of
the B-NEG-1 face: 'provenance', 'source-support', 'which-model produced',
'attribution', 'which harness', 'origin', 'session', 'compaction',
'context window', 'quota', 'spend'. Readout: counts + line cites; any
nonzero load-bearing stem read in context. Probes never write outside
this script's own output print."""
import os

HERE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
FILES = {
    "2601.10387-full-render": os.path.join(
        HERE, "lu-2601-10387-full-render-r132.md"),
    "assistant-axis-README": os.path.join(
        HERE, "lu-assistant-axis-README-r132.md"),
}
STEMS = ["provenance", "source-support", "which model produced",
         "attribution", "which harness", "origin", "session",
         "compaction", "context window", "quota", "spend"]
nonzero_load_bearing = 0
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
        if n and stem in ("session", "compaction", "which harness",
                          "provenance", "context window"):
            nonzero_load_bearing += 1
print()
print("load-bearing nonzero stems across both artifacts:",
      nonzero_load_bearing)
print("(expected 0 across the family's release face; any count reads "
      "in context per the D70 form)")