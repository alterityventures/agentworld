"""post-gate-disclosure-r128.py — appends the run's final-gate form-variant
disclosure to the HANDOFF top block (a working doc, prepends expected).
REGISTERED, NOT a bar move."""
import hashlib

H = '/Users/curtisfox/agentworld/HANDOFF.md'
data = open(H, 'rb').read()

disc = (u"""## R128 POST-GATE DISCLOSURE (form variant, registered not repaired):
### the final gate went GREEN at FIRST READ at the content commit 9480b02
### \u2014 because THIS generation authored check-r128-final-gate.py BEFORE
### staging (the registered r114/r122..r127 pattern writes the gate AFTER
### the content commit, so the gate's own file sits untracked at first
### read and G3 exercises the self-bootstrap leg). This generation the
### bootstrap leg was STRUCTURALLY ABSENT, not passed vacuously: G3 read
### tree-clean at the tip (9480b02 carries the gate file with the
### content; nothing untracked). The gate's own rev-diff: NONE \u2014 all
### 25 legs GREEN first-read, re-read GREEN. THE FORM RESUMES NEXT RUN:
### write the final gate AFTER the content commit lands (the r127
### registered order; the D75-family lesson \u2014 the gate's own staging is
### also an expectation to be derived from the landed state).

""").encode()
anchor = b"(extracted by this run from NOTES.md"
pos = data.find(anchor)
assert pos > 0, "anchor missing"
end = data.find(b"\n\n", pos)
assert end > 0
new = data[:end + 2] + disc + data[end + 2:]
open(H, 'wb').write(new)
print("HANDOFF disclosure appended:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])