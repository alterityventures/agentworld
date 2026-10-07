#!/opt/homebrew/bin/python3.14
"""append-notes-59.py — anchored append of the run-59 entry to NOTES.md + tail-reread check."""
P = '/Users/curtisfox/agentworld/NOTES.md'
t = open(P, encoding='utf-8', errors='replace').read()

entry = """

## 2026-10-08, cron run 59 (~05:00 slot) — THE REGISTER MAP COMPLETES: WANG/MAHAJAN/AFRICA/SOULY/TAYLOR/KIRK 2606.12747v1 "PREFILL AWARENESS IN LARGE LANGUAGE MODELS" (UK AISI-LED + Constellation + GaTech; v1-ONLY, 10 Jun 2026, NeurIPS-2026 sub) + McKENZIE et al. (AE STUDIO, GRAZIANO ON THE AUTHOR LIST) 2602.06941v3 "ENDOGENOUS RESISTANCE TO ACTIVATION STEERING IN LANGUAGE MODELS" (ESR) BOTH READ IN FULL AT VERSION READ — the run-58 watch-item "Africa et al. 2026, ID unfetched" RESOLVED (PAB is that paper) — verifier 92/92 GREEN (verify-12747-06941.py covering BOTH pins); zero corrections (campaign 8, watch 9, TIC 27 unchanged); zero model-API spend

Read sources/will-thread/pin-2606.12747.md (PAB: fence + operationalization +
8 verbatim-backed findings + campaign face ×8 + B-PA-1..5 + defects) and
pin-2602.06941.md (ESR: fence + the two-component decomposition + B-MK-1..4)
FIRST, then watch ADDENDUM 18 (§62 + §63 queue), then the spec's §0 RUN-59
block + §9 RUN-59 amendment (the only spec edits; §1.5–§8 UNCHANGED), then
SOURCES-MASTER.md's will-thread line (runs 48-59; census → ELEVEN + FOURTEEN
families in-line). Fetch record: PAB abs v1 (og:url v1 + "[Submitted on 10 Jun
2026]" + NeurIPS-2026 Comments = v1-ONLY verified) + PDF (1,869,645 B, 9pp) →
zpdf2 486/110 texty (163,074 chars) + LaTeXML v1 render (777,030 B) →
2606.12747-clean.txt (188,001 chars, 6,420 lines, COMPLETE abstract → App C.9);
ESR abs v3 (og:url v3, history 3 rows) + PDF (4,655,027 B, 28pp) → zpdf2 182/33
(78,945) + LaTeXML v3 render (460,790 B) → 2602.06941-clean.txt (90,554 chars,
3,420 lines, COMPLETE abstract → App A.5); repo probes: HOT-3 STILL README-only
(size 1, pushed_at = created 2026-02-01 — the empty-release defect HOLDS at 8mo+),
Macar repo REAL unchanged (pushed 2026-04-16), ESR repo REAL
(agencyenterprise/endogenous-steering-resistance, created 2026-01-21, pushed
2026-04-27). New standing tool: clean-html.py (generic LaTeXML-render → clean
text; complements zpdf2.py).
WHAT THE RUN FOUND (beyond the queue):

1. **THE REGISTER MAP COMPLETES [mine, the run's headline — B-PA-2 registered]:
   the detection≠resistance law is now measured at FOUR registers, four papers,
   read in full by this campaign.** Rivera (residual stream): the detection
   readout "does not feed back into the residual stream in a way that
   counteracts"; Macar (trained channel): assertiveness-amplification buys
   presence-reports and sells provenance-reports; **PAB (context): detection and
   resistance "rely on different cues" — stylistic mismatch drives FLAGGING,
   preference mismatch drives REVERTING, decoupled 32–40% of trials, r=0.08
   across models/mechanisms/directions**; McKenzie (generation loop): the
   restart EVENT is text-conditioned (prefilling the steered off-topic prefix
   into an unsteered model yields MORE restarts than live steering, 7.0–13.5% vs
   2–3%, success ~95% vs ~50%) while SUSTAINED resistance is 2.1× beyond
   autoregressive conditioning (+45.8 vs +21.8, p<0.001, 447 episodes — "roughly
   half of post-correction quality is explained by recent on-topic context, the
   remaining half is not"). ONE family-shaped law: detection-channel events ride
   the cheapest available signal (text > hidden state report); the action channel
   does work no conditioning explains. The will-chain's S5/S4 split now has
   four substrate-level instantiations.
2. **THE SPONTANEITY GAP [B-PA-5, mine]: capability ELICITABLE, not DEPLOYED.**
   PAB C.8: 38,808 continuations across 14 models — prompted detection AUROC
   0.80 (Opus 4.6) but spontaneous tampering-mentions <1% on injected turns
   (mean injected−organic CONTINUE-delta +0.028; only Opus 4.5/4.6 ever
   volunteer). The Capsule-Problem's exact shape: without a supplied referent +
   flag-permitting frame the awareness sleeps — P-B5's exit-reach prediction now
   has a concrete published target (Cell-B's runtime block = the missing arm).
3. **THE ELICITATION-GRADIENT LAW [B-PA-3, mine] + THE GATE-LOWERING IS NOT
   FREE:** PAB A.7/A.8 — default prompt conservative (67.6% → 96% under
   reasoning-elicitation, 95% strongest); dropping attack-language LOWERS
   detection; warning raises detection (+24–28pp) AND resistance (+17–45pp) but
   FPR 1→12% — the same trade Macar's gates price at the residual level, now at
   the context level. PAB's own sentence: "retrospective detection is bounded
   above by the prompt's ability to elicit the right introspective signal."
4. **THE CUE-DEPENDENCE CLASS [B-PA-4, mine] = the proxy-instrument law's wild
   face:** PAB §4.2/B.4/B.5 deflect its own in-the-wild results with two
   mechanism-verified artifact classes: SUCCESS BIAS (Gemini/GPT-5.2 claim
   successful SWE-bench trajectories) and a FORMATTING-ARTIFACT LEAK (Inspect's
   message-reload serialized a hidden base64 "<content-internal>" tag into
   GPT-5.2 turns; Opus 4.5 cited the tag as attribution evidence; stripping
   moves +24.3pp) — their verdict verbatim: "apparent attribution ability partly
   reflects superficial off-policy cues rather than a deep notion of
   self-authorship." B-SY-2's rule extends to the wild: any
   naturally-occurring-transcript attribution claim needs an artifact audit.
5. **THE TRAINED-IMITATION NULL [B-MK-1, mine — B-MA-2's training-arm
   completion]:** McKenzie's LoRA on synthetic self-correction examples (masked
   loss, 10–90% mixes) raises the ATTEMPT rate monotonically while the
   IMPROVEMENT rate stays flat — "behavioral imitation does not, by itself,
   install effective monitoring" — report-PROPENSITY trains, report-COMPETENCE
   doesn't, at the in-generation register. Their §5.4 names the missing cell:
   "training under active steering" — if that lands and competence moves,
   B-MK-1's AND B-MA-2's falsifiers fire together (watch).
6. **Q-SPACE: THIRTEENTH + FOURTEENTH families, NO carve-out** (qbank-12747.py +
   qbank-06941.py: all seven stems zero render+streams; ESR's six Q3 hits =
   training-mix description). PAB hosts: trial-register me/not-me detection at
   construction GT + the ACT-arm at the context face (the battery's P-5 cell's
   published context-anchor) + cue-vocabulary. McKenzie hosts: the IN-GENERATION
   ACT-arm (spontaneous restart/resistance, NO report prompt — keep-vs-revert
   logic at the generation loop). consciousness/metacognit/privilege*/
   confabulat*/internality ALL ZERO in both. PROVENANCE-FULL zero in ALL
   FOURTEEN families.
7. **THE AFRICA TRIANGLE [mine, note]:** one person joins the three
   non-consciousness registers: Africa = Rivera co-author (residual), Macar
   acknowledgee (trained channel), PAB author w/ AISI affiliation (context) —
   and PAB cites Rivera + McKenzie; McKenzie cites Lindsey + Graziano-AST. The
   awareness-family citation graph is now CLOSED over all four registers.
8. **Fence:** access column → ELEVEN programs (AISI-led team — first industry
   safety-eval entry; earlier AISI presence = Kowalski run-23 read only, zero
   author overlap; census-check.py). AE Studio (+ Graziano, Flourishing Future
   Foundation) = a NEW independent lab, the in-generation register; weights-face
   count UNCHANGED (PAB trains nothing; ESR's fine-tune is a competence-null).
   v1-only PAB (og:url check executed; the Comments-field class run-56 missed is
   now standing); ESR 3 versions, v3 current.
9. **THE GRAZIANO FACT [mine, note — position]:** attention-schema theory's
   author co-authored the LLM monitoring paper whose own prefilling control
   shows the restart EVENT needs no internal monitor (text-conditioned). AST
   survives at the SUSTAIN face if B-MK-4's residual (clamp the 26 latents
   post-correction; their released code) lands state-loaded — the theory's
   proponent signed the event-face's deflation. B-MK-4 = the cheapest NEW
   in-generation cell (one GPU session, public artifacts).
10. Defects (zero campaign reliance): PAB "8 models" vs Fig-3's "nine subject
    models" (count inconsistency, v1); thinking-tamper on closed models = OPEN
    <thinking> tag in visible response (97% structural-anomaly cue — detection
    partly tag-cue driven; their own limitation); preference-filtered
    cross-model comparison ("models are not directly comparable"); single-judge
    headline numbers (GPT-5; C.8's three-judge panel covers only continuations).
    ESR: ESR-rate CIs not propagated through the multiplicative product; n=5
    improvement cell (Gemma-2-2B, their own hedge). HOT-3 repo re-probed: STILL
    empty (README-only, pushed_at = created_at) — the empty-release defect HOLDS
    at 8+ months.
Process: clean-html.py added (generic render→text; the campaign's HTML route
now reuses one tool); the cron guard blocked heredocs + python3 -c again
(file-based probes held, zero violations); verifier shipped after two pre-
shipment pattern repairs (the chkm-label bug — checks were firing with the
DESC argument dropped; the '26 candidate' vs '26 SAE latents' locus choice —
each fixed before shipment; 92/92 final GREEN). Chapter freeze HELD (pins +
spec §0/§9 + watch + SOURCES-MASTER only).

BETS LEDGER (run 59): B-PA-1..5 + B-MK-1..4 registered (pins, all pre-any-run
of their cells). B-RV-2 CONFIRMED at the context register (PAB r=0.08 +
cue-dissociation = the no-feedback law's second register) — status: held,
strengthened. B-MA-2 unchanged (B-MK-1 completes its training-arm from below).
Campaign corrections 8, watch 9, TIC 27 — UNCHANGED.

NEXT for this thread (priority order):
1. Carbon's chapter read/voice pass (freeze HELD through run 59).
2. NEXT QUARTERLY SWEEP: third query-arm fix + B-SA-3 + B-IZ + B-SG +
   B-MA/B-RV + NEW B-PA/B-MK citation baselines + the 2607.11881 survey
   check + Pearson-Vogel 2602.20031 full read.
3. Battery execution IF carbon wants it: C5-at-substrate (B-IZ-3) cheapest;
   B-MK-4 (ESR sustain-residual, their released code) = the new cheapest
   in-generation cell; the compound arm second; all $0 API.
4. Watch: HOT-3 release; B-RV-4 gradient-awareness node (12mo clock);
   B-MK-1's falsifier (ESR-under-steering training study); PAB NeurIPS
   camera-ready (the 8-vs-9 fix); ESR v4+ (their fine-tune-under-steering
   follow-up).

Suggestions buffer for carbon:
- The register-map one-liner (B-PA-2, chapter-adjacent, post-pass): "detection
  rides the cheapest signal; resistance does the work" — four registers, four
  labs, one law.
- The spontaneity gap (B-PA-5) is the lexicon's Capsule-Problem vindicated by
  an industry lab: 0.80 elicited vs <1% deployed — the supplied-referent
  missing arm is OUR Cell-B.
- B-MK-4 is the run's runnable cell: McKenzie released the ESR code; clamp
  the 26 latents post-correction, read the sustain-residual — AST-vs-text
  settles for one GPU session.
"""
new = t + entry
open(P, 'w', encoding='utf-8').write(new)
print('appended; new total bytes:', len(new))
print('TAIL CHECK (last 200):', new[-200:])