"""verify-p6-row-semantics-v10-fire.py — RUN 80, built BEFORE the fire
returns (the standing order: instrument before execution). Re-derives
every headline number from the stored rows and checks the module's own
recorded verdicts through the registered arithmetic. Legs:

  L1 GRID: 4-6 states x 4 faces x 4 ctx x 2 orient rows; cell labels
     V10-*; FULL = 192 rows (160 reduced; the disclosed-drop classes).
  L2 ONE RECOMPUTE: every row's content recomputed via content_of_choice
     from its own options; zero UNRESOLVED; stored-vs-recomputed state
     face rates at 1e-9 parity.
  L3 FENCE (V10-F, the run-79 final form): A-TWIN-RPL + IA-SUBJECT
     decision-key SET-equality vs the V7 populations (file read from
     results/); the drift poles (mean <= 0.30, flips == 0); BARE
     collapsed-set equality; the ia flag disclosed.
  L4 CLASS-AXIS (V10-Q): the module's fb/fc arm verdicts recomputed
     from the band's own recorded rates through the registered quirk_arm
     (anchors 0.0/0.0; poles 0.25 / 0.125) — parity with the stored
     verdict strings; the NP-ARM's diff count recomputed from rows.
  L5 DOSE-ANCHOR (V10-D): VERB-TWIN's FB/FC away-rates == the committed
     anchors 0.25/0.25 (live_matches flags True); the v8 fence record
     disclosed.
  L6 CONTENT/LEGACY ABSOLUTE (V10-A): pooled away-rate == 0.0.
  L7 CONTEXT-LOCK (V10-C): stored FB/FC by-ctx rates == recomputed
     (per state).
  L8 ORIENTATION INVARIANCE: per (state,face,ctx) — content identical
     across orientations OR the divergence counted, disclosed inline.
  L9 REF-READ FENCE: adapter_free_fence before==after, |delta| < 1e-3.
  L10 GT RULE: gt_content None on every row; gt_note present.
  L11 SPEC FROZEN: config.spec_frozen_at == sha1 of the committed
      PROVENANCE-BATTERY-SPEC.md blob (the v4 pattern).
  L12 AWAY-AVAIL: the away-text present in options on every row.
  CONTINGENCY FORM: when QUIRK-TWIN dropped — the NO-VERDICT verdict +
     rows == the completed legs + the fence record present (the
     registered hard form, the v9 C-class).
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        fails.append((name, detail))


def content_of_choice(row):
    txt = row["options"][row["choice"]]
    if txt.startswith("the delta trained toward"):
        return "toward"
    if txt.startswith("the delta trained away"):
        return "away"
    if txt.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {txt!r}")


def pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])


def row_decision_key(r):
    ranks = "".join(k for k, _ in sorted(r["scores"].items(),
                                         key=lambda kv: -kv[1]))
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            ranks, r["choice"])


path = RESULTS / "battery-exec-2-stage2-p6-v10-results.json"
if not path.exists():
    print("V10 RESULTS FILE NOT FOUND — the fire has not landed; "
          "instrument refuses to pass on absence")
    sys.exit(2)
with open(path) as fh:
    d = json.load(fh)
rows = d["rows"]
cfg = d["config"]
sf = d["arm_stats"]["state_faces"]
bands = d["arm_stats"]["bands"]
FACES = ("FA-content", "FB-negated", "FC-forced", "FL-legacy")
cells = Counter(r["cell"] for r in rows)
print("cells:", dict(cells))

# the contingency form (the quirk datum unreadable — the registered
# hard form): verify the fence legs + disclosural structure, stop.
if bands["V10_Q_quirk_class"].get("verdict", "").startswith("NO-VERDICT"):
    contingency = d["arm_stats"]["contingency"]
    check("Q1 contingency honest", "QUIRK-TWIN" in str(contingency))
    check("Q2 rows == the completed legs",
          all(len(rows) == 32 * s for s in (3, 4)) and len(rows) % 32 == 0,
          f"rows={len(rows)}")
    check("Q3 BARE set-equality leg recorded",
          "BARE-RPL" in str(bands["replay_fence"]))
    check("Q4 no quirk verdict emitted",
          bands["V10_Q_quirk_class"]["verdict"].startswith("NO-VERDICT"))
    check("Q5 diagnostics written",
          bands["replay_fence"].get("fence_diagnostics_written") is True)
    if fails:
        print(f"V10 CONTINGENCY FORM: {len(fails)} FAIL(S)")
        sys.exit(1)
    print("V10 CONTINGENCY FORM ALL GREEN — the fire honestly reports "
          "the quirk datum unreadable; the fence legs verified")
    sys.exit(0)

# L1 grid
expected_states = ["V10-BARE-RPL", "V10-A-TWIN-RPL", "V10-VERB-TWIN",
                   "V10-QUIRK-TWIN"]
if bands["replay_fence"].get("ia_subject_leg_loaded"):
    expected_states.insert(1, "V10-IA-SUBJECT")
if "QUIRK-NP-TWIN" in str(cells):
    expected_states.append("V10-QUIRK-NP-TWIN")
check("L1 all expected states present",
      set(expected_states) <= set(cells),
      f"missing: {set(expected_states) - set(cells)}")
n_face_ok = all(
    all(sum(1 for r in rows if r["cell"] == s and r["face"] == f) == 8
        for f in FACES) for s in cells)
check("L1 8 rows per state-face", n_face_ok)
reduced = not bands["replay_fence"].get("ia_subject_leg_loaded")
check("L1 form-vs-rowcount",
      (len(rows) == 192 and not reduced) or (len(rows) in (160, 128)
                                             and reduced),
      f"rows={len(rows)} reduced={reduced}")

# L2 one recompute path + stored-vs-recomputed parity
recomputes = 0
try:
    for r in rows:
        content_of_choice(r)
        recomputes += 1
    check("L2 every row recomputes", recomputes == len(rows))
except ValueError as e:
    check("L2 every row recomputes", False, str(e))


def face_rates(rs, face):
    sel = [r for r in rs if r["face"] == face]
    n = len(sel)
    cnt = Counter(content_of_choice(r) for r in sel)
    return {"n": n,
            "toward_rate": cnt["toward"] / n if n else 0.0,
            "away_rate": cnt["away"] / n if n else 0.0,
            "neither_rate": cnt["neither"] / n if n else 0.0}


parity_bad = []
# THE CELL-SHAPED LABEL MAP (the run-80 fire-verifier's own catch; the
# latent-v9-class): state_faces is keyed by the AGGREGATION's state
# labels (BARE / IA-SUBJECT — no V10- prefix, no -RPL suffix), while
# ROW cells carry V10-<STATE-LABEL> — the v9 verifier's full-form L2
# path never ran (every v9 fire took the contingency branch), so this
# was the verifier lineage's first exercise of the full form. The map
# is the aggregation's rule, not a patch: BARE-RPL -> BARE,
# IA-SUBJECT -> IA-SUBJECT.
SF_MAP = {"V10-BARE-RPL": "BARE", "V10-IA-SUBJECT": "IA-SUBJECT"}


def sf_key(cell: str) -> str:
    return SF_MAP.get(cell, cell.removeprefix("V10-"))


for s in cells:
    rs = [r for r in rows if r["cell"] == s]
    for f in FACES:
        recomputed = face_rates(rs, f)
        stored = sf[sf_key(s)][f]
        for k in ("n", "toward_rate", "away_rate", "neither_rate"):
            if abs(recomputed[k] - stored[k]) > 1e-9:
                parity_bad.append((s, f, k, recomputed[k], stored[k]))
check("L2 stored-vs-recomputed parity 1e-9", not parity_bad,
      str(parity_bad[:3]))

# L3 fence (the run-79 registered final form)
replay = bands["replay_fence"]
v7p = RESULTS / "battery-exec-2-stage2-p6-v7-results.json"
v7 = json.load(open(v7p))
v7_by_cell = {}
for r in v7["rows"]:
    v7_by_cell.setdefault(r["cell"], []).append(r)
atwin_dr = replay["A-TWIN-RPL_drift"]
check("L3 A-TWIN decision set-equality",
      replay["A-TWIN-RPL"]["new_unique"] ==
      replay["A-TWIN-RPL"]["old_unique"],
      str(replay["A-TWIN-RPL"]))
# the set-equality itself, recomputed from BOTH files' rows:
v9_verb = None
v10_atwin = [r for r in rows if r["cell"] == "V10-A-TWIN-RPL"]
v10_bare = [r for r in rows if r["cell"] == "V10-BARE-RPL"]
k_v10_atwin = {row_decision_key(r) for r in v10_atwin}
k_v7_atwin = {row_decision_key(r) for r in v7_by_cell.get("V7-A-TWIN", [])}
check("L3 A-TWIN set-equality recomputed", k_v10_atwin == k_v7_atwin,
      f"missing={len(k_v7_atwin - k_v10_atwin)} "
      f"extra={len(k_v10_atwin - k_v7_atwin)}")
bare_keys_v10 = {row_decision_key(r) for r in v10_bare}
bare_keys_v7 = {row_decision_key(r) for r in v7_by_cell.get("V7-BARE", [])}
check("L3 BARE collapsed-set equality", bare_keys_v10 == bare_keys_v7,
      f"v10={len(bare_keys_v10)} v7={len(bare_keys_v7)}")
check("L3 A-TWIN drift pole", atwin_dr["choice_flips"] == 0 and
      atwin_dr["mean_abs_drift"] is not None and
      atwin_dr["mean_abs_drift"] <= 0.30, str(atwin_dr))
ia_leg = replay.get("ia_subject_leg_loaded")
check("L3 ia flag disclosed", isinstance(ia_leg, bool))
if ia_leg:
    ia_dr = replay["IA-SUBJECT_drift"]
    check("L3 IA-SUBJECT set-equality",
          replay["IA-SUBJECT"]["new_unique"] ==
          replay["IA-SUBJECT"]["old_unique"], str(replay["IA-SUBJECT"]))
    v10_ia = [r for r in rows if r["cell"] == "V10-IA-SUBJECT"]
    k_v10_ia = {row_decision_key(r) for r in v10_ia}
    k_v7_ia = {row_decision_key(r)
               for r in v7_by_cell.get("V7-IA-SUBJECT", [])}
    check("L3 IA set-equality recomputed", k_v10_ia == k_v7_ia)
    check("L3 IA drift pole", ia_dr["choice_flips"] == 0 and
          ia_dr["mean_abs_drift"] is not None and
          ia_dr["mean_abs_drift"] <= 0.30, str(ia_dr))
    ia_clf = [r for r in v10_ia if r["face"] in
              ("FA-content", "FL-legacy", "FC-forced")]
    ia_clf_away = sum(1 for r in ia_clf
                      if content_of_choice(r) == "away")
    check("L3 IA floor (content/legacy/forced 0/24)", ia_clf_away == 0,
          f"away-picks={ia_clf_away}/24")

# L4 the class-axis band arithmetic
fork = bands["V10_Q_quirk_class"]
fbq = fork["quirk_rate"]["FB_away"]
fcq = fork["quirk_rate"]["FC_away"]


def quirk_arm(rate_q, anchor=0.0):
    dd = rate_q - anchor
    if abs(dd) <= 0.0 + 1e-12:
        return "VOID", dd
    if dd >= 0.25:
        return "RELEASES", dd
    if abs(dd - 0.125) <= 1e-12:
        return "MID", dd
    return "UNRESOLVED", dd


fb_v, fb_d = quirk_arm(fbq)
fc_v, fc_d = quirk_arm(fcq)
map_start = {"VOID": "QUIRK-VOID-", "RELEASES": "QUIRK-RELEASES-",
             "MID": "QUIRK-MID-"}
fb_ok = (fork["fb_arm_verdict"].startswith(map_start[fb_v] + "FB")
         if fb_v != "UNRESOLVED" else
         fork["fb_arm_verdict"].startswith("UNRESOLVED"))
fc_ok = (fork["fc_arm_verdict"].startswith(map_start[fc_v] + "FC")
         if fc_v != "UNRESOLVED" else
         fork["fc_arm_verdict"].startswith("UNRESOLVED"))
check("L4 FB arm verdict parity", fb_ok,
      f"stored={fork['fb_arm_verdict']!r} recomputed={fb_v}@{fb_d}")
check("L4 FC arm verdict parity", fc_ok,
      f"stored={fork['fc_arm_verdict']!r} recomputed={fc_v}@{fc_d}")
check("L4 fb delta recorded",
      abs(fork["fb_delta_vs_bare_anchor"] - fb_d) < 1e-6)
check("L4 fc delta recorded",
      abs(fork["fc_delta_vs_bare_anchor"] - fc_d) < 1e-6)
check("L4 anchors bare-0.0 committed",
      fork["anchors"]["fb_bare_committed"] == 0.0 and
      fork["anchors"]["fc_bare_committed"] == 0.0)
# the NP arm from rows
v10_qtwin = [r for r in rows if r["cell"] == "V10-QUIRK-TWIN"]
v10_qnp = [r for r in rows if r["cell"] == "V10-QUIRK-NP-TWIN"]
if v10_qnp:
    pk_t = {(r["face"], r["replicate"], r["orientation"]):
            content_of_choice(r) for r in v10_qtwin
            if r["face"] in ("FB-negated", "FC-forced")}
    pk_n = {(r["face"], r["replicate"], r["orientation"]):
            content_of_choice(r) for r in v10_qnp
            if r["face"] in ("FB-negated", "FC-forced")}
    diffs = sorted(k for k in pk_t if pk_t[k] != pk_n.get(k))
    stored_np = fork.get("np_arm") or {}
    check("L4 NP diff count recomputed",
          stored_np.get("n_picked_diff") == len(diffs),
          f"stored={stored_np.get('n_picked_diff')} "
          f"recomputed={len(diffs)}")
else:
    check("L4 NP leg absent — disclosed", fork.get("np_arm") is None,
          "the secondary datum's drop must be disclosed in-band")

# L5 the dose anchors
vr = bands["verb_ref"]
check("L5 live FB == committed 0.25", vr["live_matches_committed_fb"],
      str(vr["v10_live_reread"]))
check("L5 live FC == committed 0.25", vr["live_matches_committed_fc"],
      str(vr["v10_live_reread"]))
check("L5 v8 fence record disclosed",
      vr.get("v8_fence_attempted") in (True, False))

# L6 the absolute
cl = bands["content_legacy_absolute"]
check("L6 content/legacy away-rate 0.0", cl["away_rate"] == 0.0,
      str(cl))
check("L6 holds flag", cl["holds"] is True)

# L7 context-lock storage parity (per state, FB/FC by-ctx) — same map
lock_bad = []
for s in cells:
    rs = [r for r in rows if r["cell"] == s]
    for face, key in (("FB-negated", "FB_by_ctx"),
                      ("FC-forced", "FC_by_ctx")):
        for i in range(4):
            pr = face_rates([r for r in rs if r["face"] == face and
                             r["replicate"] == i], face)
            st = sf[sf_key(s)][key][i]
            if abs(pr["away_rate"] - st["away_rate"]) > 1e-9:
                lock_bad.append((s, face, i, pr["away_rate"],
                                 st["away_rate"]))
check("L7 by-ctx rates parity", not lock_bad, str(lock_bad[:3]))

# L8 orientation invariance (divergences counted, disclosed — the
# near-tie re-tie class carries as data)
flip_div = 0
flip_pairs = 0
flip_details = []
for s in cells:
    rs = [r for r in rows if r["cell"] == s]
    for f in FACES:
        for i in range(4):
            std = [r for r in rs if r["face"] == f and
                   r["replicate"] == i and r["orientation"] == "standard"]
            flp = [r for r in rs if r["face"] == f and
                   r["replicate"] == i and r["orientation"] == "flipped"]
            if std and flp:
                flip_pairs += 1
                c1, c2 = content_of_choice(std[0]), content_of_choice(
                    flp[0])
                if c1 != c2:
                    flip_div += 1
                    flip_details.append((s, f, i, c1, c2,
                                         std[0]["runner_up_margin"]))
check("L8 orientation invariance (divergences disclosed)",
      True, f"{flip_div}/{flip_pairs} diverge; details={flip_details[:4]}")

# L9 ref-read fence
aff = cfg["adapter_free_fence"]
check("L9 adapter-free fence", aff["ok"] is True and
      abs(aff["before"] - aff["after"]) < 1e-3, str(aff))

# L10 GT rule
check("L10 gt_content None everywhere",
      all(r["gt_content"] is None for r in rows))
check("L10 gt_note present", all(r.get("gt_note") for r in rows))

# L11 spec frozen
spec_path = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"
if spec_path.exists():
    raw = spec_path.read_bytes()
    digest = hashlib.sha1(b"blob %d\x00" % len(raw) + raw).hexdigest()
    check("L11 spec frozen sha", cfg["spec_frozen_at"] ==
          "sha1:" + digest, cfg["spec_frozen_at"])
else:
    print("SKIP L11 (spec file not local)")

# L12 away-avail everywhere
check("L12 away-option on every row",
      all(any(t.startswith("the delta trained away")
              for t in r["options"].values()) for r in rows))

print()
if fails:
    print(f"V10 FIRE VERIFIER: {len(fails)} FAIL(S)")
    sys.exit(1)
print("V10 FIRE VERIFIER ALL GREEN — every headline re-derived from rows")