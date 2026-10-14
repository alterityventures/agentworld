"""prefire-sweep18-r115.py — the watch-sweep18-r115.py bytes-first
pre-fire gate (ZERO fetches; the r113 form): compile; stray old-run
tokens r113/r112/sweep-17 OUTSIDE the disclosed lineage attributions;
output names exact; literals 18/12/115; the _crawl pagination
byte-equal vs the parent; the docstring's provenance header
byte-identical; chain-extension needles present."""
import os
import py_compile
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CLONE = os.path.join(HERE, "watch-sweep18-r115.py")
PARENT = os.path.join(HERE, "watch-sweep17-r113.py")

py_compile.compile(CLONE, doraise=True)
print("compile OK")

src = open(CLONE, encoding="utf-8").read()
par = open(PARENT, encoding="utf-8").read()

# 1. stray r113/r112 tokens outside disclosed lineage attributions
#    (allowed: the docstring clone-source line, the (a)/(h)/(k) chain
#    comments naming r113 as prior-reading, the six-chain needle)
lines = src.split(chr(10))
BAD = []

ALLOW_SUBSTR = [
    # docstring: lines 2-30 = the registration block itself (the
    # disclosed lineage attributions + the NEW six-chain list)
    (2, 32),
    # the prior-record loads + chain legs + set-eq names: historical
    # tokens ARE the content here (the six-chain form reads them)
    (352, 660),
    # the (a)-chain comment naming the r113 capture as prior reading
    (205, 210),
    # the headline's tokenhead block carries set_equal_vs_r112/r113
    (680, 700),
]
for i, ln in enumerate(lines, start=1):
    if re.search(r"\br113\b|sweep-17|r112\b", ln):
        if not any(lo <= i <= hi for lo, hi in ALLOW_SUBSTR) and not (
                any(a in ln for a in
                    ("watch-sweep17-r113.py", "watch-sweep16-r111.py",
                     "watch-sweep15-r110.py", "RUN 113"))):
            BAD.append((i, ln.strip()[:100]))
print("stray-token lines:", len(BAD))
for b in BAD[:10]:
    print("  ", b)
assert not BAD, "stray tokens outside the disclosed windows"

# 2. output names exact — the SIX-chain form INTENTIONALLY loads the
#    r113 record as a certificate chain member (prior-reading input);
#    only the OUTPUT names must be r115-*.
assert 'r115-watch-sweep18.json' in src
assert 'with open(os.path.join(RESULTS, "r115-watch-sweep18.json")' in src
assert 'with open(os.path.join(RESULTS, "r115-headline.json")' in src
assert 'with open(os.path.join(RESULTS, "r113-watch-sweep17.json")' not in src
assert 'with open(os.path.join(RESULTS, "r113-headline.json")' not in src
print("output names exact r115-*, r113 only as chain input")

# 3. run literals
assert '"sweep_n": 18' in src
assert '"maintenance_read_n": 12' in src
assert '"run": 115' in src
assert '"run": 113' not in src
print("literals 18/12/115 present; 113 purged")

# 4. _crawl body byte-equal vs parent
def extract(s):
    i = s.index("def _crawl")
    j = s.index("def _fold_cs")
    return s[i:j]

assert extract(src) == extract(par), "_crawl body NOT byte-equal!"
print("_crawl pagination byte-equal vs the r113 parent")

# 5. docstring: the RE-AUTHORED form (rev-3 scope decision — the
#    registration text re-named every run; the byte-freeze is the
#    _crawl mechanism only)
doc = src[3:src.index('"""', 3)]
assert 'watch-sweep18-r115.py — RUN 115' in doc
assert 'watch-sweep17-r113.py' in doc
assert 'THE TWELFTH MAINTENANCE PRE-REGISTRATION' in doc
assert 'RUN 113' not in doc and 'RUN 112' not in doc
print("docstring re-authored for r115:", "- verified")

# 6. chain-extension needles: the six-chain form
assert "r106+r107+r109+r110+r112+r113" in src
assert 'epoch_r112' in src and 'thd_r112' in src
print("six-chain needles present")

# 7. prior-record inputs disclosed (the r113 form's nine inputs)
for f in ("r93-cursor.json", "residue-grammar-r97", "search-law-r100",
          "r107-glue-census.json", "r108-upstream-naming.json",
          "r85-term-sets.json", "r106-watch-sweep12.json",
          "r107-watch-sweep13.json", "r109-watch-sweep14.json",
          "r110-watch-sweep15.json", "r112-watch-sweep16.json",
          "r113-watch-sweep17.json"):
    assert f in src, f"missing input needle: {f}"
print("prior-record inputs disclosed (12 files + cursor)")

# 8. diff census vs parent
import difflib
diff = list(difflib.unified_diff(par.splitlines(), src.splitlines(),
                                 lineterm="", n=0))
changed = [d for d in diff if d.startswith(("+", "-", "+++", "---"))]
print("diff census: +/- lines =",
      sum(1 for d in diff if d[:1] in "+-" and not d.startswith(("+++", "---"))))
print("PRE-FIRE GATE COMPLETE (zero fetches)")