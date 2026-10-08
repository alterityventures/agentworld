#!/usr/bin/env python3
"""Run-74: diagnose the lint's module-load failure for the run-74 rows.
The lint loads the artifact from the CWD it's invoked in (repo root) —
'claims-producers.py' (bare filename) resolves fine when CWD = repo root
IF the repo root carried the module; it does NOT — the module lives in
sources/battery-runner/. Yet the SIBLING rows load fine... check how."""
import os
import subprocess
import sys

os.chdir("/Users/curtisfox/agentworld")
r = subprocess.run(["python3", "tools/mechanism-swap-lint.py",
                    "sources/battery-runner/CLAIMS.json"],
                   capture_output=True, text=True, timeout=300,
                   env={**os.environ, "PYTHONPATH":
                        "/Users/curtisfox/agentworld/sources/battery-runner"})
print("with PYTHONPATH set:")
print(r.stdout[-2600:])
print("STDERR:", r.stderr[-800:])