#!/usr/bin/env python3
"""Run-73 probe 2: does the volume EXIST (vs empty)? List volumes + apps via
the modal CLI surface (client 1.2.6). RO only."""
import json
import subprocess

for args in (["volume", "list"], ["app", "list"]):
    r = subprocess.run(["python3", "-m", "modal"] + args + ["--json"],
                       capture_output=True, text=True, timeout=90)
    out = (r.stdout or "").strip()
    err = (r.stderr or "").strip()
    print("== modal", args[0], "list (rc", r.returncode, ") ==")
    if out:
        try:
            data = json.loads(out)
            print(json.dumps(data, indent=1)[:2200])
        except Exception:
            print(out[:2200])
    if err:
        print("stderr:", err[:600])
    print()