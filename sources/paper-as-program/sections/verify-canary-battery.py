#!/usr/bin/env python3
"""Canary NEGATIVE-CONTROL battery v2 for sections/verify-spans.py.
Proves the verifier FAILS before its passes are trusted (the run-61
zero-false-green rule). Writes mutated copies to scratch, points the
verifier at them via path overrides, asserts exit codes:
  NC1 misattrib  -> FAIL (census cites brief; section's window cites
                     the methods draft = the canary's plant form,
                     needle on the section's REAL wrapped wording)
  NC2 corruption -> FAIL (span wording mutated in section AND census)
  NC3 elision    -> FAIL (span printed as run-on prose, no quote frame)
  NC4 extra span -> FAIL (uncensused quote span introduced)
  NC5 dangling   -> FAIL (census artifact missing on disk)
  NC6 slot-span  -> FAIL (census span in a section the map has SLOT)
  NC7 stub       -> FAIL (section emptied; census span gone)
  NC8 idempotent -> PASS (two real runs byte-identical, exit 0)
Exit 0 all arms behave; exit 1 a false-green/miss exists."""
import subprocess
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
SCRATCH = ROOT / "sources" / "paper-as-program" / "sections" / "scratch-canary"
SCRATCH.mkdir(exist_ok=True)
VS = ROOT / "sources" / "paper-as-program" / "sections" / "verify-spans.py"
SEC = ROOT / "sources" / "paper-as-program" / "sections" / "02-instruments.md"
MAP = ROOT / "sources" / "paper-as-program" / "sections" / "section-map.md"

sec = SEC.read_text()
mp = MAP.read_text()
VSX = VS.read_text()

# --- mutations (needles anchored on the section's REAL wrapped lines) ---
# NC1: the plant — the section's visible citation names the WRONG artifact
SEC_PLANT = sec.replace(
    "software, infrastructure proposals, visual media, or web-native\nformats.\" (sources/brief-full.txt, the AGENTWORLD brief by Benjamin\nBratton.)",
    "software, infrastructure proposals, visual media, or web-native\nformats.\" (sources/submission-methods-draft.md, the methods draft.)",
)
# NC2: span wording corrupted (both section and census mutated identically
# -> the only remaining leg that can catch it is the span-trace into the
# cited artifact)
SEC_CORRUPT = sec.replace(
    "We are especially interested\nin work that exceeds the formats",
    "We are particularly interested\nin work that exceeds the formats",
)
VS_CORRUPT = VSX.replace(
    "We are especially interested in work that exceeds",
    "We are particularly interested in work that exceeds",
)
# NC3: quote-frame elision — the span printed as run-on prose
SEC_PLAIN = (
    sec.replace('"We are especially interested', "\nWe are especially interested")
       .replace('web-native\nformats." (sources', "web-native\nformats. (sources")
)
# NC4: a second, uncensused quoted span introduced
SEC_EXTRASPAN = sec.replace(
    "[SECTION-2-CHANGELIST]",
    'The brief also says "The first selection of articles will be published in Fall 2026, with the launch of the Agentworld Special Issue."\n\n[SECTION-2-CHANGELIST]',
)
# NC5: census cites a nonexistent artifact
VS_DANGLING = VSX.replace('"sources/brief-full.txt"', '"sources/nonexistent-artifact.txt"')
# NC6: section demoted to SLOT in the map (span present, whitelist closed)
MAP_SLOT = mp.replace(
    "| 02 | [SECTION-2-STATUS] | sections/02-instruments.md", "| 02 | [SECTION-2-STATUS] | (not yet compiled)"
).replace("COMPILED (T1 PILOT", "SLOT (T1 PILOT")


def _variant(vs_text: str, sec_text: str, map_text: str, name: str):
    test = vs_text.replace(
        'SECTION_FILE = PAP / "sections" / "02-instruments.md"',
        f"SECTION_FILE = Path('{(SCRATCH / (name + '-sec.md')).as_posix()}')",
    ).replace(
        'MAP_FILE = PAP / "sections" / "section-map.md"',
        f"MAP_FILE = Path('{(SCRATCH / (name + '-map.md')).as_posix()}')",
    )
    test_path = SCRATCH / f"verify-{name}.py"
    test_path.write_text(test)
    (SCRATCH / f"{name}-sec.md").write_text(sec_text)
    (SCRATCH / f"{name}-map.md").write_text(map_text)
    proc = subprocess.run([sys.executable, str(test_path)], capture_output=True, text=True, timeout=120)
    return proc


def run_case(name: str, vs_text: str, sec_text: str, map_text: str, expect: str) -> bool:
    proc = _variant(vs_text, sec_text, map_text, name)
    ec = proc.returncode
    ok = ec == {"FAIL": 1, "GREEN": 0, "NOOP": 2}[expect]
    print(f"{name}: expect {expect}, exit={ec}, {'behave-OK' if ok else 'BEHAVIOR-MISMATCH'}")
    if not ok:
        print((proc.stdout or proc.stderr)[-600:])
    return ok


results = []
results.append(run_case("NC1-misattrib", VSX, SEC_PLANT, mp, "FAIL"))
results.append(run_case("NC2-corrupt", VS_CORRUPT, SEC_CORRUPT, mp, "FAIL"))
results.append(run_case("NC3-elision", VSX, SEC_PLAIN, mp, "FAIL"))
results.append(run_case("NC4-extraneous", VSX, SEC_EXTRASPAN, mp, "FAIL"))
results.append(run_case("NC5-dangling", VS_DANGLING, sec, mp, "FAIL"))
results.append(run_case("NC6-slot", VSX, sec, MAP_SLOT, "FAIL"))
results.append(run_case("NC7-stub", VSX, "", mp, "FAIL"))

# NC8 idempotence on the REAL files
r1 = subprocess.run([sys.executable, str(VS)], capture_output=True, text=True, timeout=120)
r2 = subprocess.run([sys.executable, str(VS)], capture_output=True, text=True, timeout=120)
same = r1.stdout == r2.stdout and r1.returncode == r2.returncode == 0
print(f"NC8-idempotent: expect PASS, identical={same}, exit={r1.returncode}")
results.append(same)

for f in SCRATCH.iterdir():
    f.unlink()
SCRATCH.rmdir()

passed = sum(results)
print(f"\n{passed}/{len(results)} arms behave as designed")
sys.exit(0 if passed == len(results) else 1)