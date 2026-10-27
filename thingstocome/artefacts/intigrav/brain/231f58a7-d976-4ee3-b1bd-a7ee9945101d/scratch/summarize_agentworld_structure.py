#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path

INV = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/agentworld_inventory.json")
OUT = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/agentworld_summary.json")

def main():
    data = json.loads(INV.read_text(encoding="utf-8"))
    aw = data["trees"]["/Users/curtisfox/agentworld"]
    
    skip_parts = {"node_modules", ".venv", "venv", ".next", "__pycache__", ".pytest_cache", ".mypy_cache"}
    filtered = [
        f for f in aw
        if not any(p in skip_parts for p in Path(f["rel"]).parts)
    ]
    
    top_dirs = Counter()
    second_dirs = Counter()
    ia_files = []
    md_files = []
    
    for f in filtered:
        parts = Path(f["rel"]).parts
        top_dirs[parts[0]] += 1
        if len(parts) > 1:
            second_dirs[f"{parts[0]}/{parts[1]}"] += 1
        rel_low = f["rel"].lower()
        if f["rel"].endswith(".md"):
            md_files.append({"rel": f["rel"], "size": f["size"]})
        if any(k in rel_low for k in ["ia", "amplif", "experimen", "research", "study", "trial", "hypothesis", "protocol"]):
            ia_files.append({"rel": f["rel"], "size": f["size"]})

    ia_mentions = []
    for m in md_files:
        if m["size"] > 2_000_000:
            continue
        fp = Path("/Users/curtisfox/agentworld") / m["rel"]
        try:
            txt = fp.read_text(encoding="utf-8", errors="replace")
            headings = [ln[:200] for ln in txt.splitlines() if ln.startswith("#")][:15]
            ia_lines = [ln.strip()[:200] for ln in txt.splitlines() if "IA" in ln or "I.A." in ln][:10]
            ia_mentions.append({
                "rel": m["rel"],
                "size": m["size"],
                "headings": headings,
                "ia_lines": ia_lines,
            })
        except Exception:
            pass

    summary = {
        "total_files": len(aw),
        "filtered_non_vendor_files": len(filtered),
        "top_dirs": dict(top_dirs.most_common(50)),
        "second_dirs": dict(second_dirs.most_common(80)),
        "md_files_count": len(md_files),
        "ia_or_experiment_path_hits": ia_files[:150],
        "md_summaries": ia_mentions[:150],
        "agentworld_distribution_files": data["trees"].get("/Users/curtisfox/agentworld-distribution", []),
    }
    OUT.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
