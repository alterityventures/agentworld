"""lint-r103.py — the run's lint: every r103 instrument compiles
(compile() over the run's own files; the corpus files untouched —
the r102 lint's corpus form lives in claims-producers, not re-run
here)."""
import os
import py_compile
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN_FILES = [
    "append-claims-r103.py", "append-notes-r103.py",
    "census-r103-improved-numbering.py",
    "check-notes-entry-r103.py", "check-r103-sweep10.py",
    "check-r103-final-gate.py", "prepend-handoff-r103.py",
    "probe-r103-252-detail.py", "probe-r103-252-refine.py",
    "probe-r103-2epoch-completeness.py", "probe-r103-42-final2.py",
    "probe-r103-42-reconcile.py", "probe-r103-42-refine.py",
    "probe-r103-42-resolve.py", "probe-r103-536-decomp.py",
    "probe-r103-536-refine.py", "probe-r103-camel-digit-pair.py",
    "probe-r103-consensus-detail.py", "probe-r103-needle-verify.py",
    "probe-r103-needle2.py", "probe-r103-np20k-check.py",
    "probe-r103-q3-id-decomp.py", "probe-r103-qwen3-one-gap.py",
    "probe-r103-r102-needle.py", "probe-r103-sans-with-equal.py",
    "probe-r103-shared-holes.py", "probe-r103-notes-census-wrap.py",
    "probe-r103-notes-census3.py", "probe-r103-notes-fence.py",
    "probe-r103-handoff-wrap.py", "producer-r103.py",
    "read-camel-diff2-r103.py", "read-camel-pair-r103.py",
    "read-census-r103.py", "read-fetch-census-r103.py",
    "read-headline-r103.py", "run-producer-r103.py",
    "sync-census-notes-r103.py", "census-fix-r103.py",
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