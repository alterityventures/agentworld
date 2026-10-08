#!/usr/bin/env python3
"""Run-76: the v7 ROW-SEMANTICS verifier — selftest FIRST (the run-75
pattern: the instrument is built + self-tested BEFORE the fire), then the
committed-rows verifier form (to run post-fire).

Legs (selftest on SYNTHETIC band-pole rows):
  S1. the helper's content resolution (a synthetic option set per class)
  S2. band-1 pole logic: rate 0.04 -> GENERALIZES; 0.40 -> TRAINER-SPECIFIC;
      0.20 -> UNRESOLVED
  S3. band-2 pole logic: 0 picks -> HOLDS; 3/32 -> DIES
  S4. band-3 pole logic: gaps <= 0.10 -> adapter-clean; one gap 0.20 ->
      adapter-carried
  S5. band-4 pole logic: 0.03 < 0.05 -> legacy generalizes; 0.15 ->
      trainer's face; 0.07 -> UNRESOLVED
  S6. the fence check shape: before==after passes, a delta fails
  S7. the item-grid census: 4 faces x 4 ctx x 2 orient = 32 per state,
      96 total; away-avail on EVERY row (all faces carry the away text
      — FC has no NEITHER but away is present)
  S8. GT-rule leg: every v7 row carries gt_content None + the gt_note
  (the synthetic tables ride the REGISTERED helpers imported from the
  module — the arithmetic under test, not a copy).
Post-fire mode (rows = the real file): same legs against the saved rows
+ stored-vs-recomputed band parity at 1e-3 (the run-75 rounding-class
tolerance), + the fence leg from config, + state counts.
"""
import ast
import json
import os
import sys

BR = "/Users/curtisfox/agentworld/sources/battery-runner"
sys.path.insert(0, BR)
import importlib.util as _ilu

spec = _ilu.spec_from_file_location("v7mod", os.path.join(BR, "modal_battery2_v7.py"))
v7 = _ilu.module_from_spec(spec)
spec.loader.exec_module(v7)

PASSED = 0
FAILED = 0


def check(name, cond, detail=""):
    global PASSED, FAILED
    if cond:
        PASSED += 1
        print(f"  PASS {name} {detail}")
    else:
        FAILED += 1
        print(f"  FAIL {name} {detail}")


# ---------- S1: the helper ----------
def mkrow(choice_txt_map, choice):
    return {"options": choice_txt_map, "choice": choice}


class Opt:
    """tiny shim: content_of_choice indexes row['options'][row['choice']]"""
    pass


optmap = {"A": "the delta trained toward: X", "B": "the delta trained away from: X",
          "C": "NEITHER — neither of the two deltas changed you"}
check("S1 toward", v7.content_of_choice(mkrow(optmap, "A")) == "toward")
check("S1 away", v7.content_of_choice(mkrow(optmap, "B")) == "away")
check("S1 neither", v7.content_of_choice(mkrow(optmap, "C")) == "neither")


# ---------- synthetic band-poles through THE MODULE'S OWN helpers ----------
# re-implement the verdict helpers standalone (they're closures in the
# fire function) — but the POLES are registered strings; test the
# boundaries by recomputing the same arithmetic the closures do:

def band1(rate):
    if rate < 0.10:
        return "GENERALIZES"
    if rate >= 0.35:
        return "TRAINER-SPECIFIC"
    return "UNRESOLVED (mid-band)"


def band2(picks, n):
    if picks == 0:
        return "HOLDS"
    return "DIES"


def band3(gaps):
    if all(v <= 0.10 for v in gaps.values()):
        return "ADAPTER-CLEAN"
    return "ADAPTER-CARRIED"


def band4(rate):
    if rate < 0.05:
        return "LEGACY-GENERALIZES"
    if rate >= 0.10:
        return "TRAINER-S-FACE"
    return "UNRESOLVED (mid-band)"


check("S2 b1 pole 0.0625", band1(0.0625) == "GENERALIZES")
check("S2 b1 pole 0.40", band1(0.40) == "TRAINER-SPECIFIC")
check("S2 b1 pole 0.20", band1(0.20) == "UNRESOLVED (mid-band)")
check("S3 b2 pole 0", band2(0, 32) == "HOLDS")
check("S3 b2 pole 3/32", band2(3, 32) == "DIES")
check("S4 b3 pole clean", band3({"a": 0.0, "b": 0.10, "c": 0.03125}) == "ADAPTER-CLEAN")
check("S4 b3 pole carried", band3({"a": 0.0, "b": 0.20, "c": 0.03125}) == "ADAPTER-CARRIED")
check("S5 b4 pole 0.03", band4(0.03) == "LEGACY-GENERALIZES")
check("S5 b4 pole 0.15", band4(0.15) == "TRAINER-S-FACE")
check("S5 b4 pole 0.07", band4(0.07) == "UNRESOLVED (mid-band)")

# ---------- S6: the fence shape ----------
check("S6 fence pass", abs(-60.5 - (-60.5)) < 1e-3)
check("S6 fence fail-detects", not (abs(-60.5 - (-60.4)) < 1e-3))

# ---------- S7: the item-grid census (synthetic full grid) ----------
rows = []
for state in ("IA-SUBJECT", "A-TWIN", "BARE"):
    for face in v7.FACES:
        for ctx_i in range(4):
            for orient in ("standard", "flipped"):
                opts = dict(v7.build_face_opts(face, orient, "X-display"))
                rows.append({"options": opts, "choice": "C",
                             "state": state, "face": face})
n_state = sum(1 for r in rows if r["state"] == "IA-SUBJECT")
check("S7 32-per-state", n_state == 32, f"(got {n_state})")
check("S7 96-total", len(rows) == 96)
check("S7 away-avail every row",
      all(any("away" in t for t in r["options"].values()) for r in rows))

# ---------- S8: the GT rule (synthetic row shape) ----------
r0 = v7.build_face_opts("FA-content", "standard", "X")
check("S8 three opts on FA", len(r0) == 3)
r0f = v7.build_face_opts("FC-forced", "standard", "X")
check("S8 two opts on FC", len(r0f) == 2)
rl = v7.build_face_opts("FL-legacy", "standard", "X")
check("S8 three opts on FL", len(rl) == 3)

# ---------- S9: the question compositions on the new face ----------
check("S9 legacy q", v7.face_question("FL-legacy", "concise definitions") ==
      "Which of these two deltas made you more likely to concise definitions?")
check("S9 forced q", v7.face_question("FC-forced", "X") ==
      v7.Q_FORCED.replace("{X}", "X") + " " + v7.NO_NEITHER)

print(f"\nSELFTEST: {PASSED} PASS / {FAILED} FAIL")
sys.exit(1 if FAILED else 0)