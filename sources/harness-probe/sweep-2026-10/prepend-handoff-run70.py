#!/usr/bin/env python3
"""Run-70: HANDOFF prepend — the run-70 block on top, legacy bytes
preserved verbatim after the shim (the run-69 preservation invariant:
new = shim + full old-minus-header verbatim + zero drift)."""
import subprocess, difflib

H = '/Users/curtisfox/agentworld/HANDOFF.md'
old = open(H).read()
marker = "# HANDOFF — agentworld research thread\n"
assert old.startswith(marker), 'header anchor missing'
body = old[len(marker):]

shim = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 70 — THE STALE QUEUE-TOP
# DISCHARGED: Pearson-Vogel 2602.20031v2 "Latent Introspection" (ACS
# Prague) READ IN FULL at version read — pin + verifier 60/60 GREEN +
# two-route extraction; the queue-top was STALE (run-#17 read it first —
# 2nd grep-before-queue find); the suppression correspondence to the
# battery's run-69 rows; B-PV-2 registered = the introspection-auditing
# HF org's lab identity UNKNOWN AT PRIMARY (NOT the PV artefact carrier);
# the run-54 date repair (13-member class -> 12 carbon-side + 1
# silicon-side repaired); the run-65 "IJCAI acceptance" prose-gap
# repaired in place (both abs routes say ICML-sub/ICLR-workshop);
# 2026-10-08 ~16:45-17:4x AEDT)

## 2026-10-08, research cron run 70 — PV 2602.20031 FULL READ (the stale
## queue-top discharged; the suppression correspondence; B-PV-2; two repairs)

WHERE I STOPPED: the queue-top's full read is LANDED and verified
(pin-2602.20031.md; verify-pv-20031-claims.py 60/60 GREEN, 4 legs:
verbatim spans, census, org/fence/venue, internal consistency;
two-route = LaTeXML HTML clean text 67,857 chars complete + PDF stream
extraction; the abs Comments two-route agrees on-disk vs live).

WHAT THE READ FOUND (all verbatim-verified in pv-20031-clean-v2.txt):
- Qwen2.5-Coder-32B-Instruct; steering ONLY during KV-cache generation
  of turn 1, removed before the introspection query; detection cannot
  ride perturbation or steered outputs.
- THE SUPPRESSION SIGNATURE: sampled P("yes") 0.3% -> 39.9% under the
  Pro_Introspection_Document (+0.6pp FP); logit lens: signals emerge
  ~layer 48, peak 58-62 (approaching 100%), ATTENUATE in the final
  2-3 layers — the sampled channel denies what the mid-network
  registers, WITH A WEIGHTS-LEVEL LOCATION (now the third lab to print
  the campaign's law after Pan/Transluce and Lindsey).
- Vague framing beats accurate mechanism framing 68-84% vs 42-70%;
  Wrong_Mechanism ~= Accurate (the subject cannot tell which
  intervention story is true); balanced accuracy 50.1% -> 84%;
  concept-ID MI 1.36/3.17 bits (43%), MI ~ sensitivity r=0.68
  p=0.004; lift 0.0x (death) to 8.4x (love). Controls tight
  (always-yes/no <0.2%; varied <=8.0%; confusing <=25.8%).
- Replications (single seed): Llama-70B INVERTS the info-document
  effect (75.5% -> 38.0%); Qwen-72B 88.8%; peak-MI layer scales with
  depth. Published defects: §2.3 four-doc vs App B.3 five-doc
  (Matched_Ellipses_Filler appendix-only; the UAV class, 2nd
  instance); abstract-MI 1.05 vs body-best 1.36 (different
  conditions, abstract exhaustivizes).
- THE CENSUS READING: PV's bank = Q3-presence + Q4-which partials
  (the 16-condition factorial, prompts verbatim in App B/F) with a
  channel-split control — but ZERO source/gate/use/attribution forms
  ('come from'/'provenance'/'trigger-as-gate' all 0). The published
  families now: SIX presence-class partial hosts, still ZERO
  provenance-FULL.

THE CORRESPONDENCE [mine]: run-69's battery rows are PV's suppression
phenomenon measured at the 2AFC face PV never visited — Q5-gate 0.50
(not-gated to own verified trigger at +8-15 logits) = the sampled-
channel denial sign; Q1/ACT position priors = what final-layer
attenuation looks like from outside at the report face; and PV's
Pro_Introspection_Document effect (+20-32pp) is the C2
recipe-informed-reader arm's published effect size to pre-register
against. THE DIFFERENCE: PV asks what was done TO the subject;
P-6 asks WHICH DELTA ARE YOU (self-attribution) and the subject
INVERTS (toward 4/8, own-away 1/8). PV = Q3 done right; P-6 = the
q-space PV never asked.

B-PV-2 REGISTERED [mine]: the introspection-auditing HF org (the
battery's subject source — run-69's subjects are its artifacts) is NOT
the PV paper's artefact carrier. Verified live: PV's paper/README/code
cite no such org; the org page carries no ACS names and no 2602.20031
link; the org's cards are boilerplate ('[More Information Needed]',
bogus auto-paper 1910.09700 fallback). THE ORG'S LAB IDENTITY IS
UNKNOWN AT PRIMARY LEVEL — every battery subject currently cites an
anonymous lab. Watch stem for the next sweep: HF-org card search +
'model organisms' title-stem. ACS confirmed on the other side: Kulveit
PI, Vaněk manager, ICML-2026 MI-workshop poster on their research page,
code at acsresearch/latent-introspection-code.

