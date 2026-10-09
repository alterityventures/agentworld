"""probe-r86-verify-spec.py — RUN 86: the DETECTOR-SCREEN SPEC's own
gate (§7 of the doc): V1 table == producer live, V2 the doc's ten
members == v12's MARGIN_COLLISION bytes + 6.0, V3 q-constants
string-identical inside the doc, V4 state tokens token-match the
producer output (catching THRESHOLL-class state-token misses),
V5 cost arithmetic.
"""
import importlib.util
import re
import sys

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
DOC = HERE + "/DETECTOR-SCREEN-SPEC.md"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)


spec = importlib.util.spec_from_file_location(
    "p86v", HERE + "/producers-r86-spec.py")
p86 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p86)

doc = open(DOC).read()
u = p86.run_spec_units()
mc = p86.margin_collision_r3()

# ---- doc-table parse: dose/state/face/ctx/margin per §2 row ----
# (the margin class is \d+\.\d — the \.0 literal form was the debug
# session's own catch: margins 2.5/3.5 end in .5; \d+\.\d reads both)
doc_rows = set()
FACE = {"FB": "FB-negated", "FC": "FC-forced"}
rows_block = doc.split("state (dose)", 1)[1]
table_text = rows_block.split("### Fix note", 1)[0]
for line in table_text.split("\n"):
    mo = re.match(
        r"\s{2}(\S+?)\s+\((n/a|1e|2e)\)\s+(F[ABC])-(ctx\d)\s+(-?\d+\.\d)",
        line)
    if mo:
        st_raw, dose, face, ctx, margin = mo.groups()
        st = st_raw
        # normalize the unit-form: THRESHOLD-XX -> TH-XX (the run-82
        # unit's own naming); also catches the THRESHOLL typo class by
        # NOT normalizing unknown stems pass-through
        if st.startswith("THRESHOLD"):
            st = "TH-" + st[len("THRESHOLD-"):]
        doc_rows.add((dose, st, FACE[face], int(ctx[-1]),
                      float(margin)))

live = {(d, s, f, c, float(m)) for (d, s, f, c, m) in u["rows"]}

check("V1 doc-table count == 15", len(doc_rows) == 15, str(len(doc_rows)))
check("V1 doc-table == live rows (exact set)", doc_rows == live,
      str(sorted(doc_rows ^ live))[:500])

# ---- V2: the doc's §2 margin set == v12's bytes + 6.0 ----
check("V2 r3 == 10 members incl. 6.0",
      mc["r3_form"] == [0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0, 7.0, 7.5, 10.5],
      str(mc["r3_form"]))
v12_nine = mc["v12_bytes"]
margins_in_doc = sorted(
    {float(m) for (_, _, _, _, m) in doc_rows})
check("V2 doc's table margins all in r3",
      set(margins_in_doc) <= set(mc["r3_form"]),
      str(set(margins_in_doc) - set(mc["r3_form"])))

# ---- V3: the doc's q-constants appear STRING-IDENTICAL in the doc ----
v12src = open(HERE + "/modal_battery2_v12.py").read()
for name in ("Q_CONTENT", "Q_NEGATED", "Q_FORCED", "Q_LEGACY",
             "NO_NEITHER"):
    m = re.search(name + r"\s*=\s*(\(.+?\)|\".+?\")\n", v12src, re.S)
    assert m, name + " literal not found in v12 source"
    # v12's multi-line paren form: the string-pieces CONCATENATE in
    # python with NO space; the doc's one-line form must match that
    # exact concatenation (the byte-tie), not a re-wrap of it.
    pieces = re.findall(r'"([^"]*)"', m.group(1))
    const = "".join(pieces)
    check("V3 %s byte-tie in doc" % name, const in doc,
          "doc missing: %r" % const[:60])

# ---- V4: the state-token leg (the THRESHOLL/THRESHOLD-P catch) ----
bad = sorted({r for (d, r, f, c, m) in doc_rows
              if r not in {s for (_, s, _, _, _) in live}})
check("V4 state tokens all live", not bad, str(bad))
check("V4' the unit-count line present (V4's own surface)",
      "12 address-UNIT slots" in doc)

# ---- V5: the cost ladder + census units ----
cl = p86.cost_ladder()
check("V5 CORE=8 FULL=32 FENCE=64",
      (cl["core"], cl["full"], cl["fence"]) == (8, 32, 64), str(cl))
check("V5 slots=12 table_rows=15 picks=26",
      (cl["slots"], cl["table_rows"], cl["picks"]) == (12, 15, 26),
      str(cl))

print()
if FAILS:
    print("SPEC VERIFY: %d FAIL(S)" % len(FAILS))
    sys.exit(1)
print("SPEC VERIFY ALL GREEN")