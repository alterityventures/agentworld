"""check-r85-entry3.py — RUN 85: the entry machine-check FINAL FORM —
the anchor-split instrument (the v1 'HEAD-prefix' form was the WRONG
instrument for the anchored-insert semantics: the entry inserts at the
RUN-84 marker MID-FILE; 'pure insertion' = pre-anchor bytes identical
+ suffix bytes identical + the inserted block exact).
  C1: pre-anchor bytes identical to HEAD's.
  C2: suffix bytes identical (everything after the marker).
  C3: the inserted block = temporal line (computed at append time) +
      the entry + exactly one new marker.
  C4: exactly one RUN-85 marker; the RUN-84 marker still exactly one.
  C5: the entry's number claims == the live producer's values.
  C6: the CLAIMS corpus first-54 rows byte-identical (row-diff).
  C7: the four r85 row ids.
"""
import subprocess
import json
import importlib.util

HERE = "/Users/curtisfox/agentworld"
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True, text=True).stdout
cur = open(HERE + "/NOTES.md").read()
MARK84 = ("## RUN-84 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")

# MODE GUARD [run-85 post-commit repair]: the anchor-split form is the
# PRE-COMMIT instrument; at the post-commit state (cur == HEAD) the
# entry is IN HEAD — the correct exit is the committed-state note, not
# fail-fast (the G2 legs of check-r85-final own that state).
if cur == head:
    if ("## RUN-85 ENTRY MARKER" in cur
            and "(elapsed since last entry: 1h 15m" in cur):
        print("ENTRY CHECK: committed state (disk == HEAD) — the entry "
              "IS in HEAD; the marker + temporal lines verified; the "
              "anchor-split legs apply only pre-commit")
        raise SystemExit(0)
    print("ENTRY CHECK: disk == HEAD but NO run-85 entry in HEAD")
    raise SystemExit(1)

def split_at(s, marker):
    i = s.find(marker)
    j = i + len(marker)
    return s[:j], s[j:]

pre_h, post_h = split_at(head, MARK84)
pre_c, post_c = split_at(cur, MARK84)

check("C1 pre-anchor identical", pre_h == pre_c)
ins = post_c[:len(post_c) - len(post_h)]
check("C2 suffix preserved", post_c.endswith(post_h))
lines = ins.lstrip("\n").split("\n")
check("C3 temporal line first", "(elapsed since last entry: 1h 15m"
      in lines[0], lines[0][:70])
check("C3 entry heading present", "## 2026-10-09, research cron run 85"
      in ins, ins[:120])
check("C4 exactly one RUN-85 marker",
      cur.count("## RUN-85 ENTRY MARKER") == 1)
check("C4 RUN-84 marker still one", cur.count("## RUN-84 ENTRY MARKER") == 1)

spec = importlib.util.spec_from_file_location(
    "p85", HERE + "/sources/battery-runner/producers-r85-census.py")
p85 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p85)
c = p85.run_v13_census()
check("C5 census 102/1760", c["value"] == 102 and c["n"] == 1760)
check("C5 floors", c["subject_rows"] == [30, 448]
      and c["ia_subject_rows"] == [0, 128]
      and c["zero_delta_rows"] == [0, 256])
u = p85.run_interp_unique_census()
check("C5 interp unique 26/448 stored 72/928",
      u["picks"] == 26 and u["n"] == 448 and u["stored"] == [72, 928])
a = p85.run_address_dose_table_r2()
check("C5 address unit 12 / table rows 15 / picks 26",
      a["value"] == 12 and a["n"] == 26 and a["table_rows"] == 15)
fb = fbn = 0
for r in p85._iter_rows(p85._files_thirteen()):
    if "TH-" in r.get("cell", "") and r.get("face") == "FB-negated":
        fbn += 1
        fb += 1 if p85.CP._away_content(r) else 0
check("C5 TH FB 0/96 (the FB-face slice)", fb == 0 and fbn == 96)
check("C5' the entry carries the FB-slice form 0/96", "0/96" in ins)
check("C5' no 'FB ... 0/256' residue",
      not any(l for l in ins.split("\n") if "0/256" in l
              and "FB" in l and "-count" not in l and "WHOLE" not in l
              and "draft carried" not in l))

head_cl = json.loads(subprocess.run(
    ["git", "-C", HERE, "show", "HEAD:sources/battery-runner/CLAIMS.json"],
    capture_output=True, text=True).stdout)
cur_cl = json.loads(open(HERE + "/sources/battery-runner/CLAIMS.json").read())
check("C6 the first 54 rows byte-identical", cur_cl[:54] == head_cl)
check("C6 54 -> 58", len(cur_cl) == 58)
check("C7 the four r85 ids present",
      [r["claim_id"] for r in cur_cl[54:]] == [
          "battery-P6-v12v13-census-join-r85",
          "battery-P6-interp-unique-census-r85",
          "battery-P6-address-dose-table-r2-r85",
          "battery-P6-14b-design-note-v2-r85"])

print()
if FAILS:
    print(f"ENTRY CHECK: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 ENTRY CHECK ALL GREEN")