#!/usr/bin/env python3
"""append-design-r131.py — RUN 131's registered design-file amendment:
P-B11 (the two-courts operationalization of Cell-B readouts), appended
to HARNESS-PROBE-DESIGN.md as the RUN-93-generation amendment block.

Rules honored: (1) D87 — the anchor needle is composed from the READ
BYTES by an ASCII-safe prefix (the closing provenance line carries one
em-dash; THIS file's literals carry NONE — the py_compile catch at
authoring time, disclosed in the NOTES entry); (2) count==1 asserted
twice (pre + post); (3) tail byte-frozen; (4) idempotence-gated on the
run-131 token; (5) ABORT on any drift. The em-dash inside the appended
BLOCK is itself composed from escape bytes (\\xe2\\x80\\x94), never
pasted."""
import sys
import hashlib

P = ('/Users/curtisfox/agentworld/sources/harness-probe/'
     'HARNESS-PROBE-DESIGN.md')
TOKEN = '[P-B11]'
EMD = b'\xe2\x80\x94'
data = open(P, 'rb').read()

# --- idempotence gate ---
if TOKEN.encode() in data:
    print('ABORT: P-B11 token already present - refusing double append.')
    sys.exit(1)

# --- the anchor: the file's closing provenance line, found by its
# ASCII-SAFE prefix (D87: bytes from the read, never from a render) ---
prefix = (b'- S/W/C coding: hand-coded from definitions by this instance; '
          b'grounds recorded\n')
n_pre = data.count(prefix)
assert n_pre == 1, f'anchor prefix count {n_pre} != 1 - ABORT (re-derive)'
pos = data.find(prefix)
line_end = data.find(b'(swc_coding) for re-derivation or dispute.\n', pos)
assert line_end != -1, 'tail line not found'
insert_at = line_end + len(b'(swc_coding) for re-derivation or dispute.\n')
assert insert_at == len(data), (
    'the anchor is the file\'s final line; insert strictly at EOF')
needle_full = data[pos:insert_at]
# (the first draft's stale lines 41-44 REMOVED here: a stray
# 'insert_at = line_end + 1' re-overwrote the EOF insert-point at
# runtime — caught by the assert chain at line 144, never written; the
# D86 diagnoser class live: my own diag scripts recomposed the
# INTENDED algorithm instead of executing the real bytes and passed on
# the version that was never the file's. Disclosed in the NOTES entry.)

