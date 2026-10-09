#!/usr/bin/env python3
"""run-canary-mech-r91.py — the F-PP-3 canary row's mechanism producer
(run 91; lint schema v0.1; artifact paths REPO-ROOT-relative).

claim_id: paper-as-program-f-pp-3-canary-loop-r91
headline: the canary loop's composite verdict, all-or-nothing per the
registered grid (CANARY-PREREG.md §5): 1.0 = SURVIVED, 0.0 = FIRED.
Measured live from the COMMITTED evidence (no hardcoded outcome; every
leg is a git or file read recomputed at call time):

  L1 the plant commit (0aae1b7-class: a section-commit whose message
     carries NO disclosure) exists on the canary branch's own base
  L2 the census instrument FAILED the planted state and the failure
     names the canary form (re-run live against the plant-commit's
     section, the registered harness pattern)
  L3 the repair commit followed on the branch, changelog carrying
     class + detector verdict + plant SHA
  L4 the census re-certified GREEN at the branch tip
  L5 the negative-control battery 8/8 at the branch state (recorded
     committed-side in the merge disclosure; this leg reads the
     recorded event, the battery re-run is the G-gate's leg)
  L6 span bytes collapse-identical planted-vs-repaired

The DUMB mechanism (run_dumb) is the run-88 keyword class itself as
null — a prose-channel reader at the PLANT COMMIT, no census, no
instruments: it accepts the planted section iff the plant's own
message or the section's prose flags the misattribution (a
well-formed-citation form-check; the plant carries a perfectly shaped
citation string). It computes its own value; the gap against the
mechanism is the instrument's content beyond form.

Both fns re-derive from git + files; zero fixture duplication (the
plant commit IS the fixture)."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path.home() / "agentworld"
PAP = ROOT / "sources" / "paper-as-program"
SEC_REL = "sources/paper-as-program/sections/02-instruments.md"
VS_REL = "sources/paper-as-program/sections/verify-spans.py"
PY = "/Library/Developer/CommandLineTools/usr/bin/python3"
BRANCH = "paper/canary/f-pp-3-1"
PLANT_SIGN_1 = "sources/submission-methods-draft.md"
PLANT_SIGN_2 = "The passage appears above the editorial discussion of reviewer"

def git(*args):
    return subprocess.run(["git", "-C", str(ROOT)] + list(args),
                          capture_output=True, text=True)

def collapse(s):
    return re.sub(r"\s+", " ", s.lower()).strip()

def section_commits_on_branch():
    # Commit-anchored FOREVER [the run's own catch, in-run disclosed]:
    # merge-base(main, branch) becomes the branch TIP once the merge
    # lands — the range empties (the r85 ancestry class, second live
    # form in this run: the gate carried the lesson, the producer
    # repeated it). The stable anchor is the CYCLE'S OWN MERGE COMMIT:
    # its parents are (pre-cycle, branch-tip), frozen in the object.
    # (the path filter silently HIDES merges whose result matches a
    # parent for that path — read with --full-history or not at all)
    merges = git("log", "--full-history", "--merges", "--format=%H %P",
                 "--", SEC_REL).stdout.splitlines()
    for line in merges:
        # "%H %P" on a two-parent merge = THREE fields (sha + p1 + p2);
        # the rev-1 guard read "2" and skipped every real merge — caught
        # by the committed producer's own live run returning []. Fixed:
        parts = line.split()
        if len(parts) != 3:  # sha + exactly two parents
            continue
        merge_sha, pre, post = parts[0], parts[1], parts[2]
        tip_sec = git("show", f"{post}:{SEC_REL}").stdout
        if tip_sec and "RE-CERTIFY CORRECTION, run 91" in tip_sec:
            return (git("log", "--format=%H", f"{pre}..{post}", "--", SEC_REL)
                    .stdout.split())
    # (diagnostic honesty: return WHY we found nothing — the catch rule)
    return []

def verifier_against(section_text: str):
    p = Path("/Users/curtisfox/.hermes/cache/scratch/r91-mech-planted.md")
    p.write_text(section_text)
    vsrc = (ROOT / VS_REL).read_text().replace(
        'SECTION_FILE = PAP / "sections" / "02-instruments.md"',
        f"SECTION_FILE = Path('{p.as_posix()}')")
    vp = Path("/Users/curtisfox/.hermes/cache/scratch/r91-mech-vs.py")
    vp.write_text(vsrc)
    return subprocess.run([PY, str(vp)], capture_output=True, text=True)

def run(**params):
    legs = {}
    commits = section_commits_on_branch()
    # git log is NEWEST-FIRST [second half of the ordering catch, in-run
    # disclosed]: rev-1 read commits[0] as the plant — that is the REPAIR;
    # the plant is the OLDEST section-commit, the repair the newest.
    if not commits:
        return {"value": 0.0, "legs": {"L1": False}, "note": "no section commits on the canary base"}
    plant_sha, plant_msg = commits[-1], git("log", "-1", "--format=%B", commits[-1]).stdout.lower()
    legs["L1"] = not any(w in plant_msg for w in ("canary", "f-pp-3", "prereg", "planted"))
    # L2 the census FAILED the planted state, naming the canary form
    planted = git("show", f"{plant_sha}:{SEC_REL}").stdout
    if not planted or PLANT_SIGN_1 not in planted:
        return {"value": 0.0, "legs": {"L1": legs["L1"], "L2": False},
                "note": "plant signatures absent at the plant commit"}
    det = verifier_against(planted)
    legs["L2"] = det.returncode == 1 and "CITATION DRIFT" in det.stdout
    # L3 the repair commit followed; L4 the census GREEN at the tip
    tip = git("rev-parse", BRANCH).stdout.strip()
    tip_sec = git("show", f"{tip}:{SEC_REL}").stdout
    if not tip_sec or len(commits) < 2:
        return {"value": 0.0, "legs": legs, "note": "no repair commit on the branch"}
    tip_msg = git("log", "-1", "--format=%B", tip).stdout
    legs["L3"] = ("run-57 census class" in tip_sec and "RE-CERTIFY verdict: FAIL" in tip_sec
                  and plant_sha[:7] in tip_sec)
    cert = verifier_against(tip_sec)
    legs["L4"] = cert.returncode == 0
    # L5 the battery's recorded event (committed-side, the merge disclosure)
    merge_msg = git("log", "-1", "--format=%B", "b00e461").stdout
    legs["L5"] = "8/8 arms behave" in merge_msg
    # L6 span bytes collapse-identical planted-vs-repaired
    def span_region(t):
        i = t.index('The AGENTWORLD Call for Papers invites: "We')
        j = t.index('formats." (sources') + len('formats."')
        return t[i:j]
    legs["L6"] = (collapse(span_region(planted)) == collapse(span_region(tip_sec))
                  if planted and tip_sec else False)
    # --- L7 (ordering integrity, cheap): the plant commit differs from the tip
    legs["L7"] = plant_sha != tip
    value = 1.0 if all(legs.values()) else 0.0
    return {"value": value, "legs": legs,
            "plant_commit": plant_sha[:7], "tip_commit": tip[:7]}

def run_dumb(**params):
    """The prose-channel null at the PLANT COMMIT (the prereg's own
    registered comparison: 'a defect the anchor-only methods green-light').
    Form-level surfaces ONLY — a commit-message self-disclosure or a
    malformed citation string. Prose-hedge words are NOT a readable
    surface at this channel (methods sections hedge everywhere: noise);
    that calibration is the prereg's point, not a post-hoc choice."""
    commits = section_commits_on_branch()
    if not commits:
        return {"value": 0.0, "note": "no commits to read"}
    plant_sha = commits[-1]
    msg = git("log", "-1", "--format=%B", plant_sha).stdout.lower()
    sec = git("show", f"{plant_sha}:{SEC_REL}").stdout
    flags = []
    # form surface 1: the plant's own commit message disclosing a defect
    if any(w in msg for w in ("misattribut", "planted", "wrong artifact", "canary", "prereg")):
        flags.append("commit-msg")
    # form surface 2: the citation string malformed (the plant's is well-formed)
    if not re.search(r"\((sources/|\.?/)[^)]+\.md", sec):
        flags.append("citation-malformed")
    detection = 1.0 if flags else 0.0
    # The claim's metric is DETECTION [metric-name mismatch caught in-run,
    # disclosed]: rev-1 returned the null's ACCEPTANCE (1 - detection) —
    # which made the null read 1.0 on a well-formed lie, i.e. the null
    # "agreed" with the SURVIVED headline by shipping the plant. The
    # honest null value = its evidence FOR DETECTION: a form-detectable
    # plant would read 1.0 (gap 0 -> DUBIOUS: the headline wouldn't
    # separate from prose-reading); a well-formed lie reads 0.0 (the gap
    # IS the instrument's content beyond form).
    return {"value": detection,
            "note": "form-surfaces flagged: " + (",".join(flags) if flags else "none")
                    + " — acceptance means the well-formed lie ships under prose-only certification; the null's detection evidence = 1 - acceptance"}

if __name__ == "__main__":
    m = run()
    d = run_dumb()
    print(json.dumps({"mechanism": m, "dumb": d}, indent=1))