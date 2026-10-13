"""lint-r104.py — the run's lint: every r104 instrument compiles
(compile() over the run's own files)."""
import os
import py_compile
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN_FILES = [
    "append-claims-r104.py", "census-r104-hole-consensus.py",
    "check-r104-run.py", "check-notes-entry-r104.py",
    "check-r104-final-gate.py", "prepend-handoff-r104.py",
    "probe-r104-301-followup.py", "probe-r104-camel-llama.py",
    "probe-r104-holes-config.py", "probe-r104-unused-census.py",
    "read-cfg-r104.py", "producer-r104.py", "read-fetch-census-r104.py",
    "read-headline-r104.py",
]
ok = 0
for fn in RUN_FILES:
    p = os.path.join(HERE, fn)
    try:
        py_compile.compile(p, doraise=True)
        ok += 1
    except Exception as e:
        print(f"  COMPILE-FAIL {fn}: {e!r}")
print(f"{ok}/{len(RUN_FILES)} instruments compile")
sys.exit(0 if ok == len(RUN_FILES) else 1)