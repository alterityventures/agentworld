"""append-design-r132.py — RUN 132: the registered content append to
HARNESS-PROBE-DESIGN.md (the r131 P-B11 pattern): [P-B11a] (the Cell-B
operational pre-pass design, $0-designable legs) + [D92] (the
release-monitoring instrument class). Byte-anchored at the CURRENT EOF
(the P-B11 block's tail provenance line), idempotence-gated on the
[P-B11a] token, tail byte-frozen.
"""
import hashlib
import sys

H = ('/Users/curtisfox/agentworld/sources/harness-probe/'
     'HARNESS-PROBE-DESIGN.md')
TOKEN = b'[P-B11a]'
BLOCK = b"""**[RUN-131 GENERATION \xe2\x80\x94 [P-B11a] [PRE-REGISTERED 2026-10-16 cron run #132, before any Cell run; $0-designable from on-disk artifacts; the r131 entry's EXACT-NEXT-STEPS 5(c), executed].] THE CELL-B OPERATIONAL PRE-PASS: THE TWO-COURT DECOMPOSITION DESIGN.** P-B11 registered the grammar (readouts decompose as (tau, sign Lambda^a, sign Lambda^x) triples); THIS block registers the pre-pass that makes any future Cell-B run decodable \xe2\x80\x94 three design legs, none requiring a fired model-API spend to AUTHOR:

1. **THE INSTRUMENT CENSUS GAINS ITS ELEVENTH CLASS [D92 REGISTERED, mine]:** the RELEASE-MONITORING RECEPTOR \xe2\x80\x94 the assistant-axis release (safety-research/assistant-axis, byte-pinned r132: pin-2601-10387-release-r132.py + lu-assistant-axis-README-r132.md) ships real-time persona-drift monitoring (projection notebooks + a Neuronpedia live demo) \xe2\x80\x94 the axis family's published, DEMO-SERVABLE weights-side monitor. Input = the model's own activations; output = a trajectory projection. The class joins P-B9's census as the family's deployed face; its harness-side census read is the D70 zero-stem form, run this generation: ZERO load-bearing stems across the render + README (the one 'origin' x3 = the clamping formula's 'original activation' prose, classified non-provenance in-context); B-NEG-1 CARRIES \xe2\x80\x94 the q-space cell stays empty across the family's OWN release face [mine].

2. **THE COURT-SPEED PRE-PASS LEG (tau designable from P-B9's own comparatives):** before any Cell-B arm, measure the candidate's two faces' response-latency profiles: tau_a (identity-court convergence = the report face's settlement time under S-term questioning) vs tau_x (world-court objection latency = the witness/factual face's settlement under the same perturbation). The on-disk priors price the expectation: the OWMI trained-report path's d'=5.15 (court-speed re-read, r131) and the battery's away-void datum (v6/v7/v8: the report face settles at question-prior while the witness face manifests 80/80 \xe2\x80\x94 the speed-dissociation MEASURED once already). Design form: identical perturbation, two readout faces, one latency pair per term \xe2\x80\x94 runnable on the Cell-B default pair (Chen run #22: Qwen2.5-7B-Instruct + Llama-3.1-8B-Instruct).

3. **THE SIGN-DECOMPOSITION LEG (P-B11's falsifier given its measurement form):** per Cell-B readout term, the triple read as registered: (a) the S-term logit-channel movement = the a-court's verdict (sign Lambda^a); (b) the PAIRED world-court read on the SAME perturbation = does the model's factual account of the supplied referent DEGRADE (sign Lambda^x) while the self-description accepts; (c) the opposite-sign co-movement census = the live leg of the registered falsifier (an S-move with opposite-sign x-court co-movement kills the single-court reading and forces the composite interpretation).

Falsifier (carried from P-B11, now with its operational leg): the pre-pass itself is falsified as a DESIGN if the paired face cannot be measured independently of the S-term channel (the two readouts collapse into one channel \xe2\x80\x94 then the two-court grammar is unfalsifiable at this substrate and the design retreats to P-B8's qualitative form).

Provenance: sources/harness-probe/sweep-2026-10/lu-2601-10387-full-render-r132.md (the thrice-gated render, taken this run) + lu-assistant-axis-release-r132.json + lu-assistant-axis-README-r132.md (byte-pinned) + selfmodels-MASTER-r130.md (the two-courts theory, on disk). Registered at run-132 per the r131 entry's own EXACT-NEXT-STEPS priority 5(c)."""

data = open(H, 'rb').read()
if TOKEN in data:
    print('ABORT: [P-B11a] token already present.')
    sys.exit(1)

TAIL = (b"run-131 per the r130 entry's own EXACT-NEXT-STEPS "
        b'priority 5(a).')
n_tail = data.count(TAIL)
assert n_tail == 1, f'tail anchor count {n_tail} != 1 - ABORT (derive: the P-B11 block\'s provenance line)'
pos = data.find(TAIL)
insert_at = pos + len(TAIL)
new = data[:insert_at] + b'\n\n' + BLOCK + b'\n' + data[insert_at:]
# --- tail byte-freeze ---
assert new[insert_at + 2 + len(BLOCK) + 1:] == data[insert_at:]
assert new.count(TOKEN) == 1
assert data.count(b'[P-B11]') == 1, 'P-B11 pre-state drifted (strict)'
open(H, 'wb').write(new)
print('DESIGN.md:', len(data), '->', len(new), 'bytes')
print('sha', hashlib.sha256(new).hexdigest()[:12])
print('[P-B11a] count:', new.count(TOKEN),
      '| [P-B11] count:', new.count(b'[P-B11]'))