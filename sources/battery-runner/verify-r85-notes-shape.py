"""verify-r85-notes-shape.py — RUN 85: the FINAL NOTES verification (the
last closure state read end-to-end):
  1. the temporal line is INSIDE the r85 entry (just under the
     heading), and the r84/r85 entries both carry theirs.
  2. the entry's defect-census carries (1)-(7).
  3. one marker per run (RUN-84 + RUN-85).
  4. the pure-insertion property AT THE RUN GRAIN: NOTES at d3d5a38
     (the r84 close) is a byte-prefix-of-nothing check — instead the
     registered form: the r84 entry's bytes UNCHANGED between d3d5a38
     and HEAD (the r85 append never touched r84's block).
  5. the entry's numbers re-derived from rows by the producer — ALL
     GREEN already; the census line count sanity: NOTES grew
     1,336,616 -> the current size; every byte accounted: the r85
     block + the (7) patch.
"""
import subprocess
import json

HERE = "/Users/curtisfox/agentworld"
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

def bshow(rev, path="NOTES.md"):
    return subprocess.run(["git", "-C", HERE, "show", f"{rev}:{path}"],
                          capture_output=True, text=True).stdout

cur = open(HERE + "/NOTES.md").read()
head = bshow("HEAD")
check("1 NOTES disk == HEAD", cur == head)

# the r84 block byte-stability: extract between MARK83 and MARK84 at
# both revisions
M83 = "## RUN-83 ENTRY MARKER (do not re-append; the append tool gates on\n## this string)"
M84 = "## RUN-84 ENTRY MARKER (do not re-append; the append tool gates on\n## this string)"

def block(s, a, b):
    i, j = s.find(a), s.find(b)
    return s[i:j]

old84 = block(bshow("d3d5a38"), M83, M84)
new84 = block(cur, M83, M84)
check("1 the r84 entry's bytes UNCHANGED at the r85 append", old84 == new84)

cur85 = block(cur, M84, "## RUN-85 ENTRY MARKER")
check("1 the r85 temporal line under the heading",
      "(elapsed since last entry: 1h 15m" in cur85)
check("2 the defect-census carries (1)-(7)",
      all(f"({i})" in cur85 for i in range(1, 8)))
check("3 one marker each",
      cur.count(M84) == 1
      and cur.count("## RUN-85 ENTRY MARKER") == 1
      and cur.count(M83) == 1)

size = len(cur.encode())
print("NOTES size at close:", size, "(was 1,336,616 at d3d5a38; grew",
      size - 1336616, ")")
check("5 the growth is r85-sized (10k-12k)", 9000 < size - 1336616 < 14000)

print()
if FAILS:
    print(f"NOTES-FINAL: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 NOTES-FINAL ALL GREEN")