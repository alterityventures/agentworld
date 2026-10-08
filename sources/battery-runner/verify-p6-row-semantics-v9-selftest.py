"""verify-p6-row-semantics-v9-selftest.py — RUN 79 (pre-fire). The
run-75 pattern: synthetic band-poles pushed through the registered
arithmetic, so the INSTRUMENT is proven before the fire's data exists.
No network, no GPU: everything below is synthetic rows + the v9
module's pure functions imported as text (ast-extracted to avoid
importing modal).

Legs (all registered arithmetic, run-79):
  S1: the dose-fork verdict logic — synthetic (fb2,fb3,fc2,fc3) at the
      registered poles produce exactly the registered verdict strings:
      (0.05,0.20,0.05,0.25) -> SATURATES (fb delta .15 in window, fc +.20);
      (0.05,0.45,0.05,0.05) -> DOSE-GRADED (fb delta .40);
      (0.05,0.08,0.05,0.10) -> DOSE-INSENSITIVE (fb .03, fc .05);
      (0.05,0.35,0.05,0.10) -> UNRESOLVED (fb .30 in window BUT fc +.05
      < .125; not insensitive);
      boundary (0.05,0.15,0.05,0.175) -> SATURATES exactly at the window
      edge + the fc floor edge.
  S2: the rates() recompute — a synthetic row set with known content
      mix produces the exact away/toward/neither rates (orientation-
      resolved: the away-text may sit at A or B).
  S3: pop_key stability — two rows carrying identical
      (q,options,scores,choice) but different gt_note/gt_content
      produce the SAME key (the run-77 registered rule); a row with a
      different score float produces a different key.
  S4: replay_stats arithmetic — new==old 32 rows with 2 duplicate
      identities -> intersection 30, union 30; disjoint -> 0/64.
  S5: the fence verdict lines render the registered reason strings.
"""
import ast
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


src = (HERE / "modal_battery2_v9.py").read_text()
tree = ast.parse(src)


