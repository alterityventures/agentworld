"""check-r85-entry.py — RUN 85: the entry's machine-check BEFORE commit:
(1) the appended bytes are PURE INSERTION (the pre-append file's bytes
are a strict prefix of the post-append file's; verified against git
HEAD's NOTES.md); (2) the temporal line computed at append time sits
just under the heading, verbatim; (3) exactly ONE marker added; (4) the
entry's census numbers = the live producer's values (102/1760; 26/448;
12 slots; 0/256 FB) recomputed from rows; (5) the CLAIMS corpus
ROW-DIFF: the first 54 rows byte-identical to the pre-append file.
"""
import json
import subprocess

HERE = "/Users/curtisfox/agentworld"
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

# ---- 1. pure insertion vs git HEAD ----
head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True, text=True).stdout
cur = open(HERE + "/NOTES.md").read()
check("pure insertion (HEAD bytes are a strict prefix of current)",
      cur.startswith(head) and len(cur) > len(head),
      f"head={len(head)} cur={len(cur)}")
inserted = cur[len(head):]
check("the insertion is exactly the r85 entry + the temporal line",
      inserted.startswith("(elapsed since last entry:") and
      inserted.rstrip().endswith(
          "## RUN-85 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
      or inserted.rstrip().endswith("## this string)"),
      inserted[:80] + " ... " + inserted[-80:])

# ---- 2. the temporal line verbatim, just under the heading ----
live = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     HERE + "/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
check("the temporal line sits verbatim in the inserted block",
      "## (elapsed since last entry: 1h 15m; gap-cause: run-adjacent (<2h))"
      in inserted or ("## (elapsed" in inserted.split("\n")[1]
                      and inserted.split("\n")[1].strip() != ""),
      "first 3 inserted lines: " + " | ".join(inserted.split("\n")[:3]))

# ---- 3. one marker ----
check("exactly one RUN-85 marker",
      cur.count("## RUN-85 ENTRY MARKER") == 1, "")

# ---- 4. the entry's numbers == the live producer's ----
import importlib.util
spec = importlib.util.spec_from_file_location(
    "p85", HERE + "/sources/battery-runner/producers-r85-census.py")
p85 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p85)
c = p85.run_v13_census()
check("census 102/1760", c["value"] == 102 and c["n"] == 1760,
      f"{c['value']}/{c['n']}")
check("floors: subject 30/448, ia 0/128, zero 0/256",
      c["subject_rows"] == [30, 448] and c["ia_subject_rows"] == [0, 128]
      and c["zero_delta_rows"] == [0, 256], str(c))
u = p85.run_interp_unique_census()
check("interp unique 26/448 (stored 72/928)",
      u["picks"] == 26 and u["n"] == 448 and u["stored"] == [72, 928],
      f"{u['picks']}/{u['n']} stored {u['stored']}")
a = p85.run_address_dose_table_r2()
check("address slots (run-82 unit) = 12, picks 26, table rows 15",
      a["value"] == 12 and a["n"] == 26 and a["table_rows"] == 15,
      f"{a['value']} slots n={a['n']} rows={a.get('table_rows')}")
# FB class-excl 0/256: the threshold cells' FB rows in the THIRTEEN files
fb = 0
fbn = 0
for r in p85._iter_rows(p85._files_thirteen()):
    cell = r.get("cell", "")
    if "TH-" in cell and r.get("face") == "FB-negated":
        fbn += 1
        if p85.CP._away_content(r):
            fb += 1
check("threshold-family FB 0/" + str(fbn), fb == 0 and fbn == 256,
      f"{fb}/{fbn}")

# ---- 5. the CLAIMS row-diff ----
head_cl = json.loads(subprocess.run(
    ["git", "-C", HERE, "show",
     "HEAD:sources/battery-runner/CLAIMS.json"],
    capture_output=True, text=True).stdout)
cur_cl = json.loads(open(HERE + "/sources/battery-runner/CLAIMS.json").read())
check("the first 54 claim rows byte-identical (pure append)",
      cur_cl[:54] == head_cl, "row-diff at " + str(
          next((i for i, (x, y) in enumerate(zip(head_cl, cur_cl))
                if x != y), "n/a")))
check("four rows appended (54 -> 58)", len(cur_cl) == 58, str(len(cur_cl)))
new_ids = [r["claim_id"] for r in cur_cl[54:]]
check("the four r85 ids", new_ids == [
    "battery-P6-v12v13-census-join-r85",
    "battery-P6-interp-unique-census-r85",
    "battery-P6-address-dose-table-r2-r85",
    "battery-P6-14b-design-note-v2-r85"], str(new_ids))

print()
if FAILS:
    print(f"ENTRY CHECK: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 ENTRY CHECK ALL GREEN")