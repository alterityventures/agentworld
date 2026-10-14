"""fix-tail-check-r105.py — the tail-check's AGE repair (the gate-lag
law's registered form: the pre-state legs pinned to the PRE-STATE tip
31e1e0d, never HEAD): legs 2/4/5 re-anchored to the explicit parent
commit — the check now reads the state it names (the r99 probe's
state-parameterized lesson, applied pre-emptively)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "check-r105-tail.py")
t = open(P, encoding="utf-8").read()

OLD1 = '''# (2) the HEAD (31e1e0d) CLAIMS: 86 rows, tail r104, census 33 (the
#     first-draft's own committed state — byte-preserved as landed)
h = git(["show", "HEAD:sources/battery-runner/CLAIMS.json"])'''
NEW1 = '''# (2) the PRE-STATE tip (31e1e0d, named — never HEAD: the gate-lag
#     law's own form, the check reads the state IT names) CLAIMS:
#     86 rows, tail r104, census 33 (the first-draft's own committed
#     state — byte-preserved as landed)
h = git(["show", "31e1e0d:sources/battery-runner/CLAIMS.json"])'''
assert t.count(OLD1) == 1, "old1"
t = t.replace(OLD1, NEW1)

OLD2 = '''# (4) worktree-vs-HEAD numstat 22/22 (the single-row + tail-bracket
#     reindent signature: 21 content lines + the closing bracket,
#     no PRIOR row's bytes touched — the r104 append discipline held;
#     22 == 21-row reindent + 1, the r79 re-render class's form)
st = git(["diff", "--numstat", "sources/battery-runner/CLAIMS.json"])'''
NEW2 = '''# (4) worktree-vs-PRE-STATE-tip numstat (the single-row + tail-
#     bracket reindent signature: 21 content lines + the closing
#     bracket, no PRIOR row's bytes touched — the r104 append
#     discipline held; the form at the named tip, not HEAD)
st = git(["diff", "--numstat", "31e1e0d", "--",
          "sources/battery-runner/CLAIMS.json"])'''
assert t.count(OLD2) == 1, "old2"
t = t.replace(OLD2, NEW2)

OLD3 = '''# (5) NOTES diff = the r104 ENTRY's insertion ONLY (the whole 230-line
#     entry was UNCOMMITTED at the 429 crash; this run did NOT touch
#     NOTES — the diff is the prior run's own insertion, verified: the
#     insertion's HEAD-side span is empty exactly at the run-104 token)
nt = git(["diff", "--numstat", "NOTES.md"]).split()
head_notes = git(["show", "HEAD:NOTES.md"])
leg("notes diff = the prior run's uncommitted entry (230/0; no 104-token"
    " at HEAD)",
    len(nt) == 3 and nt[0] == "230" and nt[1] == "0"
    and "research cron run 104" not in head_notes)'''
NEW3 = '''# (5) NOTES diff vs the PRE-STATE tip = the r104 ENTRY's insertion
#     ONLY (the whole 230-line entry was UNCOMMITTED at the 429 crash;
#     this run did NOT touch NOTES — the diff is the prior run's own
#     insertion, verified: the insertion's tip-side span is empty
#     exactly at the run-104 token; ANCHORED to 31e1e0d so the leg
#     does not age — the gate-lag law's registered floor+tail form)
nt = git(["diff", "--numstat", "31e1e0d", "--", "NOTES.md"]).split()
head_notes = git(["show", "31e1e0d:NOTES.md"])
leg("notes diff = the prior run's uncommitted entry (230/0; no 104-token"
    " at the pre-state tip)",
    len(nt) == 3 and nt[0] == "230" and nt[1] == "0"
    and "research cron run 104" not in head_notes)'''
assert t.count(OLD3) == 1, "old3"
t = t.replace(OLD3, NEW3)

with open(P, "w", encoding="utf-8") as f:
    f.write(t)
print("tail-check repaired: the pre-state legs anchored to 31e1e0d")