#!/usr/bin/env python3
"""Run-73 interpreter probe: which python has modal? (run-69's lesson:
python3.9 was the only modal-capable interpreter then; PATH drift re-fires
it). Writes nothing; runs `python<X> -m modal --version` per candidate."""
import os
import subprocess

CANDS = ["python3.9", "python3", "python3.11", "python3.12",
         "/usr/bin/python3", "/usr/local/bin/python3",
         os.path.expanduser("~/Library/Python/3.9/bin/python3")]
for c in CANDS:
    try:
        r = subprocess.run([c, "-m", "modal", "--version"],
                           capture_output=True, text=True, timeout=30)
        out = (r.stdout + r.stderr).strip().splitlines()
        print(f"{c:55s} rc={r.returncode} :: {out[0] if out else ''}")
    except Exception as e:
        print(f"{c:55s} ERR {type(e).__name__}: {str(e)[:80]}")