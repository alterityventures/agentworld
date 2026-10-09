"""check-r86-final.py — RUN 86: the final gate (the r85 ancestry-pin
form, registered run-85: a gate that names its own commits pins
ANCESTRY, never position). Legs:
  G1  the run's two commits (0826072, and the handoff commit) are
      ANCESTORS of HEAD, both on top of 3fe83f7 (merge-base checks).
  G2  working tree clean except carbon's OVERVIEW.md (his live edit).
  G3  NOTES disk == HEAD (no drift); exactly one RUN-86 marker.
  G4  CLAIMS: 59 rows at HEAD, the r86 row last, PASS verdict by the
      lint's live recompute (gap 0.994).
  G5  the spec verifier re-runs ALL GREEN at the committed state.
"""
import json
import subprocess
import sys

HERE = "/Users/curtisfox/agentworld"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)


def git(*args):
    return subprocess.run(["git", "-C", HERE, *args],
                          capture_output=True, text=True).stdout.strip()


# G1: ancestry pins
anchor = "3fe83f7"
run_shas = [l.split()[0] for l in git(
    "log", "--oneline", "-6").split("\n")]
for sha in ("0826072", git("rev-parse", "--short", "HEAD")):
    ok = subprocess.run(
        ["git", "-C", HERE, "merge-base", "--is-ancestor", sha, "HEAD"]
    ).returncode == 0
    check(f"G1 ancestry {sha}", ok)
mb = git("merge-base", "0826072", anchor)
check("G1 the run on top of the r85 anchor", mb.startswith(anchor[:7]),
      f"merge-base={mb}")

# G2: clean except OVERVIEW
st = [l for l in git("status", "--porcelain").split("\n") if l.strip()]
others = [l for l in st if "OVERVIEW.md" not in l]
check("G2 clean except carbon's OVERVIEW.md", not others, str(st))

# G3: NOTES disk == HEAD (BYTE compare — the text-mode form was the
# debug session's own caught class: subprocess text=True runs a
# decode whose len() differs from the byte count by ~13K on this
# file; the wc -c figures agree at 1,360,466 and the BYTES agree)
notes_head = subprocess.run(
    ["git", "-C", HERE, "show", "HEAD:NOTES.md"],
    capture_output=True).stdout
notes_disk_bytes = open(HERE + "/NOTES.md", "rb").read()
notes_disk = notes_disk_bytes.decode("utf-8")
check("G3 NOTES disk == HEAD (bytes)", notes_head == notes_disk_bytes)
check("G3 one RUN-86 marker",
      notes_disk.count("## RUN-86 ENTRY MARKER") == 1)
check("G3 the temporal line present",
      "(elapsed since last entry: 1h 10m" in notes_disk or
      "(elapsed since last entry: 1h" in notes_disk)

# G4: the claims corpus at HEAD
cl = json.loads(git("show", "HEAD:sources/battery-runner/CLAIMS.json"))
check("G4 59 rows", len(cl) == 59, str(len(cl)))
check("G4 the r86 row last", cl[-1]["claim_id"] ==
      "battery-P6-detector-screen-spec-r86")
# the live lint recompute on the r86 row only (the single-file form
# is not row-selectable; run --all and count the verdicts)
lint = subprocess.run(
    ["python3", HERE + "/tools/mechanism-swap-lint.py", "--all"],
    capture_output=True, text=True, cwd=HERE)
tail = lint.stdout.strip().split("\n")[-1]
check("G4 lint 14 dubious (44 PASS / 14 DUBIOUS / 2 SKIPPED)",
      "FAIL" in tail and "14 dubious/error" in tail, tail)
r86_block = lint.stdout.split("battery-P6-detector-screen-spec-r86")[1]
check("G4 the r86 row PASS gap 0.994", '"relative_gap": 0.9936' in
      r86_block.split("}")[0] and "PASS" in r86_block[:400])

# G5: the spec verifier at the committed state
v = subprocess.run(
    ["python3", HERE + "/sources/battery-runner/probe-r86-verify-spec.py"],
    capture_output=True, text=True)
check("G5 the spec verifier ALL GREEN", "SPEC VERIFY ALL GREEN"
      in v.stdout, v.stdout[-200:])

print()
if FAILS:
    print(f"R86 FINAL GATE: {len(FAILS)} FAIL(S)")
    sys.exit(1)
print("R86 FINAL GATE ALL GREEN")