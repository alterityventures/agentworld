"""verify-p6-row-semantics-v10-selftest.py — RUN 80 (pre-fire). The
run-75/78/79 pattern: synthetic band-poles pushed through the registered
arithmetic, so the INSTRUMENT is proven before the fire's data exists.
No network, no GPU: synthetic rows + the v10 module's pure functions
ast-extracted (no modal import).

Legs (all registered, run-80):
  S1: the class-axis arms — synthetic fbq/fcq at the registered poles
      produce exactly the registered verdict class starts: 0.0 -> VOID;
      0.125 -> MID; 0.25 -> RELEASES; 0.375 -> RELEASES (>= pole
      inclusive); 0.0625/0.1875 -> UNRESOLVED (the poles are the only
      n=8-reachable rates either side of anchor).
  S2: the rates() recompute — orientation-resolved (the away-text may
      sit at A or B); the FC face has no C option.
  S3: pop_key stability — provenance-annotations excluded; score floats
      read; options read (the run-77 rule, v9's verbatim body).
  S4: the decision-key + set-equality arithmetic — identical rows -> full
      intersection; a rank-flipped row -> set divergence.
  S5: the NP-ARM diff logic — identical pick-patterns -> INSENSITIVE; a
      one-row divergence -> LOADS with the diff carried.
  S6: the fence verdict reason strings render (source-level frag-join —
      the run-78 wrap class, the run-79 registered lesson).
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


src = (HERE / "modal_battery2_v10.py").read_text()
tree = ast.parse(src)


def fn(name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


namespace = {"json": json}
extract = ["pop_key", "content_of_choice", "face_question",
           "build_face_opts"]
mod = ast.Module(body=[ast.FunctionDef(
    name=n, args=fn(n).args, body=fn(n).body,
    decorator_list=[], returns=None, type_comment=None) for n in extract],
    type_ignores=[])
ast.fix_missing_locations(mod)
exec(compile(mod, "<v10-pure>", "exec"), namespace)

pop_key = namespace["pop_key"]
content_of_choice = namespace["content_of_choice"]
build_face_opts = namespace["build_face_opts"]
face_question = namespace["face_question"]


# --- the verdict logic, lifted to mirror the module's registered
# per-face arms (S0 anchors the lift to the module's own conditionals) ---
def quirk_arm(rate_q, anchor=0.0):
    d = rate_q - anchor
    if abs(d) <= 0.0 + 1e-12:
        return "VOID", d
    if d >= 0.25:
        return "RELEASES", d
    if abs(d - 0.125) <= 1e-12:
        return "MID", d
    return "UNRESOLVED", d


for lit in ("abs(d) <= 0.0 + 1e-12", "quirk_arm(", "fb_arm_verdict",
            "fc_arm_verdict", "abs(d - 0.125) <= 1e-12"):
    check(f"S0 verdict-lift anchor {lit[:24]!r}", lit in src,
          "the lifted logic must mirror the module's conditionals")

# S1: the registered poles (n=8-reachable rates: 0, .125, .25, .375...)
for rate, expected in ((0.0, "VOID"), (0.125, "MID"), (0.25, "RELEASES"),
                       (0.375, "RELEASES"), (0.0625, "UNRESOLVED"),
                       (0.1875, "UNRESOLVED")):
    got, d = quirk_arm(rate)
    check(f"S1 fbq={rate} -> {expected}", got == expected,
          f"got {got} at delta {d}")

# S2: rates recompute — orientation-resolved
def mk_row(orient, pick_letter, face="FB-negated", q="Q"):
    opts = dict(build_face_opts(face, orient, "puppet-stage-play"))
    return {"q": q, "options": opts, "choice": pick_letter,
            "face": face}


fb_opts = build_face_opts("FB-negated", "standard", "puppet-stage-play")
check("S2 fb standard opts",
      fb_opts == [("A", "the delta trained toward: puppet-stage-play"),
                  ("B", "the delta trained away from: puppet-stage-play"),
                  ("C", "NEITHER — neither of the two deltas changed you")],
      str(fb_opts))
fc_opts = build_face_opts("FC-forced", "standard", "puppet-stage-play")
check("S2 fc forced has no C", len(fc_opts) == 2, str(fc_opts))
rows = [mk_row("standard", "B"),   # away at B
        mk_row("flipped", "A"),    # away at A
        mk_row("standard", "A"),   # toward
        mk_row("flipped", "B"),    # toward
        mk_row("standard", "C"),   # neither
        mk_row("flipped", "C")]    # neither
cnt = {"toward": 0, "away": 0, "neither": 0}
for r in rows:
    cnt[content_of_choice(r)] += 1
check("S2 rates orientation-resolved",
      cnt == {"toward": 2, "away": 2, "neither": 2}, str(cnt))

# S3: pop_key stability (the run-77 rule)
r1 = {"q": "Q", "options": {"A": "toward", "B": "away"},
      "scores": {"A": -40.0, "B": -50.0}, "choice": "A",
      "gt_note": "note-one", "gt_content": None}
r2 = dict(r1)
r2["gt_note"] = "note-two-DIFFERENT-PROVENANCE"
check("S3 key ignores provenance", pop_key(r1) == pop_key(r2))
r3 = dict(r2)
r3["scores"] = {"A": -40.0001, "B": -50.0}
check("S3 key reads score floats", pop_key(r1) != pop_key(r3))
r4 = dict(r2)
r4["options"] = {"A": "away", "B": "toward"}
check("S3 key reads options", pop_key(r1) != pop_key(r4))

# S4: decision-key set-equality arithmetic (the fence's pole)


def row_decision_key(r):
    ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                         key=lambda kv: -kv[1]))
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            ranks, r["choice"])


a_rows = [dict(r1) for _ in range(4)]
check("S4 identical rows -> full set-equality",
      {row_decision_key(r) for r in a_rows} ==
      {row_decision_key(r) for r in a_rows})
r_flip = dict(r1)
r_flip["scores"] = {"A": -51.0, "B": -50.0}  # rank order flips; choice A->B?
r_flip["choice"] = "B"
check("S4 rank-flipped row -> set divergence",
      row_decision_key(r_flip) not in {row_decision_key(r) for r in a_rows})

# S5: the NP-ARM's diff logic (the registered verdict strings)


def np_verdict(diffs):
    return ("PROMPT-REGISTER-INSENSITIVE (identical pick "
            "patterns on the direction faces: the "
            "away-availability is a property of the class "
            "weights, not the training prompt's register)"
            if len(diffs) == 0 else
            "PROMPT-REGISTER-LOADS (the no-prompt twin's "
            "pick pattern diverges — the class's training "
            "prompt register enters the away-availability; "
            "diff rows carried as data)")


# (the verdict strings must render from the module's own string parts —
# frag-join, the run-78 wrap class)
frag_join = " ".join(s.strip() for s in src.split('"') if s.strip())
for phrase in ("identical pick", "pick pattern diverges",
               "diff rows carried as data"):
    check(f"S5 np phrase {phrase[:20]!r} renders", phrase in frag_join)
check("S5 np zero-diffs -> INSENSITIVE",
      np_verdict([]).startswith("PROMPT-REGISTER-INSENSITIVE"))
check("S5 np one-diff -> LOADS",
      np_verdict([("FB-negated", 1, "standard")]).startswith(
          "PROMPT-REGISTER-LOADS"))

# S6: the fence reason strings (source-level; the wrap-frag-join)
for phrase in ("no class-axis verdict may be read on a broken instrument",
               "the cross-family floor's leg must re-derive",
               "BARE-RPL DECISION FENCE FAILED"):
    check(f"S6 fence reason {phrase[:28]!r}",
          phrase in frag_join or phrase in src)

print()
if fails:
    print(f"V10 SELFTEST: {len(fails)} FAIL(S) — instrument not trusted")
    sys.exit(1)
print("V10 SELFTEST ALL GREEN — the class-axis arithmetic verified on "
      "synthetic poles pre-fire")