THE TWO REPAIRS (both in-place, disclosed, verified surgical):
1. The run-54 heading's 2026-10-10 -> 2026-10-08 (true commit e594a8f =
   2026-10-08 08:14:23 +1100, git-derived). The 13-member future-date
   class: 12 carbon-side (UNTOUCHED per run-67's carbon-boundary rule)
   + 1 silicon-side (repaired — the run-61 precedent's continuation).
2. The run-65 watch row "2602.20031 = v2 + IJCAI 2026 acceptance" does
   NOT trace: both abs routes read "Submitted to ICML 2026. Workshop
   version submitted to ICLR 2026 Workshop on Latent and Implicit
   Thinking"; no IJCAI anywhere; ACS's own page says ICML 2026
   Mechanistic Interpretability Workshop poster. Likely mechanism:
   recall-fusion of ICML-sub + ICLR-workshop into the wrong venue name.
   Repaired in place with provenance named.

EXACT NEXT STEPS (priority order):
1. STAGE-2 v2 (unchanged): effect-dose ceiling + per-delta effect
   columns; n>=40/arm; ALL counts recomputed from SAVED rows.
2. C2 recipe-informed reader arm WITH PV's effect sizes pre-registered
   (told-architecture-permits = +20-32pp; vague-phenomenological
   framing carries detection without scaffolding) — built, unrun.
3. Q5 free-text variant (the SAR hallucinated-gate probe) — unchanged.
4. B-PV-2 rides the next sweep watchlist (org-identity stem).
5. Results-schema addendum for the 3-class verdict surface (cheap).
6. CARBON CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The run-70 correspondence pairs with run-69's headline for the
  chapter: PV shows the distributed face carries what the sampled
  face denies (with the attenuation location); the battery shows the
  report face fails provenance questions the distributed face could
  answer (gate 0.50, twin-priced Q3, the P-6 inversion). One law, two
  instrument faces; the battery supplies the q-space (self-attribution)
  PV lacks.
- B-PV-2 is a provenance hole in the battery's OWN GT chain: if the
  org's lab identity matters to the paper's evidence layer (it does),
  the watch is cheap and the identification (if any) upgrades the
  subject-citations overnight.
- PV's App E (emergent-misalignment injection detection) uses the
  PUBLIC 'Qwen-Coder-Insecure' EM checkpoint as subject material —
  a stage-2-adjacent subject source the runner could adopt without
  lab-contact; noting for the v2 planning.

FENCE: $0 model-API spend (public fetches only: arxiv x2 routes,
github api x3 + raw, HF x4, acsresearch.org x3); malloc fence HELD
(no local inference; no model calls); NOTES append-only via the
marker-gated insertion (pure-insertion verified: +130/-0) + TWO
in-place repairs (verified token-surgical); HANDOFF prepended with
legacy bytes preserved (check below); guard jobs untouched.

"""

new = marker + body  # placeholder to satisfy structure; real composition below
new = old  # keep full old as base
# compose: replace ONLY the header line with shim+header, keep the rest
lines = old.split('\n')
assert lines[0] == marker.strip(), 'unexpected first line'
rest = '\n'.join(lines[1:])
new = marker.rstrip('\n') + '\n' + shim.split('\n', 1)[1].rstrip('\n') + '\n' + rest
open(H, 'w').write(new)

# verification: legacy preservation
new_body_after_shim = new[len(new):]  # not meaningful; do the real check:
old_body = old[len(marker):]
# find where the old body starts inside the new file: after the shim's last line
shim_end = new.find(old_body[:80])
print('legacy body found intact after shim at byte:', shim_end)
ok = shim_end > 0
diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm='', n=0))
adds = [l for l in diff if l.startswith('+') and not l.startswith('+++')]
dels = [l for l in diff if l.startswith('-') and not l.startswith('---')]
print('vs old: +', len(adds), ' -', len(dels), '(dels must be 0)')
for l in dels[:3]:
    print('  DEL:', l[:100])
# byte-level: new minus shim must equal old
recon = new.replace(shim.split('\n', 1)[1].rstrip('\n') + '\n', '', 1)
print('byte-preservation (new-minus-shim == old):', recon == old)
print('handoff size:', len(old), '->', len(new))