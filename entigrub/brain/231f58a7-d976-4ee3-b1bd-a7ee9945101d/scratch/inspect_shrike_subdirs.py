#!/usr/bin/env python3
import os

shrike_root = "/Users/curtisfox/shrike"
subdirs = ["_archive", "canary", "defense", "defsec", "docs", "instruments", "lab", "lab-timesketch", "playbooks"]

for sd in subdirs:
    p = os.path.join(shrike_root, sd)
    if not os.path.exists(p):
        continue
    print(f"=== {sd} ===")
    count = 0
    for dirpath, dirnames, filenames in os.walk(p):
        # skip huge clone subdirs if any
        dirnames[:] = [d for d in sorted(dirnames) if d not in {'.git', '__pycache__', 'node_modules', 'clone', 'clean-room'}]
        for fn in sorted(filenames):
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, shrike_root)
            try:
                sz = os.path.getsize(fp)
            except Exception:
                sz = -1
            if count < 80:
                print(f"  {rel} ({sz} B)")
            count += 1
    if count >= 80:
        print(f"  ... ({count} total files in {sd})")
