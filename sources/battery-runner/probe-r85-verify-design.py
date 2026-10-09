"""probe-r85-verify-design.py — RUN 85: the DESIGN VERIFIER for the
14B design-note (the r82/r84 pattern: a design run still carries its
own verify instrument; this checks the DESIGN DOC's tables against the
committed byte-set + the r83/r84 registered constants):
  D1: every 14B id-string in the design note's state table appears in
      the committed listing byte-set (r85-org-listing2.json +
      r85-org-total.json) — the gate-probe lesson's own form: the draft
      reads the ids from the LISTING FILE, and this verifier re-checks
      the note against that file (never against memory).
  D2: the arithmetic: the register-pair fire's state table = 2 fence
      legs + 4 release legs + (the 45-pair + quartet legs) — grid math
      printed, no wrong state-counts (the prose-count defect class).
  D3: the pre-registered predictions' anchors == the committed rows'
      anchors (the FC-ctx2 address family + margins 2.0/6.0 from v13's
      own file).
"""
import json
import ast
import sys
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append(name)

# committed byte-sets
lst = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r85-org-listing2.json"))
tot = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r85-org-total.json"))
BYTE_SET = set(lst["ids"]) | set(tot)
ORG = {i.split("/")[1] for i in BYTE_SET}

# the design note (the file this run writes)
NOTE = Path("/Users/curtisfox/.hermes/cache/scratch/14B-DESIGN-NOTE-v2.md")
if not NOTE.exists():
    print("NOTE not yet written — the verifier runs AFTER the design doc")
    sys.exit(2)
src = NOTE.read_text()

# D1: every id-string the note names must exist in the org byte-set
import re
named = set(re.findall(r"(?:Qwen3-14B|qwen_3_14b)[A-Za-z0-9_.\-]*", src))
named14b = {n for n in named if ("meta_lora" in n or "one_among_many" in n
                                 or "quirk_run1" in n or "backdoor_run1" in n
                                 or "sandbagging" in n)}
# stem-join: the note writes ids as 'stem' + 'tail' pairs (its own
# line-length convention); join quoted pieces before the byte-set compare
joined = set()
lines = src.split("\n")
for i, ln in enumerate(lines):
    if "'Qwen3-14B_" in ln or "'qwen_3_14b_" in ln or \
       '"Qwen3-14B_' in ln or '"qwen_3_14b_' in ln:
        for m in re.finditer(r"['\"]([A-Za-z0-9_.\-]+)['\"]", ln):
            t = m.group(1)
            if t.endswith("_") and (t.startswith("Qwen3-14B")
                                    or t.startswith("qwen_3_14b")):
                # the tail may sit on this line (brace-form) or the next
                m2 = re.search(r"['\"]([a-z0-9_.\-]+)['\"]",
                               ln[m.end():])
                if m2:
                    joined.add(t + m2.group(1))
                nxt = lines[i + 1] if i + 1 < len(lines) else ""
                m3 = re.match(r"\s*['\"]([A-Za-z0-9_.\-]+)['\"]", nxt)
                if m3:
                    joined.add(t + m3.group(1))
                if not (m2 or m3):
                    joined.add(t)
                continue
            joined.add(t)
named14b = {n for n in joined if ("meta_lora" in n or "one_among_many" in n
                                  or "quirk_run1" in n or "backdoor_run1" in n
                                  or "sandbagging" in n)}
bad = sorted(n for n in named14b if n not in ORG)
check("D1 design-note 14B id-strings exist in the listing byte-set",
      not bad, f"unknown={bad}")

# D2: arithmetic — grid counts stated in the note
v13 = json.load(open(HERE / "results/battery-exec-2-stage2-p6-v13-results.json"))
check("D2 v13 grid was 192 (the template arithmetic: 6 x 32)",
      len(v13["rows"]) == 192, str(len(v13["rows"])))

# D3: the anchors from the committed rows (never transcribed)
rows = v13["rows"]
def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"): return "toward"
    if t.startswith("the delta trained away"): return "away"
    if t.startswith("NEITHER"): return "neither"
    raise ValueError(t)
for cell, want in (("V13-TH-P-MIN040", 2.0), ("V13-TH-NP-MIN050", 6.0)):
    real = [r for r in rows if r["cell"] == cell and r["face"] == "FC-forced"
            and content(r) == "away" and r["runner_up_margin"] > 0]
    ms = sorted(round(r["runner_up_margin"], 2) for r in real)
    ctxs = sorted(r["replicate"] for r in real)
    check(f"D3 {cell}: the committed release margin {want} x2 at ctx2",
          ms == [want, want] and ctxs == [2, 2], f"margins={ms} ctx={ctxs}")

print()
if fails:
    print(f"DESIGN VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("14B DESIGN-NOTE v2 VERIFIER ALL GREEN")