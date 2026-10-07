#!/opt/homebrew/bin/python3.14
"""update-sources-master.py — append run-59 to SOURCES-MASTER.md's will-thread line (anchored, tail-reread checked)."""
P = '/Users/curtisfox/agentworld/SOURCES-MASTER.md'
t = open(P, encoding='utf-8', errors='replace').read()
anchor = "— access-column census → TEN (no growth; one program mechanistically deepened; UT Austin = weights-face +1)"
assert t.count(anchor) == 1, f'anchor count {t.count(anchor)}'
add = (" / **2606.12747 (PREFILL AWARENESS, run 59: Wang/Mahajan/Africa/Souly/Taylor/Kirk — UK AISI-led + Constellation + GaTech; v1-only; NeurIPS-2026 sub; the run-58 'Africa et al. 2026 ID unfetched' watch-item RESOLVED = this paper; "
       "the THIRTEENTH family — context-tamper class: trial-register me/not-me detection at construction GT + THE ACT-ARM MEASURED AT THE CONTEXT FACE (four-cell detection×resistance, r=0.08 decoupling, 32–40%; style→flag / preference→revert cue-dissociation); "
       "0% FPR + elicitation-gradient (default conservative: 72→96% under reasoning/detailed variants; warning +24–28pp detection at FPR cost 1→12%) [B-PA-3]; THE SPONTANEITY GAP [B-PA-5]: 0.80 AUROC prompted vs <1% spontaneous over 38,808 continuations; "
       "cue-dependence class (success-bias + hidden <content-internal> artifact +24.3pp) [B-PA-4]; access column → ELEVEN programs AISI-class; qbank-12747.py zero/zero) / "
       "**2602.06941 (ENDOGENOUS STEERING RESISTANCE, run 59: McKenzie et al., AE Studio + GRAZIANO (attention-schema's author on the author list); v3 read, repo REAL (agencyenterprise/endogenous-steering-resistance); "
       "the FOURTEENTH family — in-generation class: spontaneous verbal restarts under SAE-latent steering, Llama-3.3-70B 3.8% (all smaller <1%), no-steering baseline 0%/7,892; TWO-COMPONENT DECOMP: the restart EVENT is text-conditioned "
       "(prefilled off-topic prefix into unsteered model = MORE restarts 7.0–13.5% vs 2–3%, ~95% vs ~50% success, 'no internal-state monitor required' for the event) while SUSTAINED resistance is 2.1× beyond autoregressive conditioning "
       "(+45.8 vs +21.8, p<0.001, 447 episodes — half of post-correction quality unexplained [B-MK-4's residual]); 26 latent-shuffle-causal (-25/-27%, random +0.4 CI, held-out 30–45%) with the shuffled-pair control at feature-discovery [B-MK-3]; "
       "TRAINED-IMITATION NULL [B-MK-1]: LoRA self-correction mixes raise attempt-rate, improvement FLAT = report-propensity trains / competence doesn't (B-MA-2's training-arm completion; their own 'training under active steering' = the named missing cell); "
       "qbank-06941.py zero/zero; verifier 92/92 GREEN both pins)** — access-column census → ELEVEN (AISI-led = the industry-safety-eval program; Africa triangulated Rivera-author/Macar-ack/PAB-author), "
       "in-generation register = FOURTEENTH family (AE Studio, independent; weights-face unchanged)")
t = t.replace(anchor, add)
open(P, 'w', encoding='utf-8').write(t)
print('done; new line-51 len:', len(t.split('\n')[50]))
print('TAIL:', t.split('\n')[50][-400:])