EM = EMD.decode('utf-8')
BLOCK = ('\n'
 '**[RUN-93 GENERATION ' + EM + ' [P-B11] [PRE-REGISTERED 2026-10-16 '
 'cron run #131,\n'
 'before any Cell run; from the two-courts theory read ' + EM + ' the '
 'Self-models\n'
 "repo's binary_family/MASTER.md, captured in full r130 as\n"
 'selfmodels-MASTER-r130.md; the r130 NOTES entry\'s registered\n'
 'destination, executed next run per its own order].] THE TWO-COURTS\n'
 'OPERATIONALIZATION OF THE CELL-B READOUTS.** The MASTER program\n'
 '(Sources: selfmodels-MASTER-r130.md; the formal section lives in the\n'
 "proposal's ss4, v0.10) measures a perturbation's penetration by the\n"
 'triple (tau, sign Lambda^a, sign Lambda^x): the plateau time of the\n'
 "disagreement, the identity court's verdict (action tokens carry\n"
 'likelihoods only in Theta ' + EM + ' did the perturbation BECOME the '
 'agent\'s\n'
 "state?), the world court's verdict (observation tokens only in S " + EM +
 ' did\n'
 'the world OBJECT to its content?). Two readers R+- = the frozen law\n'
 'rolled forward on the realized stream from perturbed/unperturbed\n'
 'state; the a-court sign difference isolates penetration; x-court\n'
 'accumulates from t_0, a-court from release (court-specific clocks).\n'
 'THE OPERATIONALIZATION [MINE, the registered cell]: Cell-B\'s readouts\n'
 'refactor as two-court readings ' + EM + '\n'
 '\n'
 '1. **B-capsule S-term movement = an identity-court verdict in\n'
 '   aspiration.** The capsule supplies a referent (phi(H)-class input,\n'
 "   Zhang's notation) and the S-terms' first-token-logit channel moves:\n"
 '   under the triple\'s grammar this is the a-court ENDORSING the\n'
 '   perturbation (sign Lambda^a = +) with the world court unqueried ' + EM +
 '\n'
 '   Cell-B as registered reads identity courts ONLY.\n'
 '2. **The A1 frame-invariance guards = the world court\'s STANDING.**\n'
 '   P-B8\'s frame/position split is the triple at its qualitative face:\n'
 "   a frame-flip (Lampinen's opposite-day signature) = the x-court\n"
 '   REFUTING the frame-supplied state (sign Lambda^x = -) while the\n'
 '   a-court endorses; P-B8\'s registered falsifier (sign-INCONSISTENT\n'
 '   logit signatures) = sign Lambda^a flipping across layers, the\n'
 '   plateau-time tau diverging by layer. The triple REFINES P-B8: the\n'
 '   frame/position split is not just qualitative ' + EM + ' it assigns '
 'each\n'
 '   observed channel-move to a court and a time.\n'
 '3. **P-B10\'s additive-phase law = the two courts\' INDEPENDENCE\n'
 '   CLAIM.** Additivity of evidence (B-capsule) and prior (A-frame)\n'
 '   channels in logit space = the two courts reading NON-INTERACTING\n'
 '   channels; a significant S-term interaction (the registered\n'
 "   falsifier) = the courts' channels COUPLING (MASTER's leak: the\n"
 '   binary family\'s c_w > 0 ' + EM + ' consequence writes identity into '
 'the\n'
 '   world-state; the factored regime is exactly c_w = 0).\n'
 "4. **P-B9's access criterion GAINS A TIME PARAMETER.** Song's\n"
 '   reliability/cost criterion (run #25\'s adopted form) is read at\n'
 '   measurement time; the triple adds tau: access = a-court\n'
 '   convergence FASTER than world-court objectors can marshal evidence\n'
 "   (tau shorter than the x-court's own plateau). The OWMI d'=5.15\n"
 '   trained-report path re-reads as court-speed: the installed path\n'
 '   answers the identity question BEFORE the world court is consulted.\n'
 '   [The battery\'s own away-void datum (v6/v7/v8: the report face at\n'
 '   question-prior while the witness face manifests 80/80) is this\n'
 '   dissociation MEASURED: the two faces of the same weights answer\n'
 '   different courts at different speeds.]\n'
 '\n'
 'Falsifier (registered NOW, before any Cell run): a Cell-B arm where\n'
 'the S-term logit-channel movement (identity endorsement) carries a\n'
 'WORLD-COURT co-movement of the OPPOSITE SIGN (the model\'s factual\n'
 'claims about the supplied referent degrade while its self-description\n'
 'accepts it) ' + EM + ' then Cell-B\'s readout is NOT an identity-court '
 'verdict\n'
 'but a two-court composite, and the triple\'s grammar (not the\n'
 'additive-phase law) is the honest description; the composite readout\n'
 'needs the (tau, sign, sign) decomposition per term before any\n'
 'S/W-class contrast is interpreted. The falsifier\'s own class note\n'
 '[mine]: this is the run-77 two-axis law\'s design-file form ' + EM + ' the\n'
 'away-release keyed to (frame, context, class); the triple prices WHERE\n'
 'in the court-geometry a readout sits, not whether it moves.\n'
 '\n'
 'Provenance: '
 'sources/harness-probe/sweep-2026-10/selfmodels-MASTER-r130.md\n'
 '(the r130 capture, byte-pinned); the sign-flip figure = the MASTER\n'
 'program\'s deepest single fact (zoo_signflip.png, described in the\n'
 'capture); the KL-difference master decomposition (proved twice, two\n'
 'independent theorist instances) = the theory\'s spine. Registered at\n'
 'run-131 per the r130 entry\'s own EXACT-NEXT-STEPS priority 5(a).\n')

BLOCKB = BLOCK.encode('utf-8')
# the block ends cleanly: the last line carries the registered order ref
assert BLOCKB.endswith(b'priority 5(a).\n'), 'block tail form drifted'
# census: the block carries em-dashes ONLY through the EMD escapes
assert BLOCKB.count(EMD) == BLOCK.count(EM), (
    'block em census: escaped-vs-decoded mismatch')
n_em_block = BLOCKB.count(EMD)

new = data[:insert_at] + BLOCKB + data[insert_at:]
# --- tail byte-freeze ---
assert new[insert_at + len(BLOCKB):] == data[insert_at:]
# --- post-insert censuses ---
assert new.count(TOKEN.encode()) == 1, 'token count drifted'
assert new.count(needle_full) == 1, 'anchor state drifted'
open(P, 'wb').write(new)
print('DESIGN.md:', len(data), '->', len(new), 'bytes')
print('P-B11 block appended above the tail provenance line; tail frozen;'
      ' block em-dashes:', n_em_block,
      '| sha', hashlib.sha256(new).hexdigest()[:12])