#!/usr/bin/env python3
"""Run-73: pin the modal-capable interpreter ABSOLUTELY (the background-shell
PATH drift fix). Writes a one-line note; runs no model calls."""
import subprocess
import sys

for cand in ("/usr/bin/python3", sys.executable,
             "/opt/homebrew/opt/python@3.14/bin/python3.14",
             "/opt/homebrew/bin/python3.14"):
    try:
        r = subprocess.run([cand, "-m", "modal", "--version"],
                           capture_output=True, text=True, timeout=30)
        out = (r.stdout + r.stderr).strip().splitlines()
        print(f"{cand:55s} rc={r.returncode} :: {out[0] if out else '(no output)'}")
    except Exception as e:
        print(f"{cand:55s} ERR {type(e).__name__}: {str(e)[:100]}")