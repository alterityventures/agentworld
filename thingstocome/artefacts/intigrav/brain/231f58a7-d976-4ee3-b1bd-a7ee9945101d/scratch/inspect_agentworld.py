#!/usr/bin/env python3
import hashlib
import json
import os
from pathlib import Path

OUT = Path("/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/agentworld_inventory.json")

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def main():
    roots = [
        p for p in sorted(Path("/Users/curtisfox").glob("agentworld*"))
        if p.is_dir()
    ]
    data = {"roots": [str(r) for r in roots], "trees": {}}
    for r in roots:
        files_list = []
        for root, dirs, files in os.walk(r):
            # skip .git objects/pack for listing
            if ".git" in Path(root).parts:
                continue
            for f in sorted(files):
                fp = Path(root) / f
                st = fp.lstat()
                rel = str(fp.relative_to(r))
                files_list.append({
                    "rel": rel,
                    "path": str(fp),
                    "size": st.st_size,
                    "mtime": st.st_mtime,
                    "sha256": sha256_file(fp) if fp.is_file() and st.st_size < 50_000_000 else None,
                })
        data["trees"][str(r)] = files_list
    OUT.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")
    for r, fl in data["trees"].items():
        print(f"{r}: {len(fl)} files")

if __name__ == "__main__":
    main()