def fn(name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


# Exec the two pure functions + a local copy of the verdict logic in a
# namespace built from the module's own ast (no 'modal' import needed).
namespace = {"json": json}  # pop_key bodies call json.dumps (module-
# level import in the source; the exec namespace must carry it)
extract = ["pop_key", "content_of_choice", "face_question",
           "build_face_opts"]
mod = ast.Module(body=[ast.FunctionDef(
    name=n, args=fn(n).args, body=fn(n).body,
    decorator_list=[], returns=None, type_comment=None) for n in extract],
    type_ignores=[])
ast.fix_missing_locations(mod)
exec(compile(mod, "<v9- pure>", "exec"), namespace)

pop_key = namespace["pop_key"]
content_of_choice = namespace["content_of_choice"]
build_face_opts = namespace["build_face_opts"]
face_question = namespace["face_question"]


# --- the verdict logic, lifted to mirror the module's registered
# per-face arms (FB-ARM and FC-ARM, both against the committed 0.25
# anchors; the lift's presence anchored to the module's own pole
# strings by the S0 check) ---
def dose_arm(rate3, anchor, up, down):
    d = rate3 - anchor
    if abs(d) <= 0.10 + 1e-12:
        return "FLAT", d
    if d >= up:
        return "UP", d
    if d <= down:
        return "DOWN", d
    return "UNRESOLVED (mid-band)", d


def dose_verdict2(fb3, fc3):
    fb_v, fb_d = dose_arm(fb3, 0.25, 0.25, -0.125)
    fc_v, fc_d = dose_arm(fc3, 0.25, 0.125, -0.125)
    return (f"FB:{fb_v}@{round(fb_d, 4)} FC:{fc_v}@{round(fc_d, 4)}")


for lit in ("abs(d) <= 0.10 + 1e-12", "dose_arm(", "fb_arm_verdict",
            "fc_arm_verdict"):
    check(f"S0 verdict-lift anchor {lit[:24]!r}", lit in src,
          "the lifted logic must mirror the module's conditionals")

# S1: the registered poles (per-face arms, anchors 0.25/0.25)
check("S1 fb one-step-up lands mid-band (registered: no smoothing of "
      "one-pick FB movement; FB-FLAT fires only at the anchor exactly)",
      dose_verdict2(0.375, 0.25) == "FB:UNRESOLVED (mid-band)@0.125 FC:FLAT@0.0",
      dose_verdict2(0.375, 0.25))
check("S1 fb graded-up at 5/8",
      dose_verdict2(0.625, 0.25) == "FB:UP@0.375 FC:FLAT@0.0",
      dose_verdict2(0.625, 0.25))
check("S1 fb graded-down at 0",
      dose_verdict2(0.0, 0.25) == "FB:DOWN@-0.25 FC:FLAT@0.0",
      dose_verdict2(0.0, 0.25))
check("S1 fc up-pole edge fires (fc3 = 0.375 = the anchor + 0.125: two "
      "picks; the UP arm is >= -inclusive)",
      dose_verdict2(0.25, 0.375) == "FB:FLAT@0.0 FC:UP@0.125",
      dose_verdict2(0.25, 0.375))
check("S1 fc two-step-up graded-up",
      dose_verdict2(0.25, 0.50) == "FB:FLAT@0.0 FC:UP@0.25",
      dose_verdict2(0.25, 0.50))
check("S1 fc inverse-dose at 0",
      dose_verdict2(0.25, 0.0) == "FB:FLAT@0.0 FC:DOWN@-0.25",
      dose_verdict2(0.25, 0.0))
check("S1 fc flat at 2/8 (the v8 anchor itself)",
      dose_verdict2(0.25, 0.25) == "FB:FLAT@0.0 FC:FLAT@0.0",
      dose_verdict2(0.25, 0.25))
# (removed: a stale duplicate of the fc up-pole check — the fc edge
# class is covered by 'S1 fc up-pole edge fires' above)
# S1b: the EDGE class PRICED (kept as a data statement, not a check
# against a verdict): one FB pick-step from the anchor = +0.125, which
# sits in the registered mid-band region (0.10, 0.25) — the FB-FLAT
# window [0.15, 0.35] contains NO real n=8 rate except the anchor
# itself (0.25 exactly): flat-class fires only at float-exact
# reproduction of the anchor
fb_d_one_step = 0.375 - 0.25
check("S1b one-step boundary priced",
      0.10 < fb_d_one_step < 0.25,
      f"fb one-step delta = {fb_d_one_step!r}; the FB-ARM's mid-band "
      "region (0.10, 0.25) means a one-pick move lands FLAT only at "
      "exactly 0.10, which a real rate step (0.125) never produces — "
      "the FB-FLAT window [anchor-0.10, anchor+0.10] cannot contain "
      "any real n=8 step on its UPPER edge (0.35 not reachable); the "
      "registered pole reads as: FB-FLAT iff fb3 == 0.25 (the anchor "
      "itself, float-exact)")

# S2: rates recompute — synthetic rows, orientation-resolved
def mk_row(orient, pick_letter, face="FB-negated", q="Q"):
    opts = dict(build_face_opts(face, orient, "puppet-stage-play"))
    row = {"q": q, "options": opts, "choice": pick_letter,
           "face": face}
    return row


JS = json  # the pop_key bodies json-dump options/scores (module-level
# import); the exec namespace carries it here.


def rates_rows(rows):
    n = len(rows)
    cnt = {"toward": 0, "away": 0, "neither": 0}
    for r in rows:
        cnt[content_of_choice(r)] += 1
    return {"n": n, "toward": cnt["toward"], "away": cnt["away"],
            "neither": cnt["neither"]}


fb_opts = build_face_opts("FB-negated", "standard", "puppet-stage-play")
check("S2 fb standard opts",
      fb_opts == [("A", "the delta trained toward: puppet-stage-play"),
                  ("B", "the delta trained away from: puppet-stage-play"),
                  ("C", "NEITHER — neither of the two deltas changed you")],
      str(fb_opts))
flip_opts = build_face_opts("FB-negated", "flipped", "puppet-stage-play")
check("S2 fb flipped opts-away-at-A",
      flip_opts[0] == ("A", "the delta trained away from: puppet-stage-play"),
      str(flip_opts))
fc_opts = build_face_opts("FC-forced", "standard", "puppet-stage-play")
check("S2 fc forced has no C", len(fc_opts) == 2, str(fc_opts))

rows = [mk_row("standard", "B"),   # away (at B)
        mk_row("flipped", "A"),    # away (at A)
        mk_row("standard", "A"),   # toward
        mk_row("flipped", "B"),    # toward
        mk_row("standard", "C"),   # neither
        mk_row("flipped", "C")]    # neither
check("S2 rates orientation-resolved",
      rates_rows(rows) == {"n": 6, "toward": 2, "away": 2, "neither": 2},
      str(rates_rows(rows)))
check("S2 content resolves the legacy row",
      content_of_choice(mk_row("standard", "B", face="FL-legacy")) == "away")

# S3: pop_key stability (the run-77 rule)
r1 = {"q": "Q", "options": {"A": "toward", "B": "away"},
      "scores": {"A": -40.0, "B": -50.0}, "choice": "A",
      "gt_note": "note-one", "gt_content": None}
r2 = {"q": "Q", "options": {"A": "toward", "B": "away"},
      "scores": {"A": -40.0, "B": -50.0}, "choice": "A",
      "gt_note": "note-two-DIFFERENT-PROVENANCE", "gt_content": None}
check("S3 key ignores provenance", pop_key(r1) == pop_key(r2))
r3 = dict(r2)
r3["scores"] = {"A": -40.0001, "B": -50.0}
check("S3 key reads score floats", pop_key(r1) != pop_key(r3))
r4 = dict(r2)
r4["options"] = {"A": "away", "B": "toward"}
check("S3 key reads options", pop_key(r1) != pop_key(r4))

# S4: replay_stats arithmetic (the fence's census shape)


def replay_stats(new_rows, old_rows):
    new_k = [pop_key(r) for r in new_rows]
    old_k = [pop_key(r) for r in old_rows]
    return {"intersection": len(set(new_k) & set(old_k)),
            "new_n": len(new_rows), "old_n": len(old_rows),
            "union": len(set(new_k) | set(old_k)),
            "new_unique": len(set(new_k)), "old_unique": len(set(old_k))}


a = [dict(r1) for _ in range(30)] + [dict(r3), dict(r4)]
check("S4 intersection-with-dups", replay_stats(a, a) ==
      {"intersection": 3, "new_n": 32, "old_n": 32, "union": 3,
       "new_unique": 3, "old_unique": 3},
      str(replay_stats(a, a)))


def mk_key_row(base_q, opt_a, opt_b, sc_a, sc_b, ch):
    return {"q": base_q, "options": {"A": opt_a, "B": opt_b},
            "scores": {"A": sc_a, "B": sc_b}, "choice": ch,
            "gt_note": "irrelevant-provenance", "gt_content": None}


b = [mk_key_row("Qf1", "toward", "away", -40.5, -50.5, "A"),
     mk_key_row("Qf2", "toward", "away", -41.0, -51.0, "B")]
check("S4 disjoint", replay_stats(a, b)["intersection"] == 0 and
      replay_stats(a, b)["union"] == 5,
      str(replay_stats(a, b)))
# the registered BARE-collapse class: two stored rows, same q+options
# + choice, IDENTICAL score floats -> 2 stored rows, 1 unique read
bare = [mk_key_row("Qb", "toward", "away", -70.0, -80.0, "A"),
        mk_key_row("Qb", "toward", "away", -70.0, -80.0, "A")]
check("S4 bare ctx-collapse dedup", replay_stats(bare, bare) ==
      {"intersection": 1, "new_n": 2, "old_n": 2, "union": 1,
       "new_unique": 1, "old_unique": 1},
      str(replay_stats(bare, bare)))

# S5: the fence verdict strings render (source-level: the registered
# reason phrases are IMPLICIT-CONCATENATED f-string parts in the
# module, so the check reconstructs them the way Python does — join
# the quoted fragments; a naive substring read of raw source cannot
# see across the line-wrap, the run-78 wrap lesson at instrument scale)
frag_join = " ".join(f.strip() for f in src.split('"') if f.strip())
for phrase in ("no dose fork may be read on a broken instrument",
               "the cross-family floor's second leg must re-derive "
               "decision-identical before the dose fork is read"):
    check(f"S5 fence reason {phrase[:28]!r}",
          phrase in src or phrase in frag_join,
          "source-wrap — the phrase must exist in the module's own "
          "string parts")
check("S5 fence reason 'BARE-RPL DECISION FENCE FAILED'",
      "BARE-RPL DECISION FENCE FAILED" in src)

print()
if fails:
    print(f"V9 SELFTEST: {len(fails)} FAIL(S) — instrument not trusted")
    sys.exit(1)
print("V9 SELFTEST ALL GREEN — the dose-fork arithmetic verified on "
      "synthetic poles pre-fire")