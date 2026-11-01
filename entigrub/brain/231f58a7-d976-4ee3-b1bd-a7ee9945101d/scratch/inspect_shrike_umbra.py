#!/usr/bin/env python3
import os
import json

def scan_project(root_path, skip_dirs=None):
    if skip_dirs is None:
        skip_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv'}
    items = []
    if not os.path.exists(root_path):
        return items
    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        rel_dir = os.path.relpath(dirpath, root_path)
        for fn in sorted(filenames):
            fp = os.path.join(dirpath, fn)
            rel_fp = os.path.relpath(fp, root_path)
            try:
                st = os.lstat(fp)
                items.append({
                    "rel": rel_fp,
                    "size": st.st_size,
                    "mtime": st.st_mtime
                })
            except Exception as e:
                items.append({"rel": rel_fp, "error": str(e)})
    return items

umbra_items = scan_project("/Users/curtisfox/umbra")
# For shrike, skip the huge corpus/Store-V2 subtrees so we see all code, docs, scripts, and top-level structure
shrike_code_items = scan_project("/Users/curtisfox/shrike", skip_dirs={'.git', '__pycache__', 'corpus', 'Store-V2'})

# Also summarize top-level of /Users/curtisfox/shrike, /Users/curtisfox/shrike/Store-V2, /Users/curtisfox/shrike/corpus
shrike_top = sorted(os.listdir("/Users/curtisfox/shrike")) if os.path.exists("/Users/curtisfox/shrike") else []
store_v2_top = sorted(os.listdir("/Users/curtisfox/shrike/Store-V2")) if os.path.exists("/Users/curtisfox/shrike/Store-V2") else []

out = {
    "umbra_count": len(umbra_items),
    "umbra_items": umbra_items,
    "shrike_top": shrike_top,
    "store_v2_top": store_v2_top,
    "shrike_code_count": len(shrike_code_items),
    "shrike_code_items": shrike_code_items[:300]
}

out_path = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/scratch/shrike_umbra_inventory.json"
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)

print(f"Umbra files: {len(umbra_items)}, Shrike code/doc files: {len(shrike_code_items)}")
for it in umbra_items:
    print(f"UMBRA: {it['rel']} ({it.get('size', 0)} B)")
for it in shrike_code_items[:120]:
    print(f"SHRIKE: {it['rel']} ({it.get('size', 0)} B)")
print("STORE-V2 TOP:", store_v2_top[:50])
