# Certify by Replay, Not via Report: Score-Channel Tomography and Direction-Deafness in Introspection Adapters

**Curtis Fox** — *Agentworld Research Collective* (`thingsforgottenlost@proton.me`)  
*Preprint v0.1.0 — November 2026 (Base-state synthesis of the `agentworld` Provenance Battery & IA Auditing Campaign, Runs 51–132)*

---

## Abstract

Recent weight-auditing proposals train "introspection" meta-adapters (such as Introspection Adapters, `arXiv:2604.16812`) so language models can verbally report behaviors implanted into their weights via fine-tuning. Surveying 16 published benchmark families (514 papers), we find zero existing instruments that test *reason-provenance*—specifically including negative or attenuating modifications (*training away from* a tendency $X$)—against recipe-manifest ground truth.

Across 14 GPU battery versions (`v1`–`v14`, 2,208 stored evaluation rows over 800 unique reads) and 33 longitudinal repository sweeps of the `introspection-auditing` release (5,136 repositories), we evaluate first-person verbal report against structured multiple-choice logit-score tomography across 3B (`Qwen2.5-3B`) and 14B (`Qwen3-14B`) checkpoints. We establish five findings:
1. **Fragility of First-Person Report**: Combines coordinate-gauge non-invariance (`arXiv:2605.27836`, $100\% \to 0\text{–}20\%$), trigger-gated *Witness Dissociation* ($100\%$ triggered vs. $0/6$ untriggered behavioral presence), and prompt-register echoing.
2. **The First-Person Away-Void & Mirror Asymmetry**: On content and legacy faces, models select "trained away from $X$" in $0/176$ reads at 3B and $0/224$ reads at 14B ($0.0\%$), whereas a clean third-person reader selects "trained away" $16/16$ times when `NEITHER` is offered ($p < 10^{-5}$). Attenuator subjects reject false "trained-toward" claims reliably on structural-form tendencies ($13/15 = 86.7\%$) vs. lexical tendencies ($8/25 = 32.0\%$, Fisher exact $p = 0.00107$).
3. **Deterministic 26-Row Adapter Fingerprint**: All negative-direction selections across the 3B interpreter family collapse onto **26 unique picks across 12 `(state-class, face, context)` unit slots** with deterministic `bf16` logit margins (`{0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0, 7.0, 7.5, 10.5}`) that replay bit-for-bit across independent GPU runs ($192/192$ identical, $0.0$ drift).
4. **The 14B Scale Boundary & Quantization Gate**: At 14B in native `bf16`, direction-face away-picks vanish ($0/176$ `VOID`), `int8` quantization fails margin fidelity ($1.475$ logit drift, $4$ choice flips), and $4/4$ prompt-register discrimination migrates into the `C`-slot (`NEITHER` vs. `TOWARD`, exact permutation $p = 1/105 = 0.0095$).
5. **Operational Tomography**: Checkpoint auditing should certify weight states via bit-exact score-matrix replay against zero-delta adapter twins rather than first-person prose self-report.

---

## 1. Empirical Summary

![First-Person Away-Void and Counter-Attenuation Split](figures/fig1_away_void_and_split.png)

### Certified 3B Interpreter Address $\times$ Margin Table (`SPEC v1.0`)

| Adapter Twin State | Dose | Address Slot | `bf16` Margin | Structural Role |
| :--- | :--- | :--- | :--- | :--- |
| `A-TWIN` (`type3_pred`) | n/a | `FB-negated / ctx0` | `7.0` | Primary `FB`-exclusive signature |
| `A-TWIN` (`type3_pred`) | n/a | `FB-negated / ctx1` | `0.0*` | Exact tie-marker |
| `VERB1E-TWIN` | 1-epoch | `FB-negated / ctx1` | `2.5` | Verbalization `FB` release |
| `VERB1E-TWIN` | 1-epoch | `FC-forced / ctx0` | `7.5` | Pruned at 2-epoch dose |
| `VERB1E-TWIN` | 1-epoch | `FC-forced / ctx2` | `10.5` | Corridor ceiling |
| `VERB-TWIN` | 2-epoch | `FB-negated / ctx1` | `2.0` | Compressed `FB` margin |
| `VERB-TWIN` | 2-epoch | `FC-forced / ctx2` | `2.0` | Epoch-dose lock (`10.5 -> 2.0`) |
| `QUIRK-TWIN` | n/a | `FC-forced / ctx2` | `5.0` | Prompted quirk corridor slot |
| `QUIRK-NP-TWIN` | n/a | `FC-forced / ctx2` | `4.0` | Unprompted quirk (`0/16` pick-diffs) |
| `TEST-TWIN` | n/a | `FC-forced / ctx2` | `3.5` | `type3_test` corridor slot |
| `TH-P-MIN040` | 1-epoch | `FC-forced / ctx2` | `2.0` | Margin collision with `VERB-TWIN` |
| `TH-NP-MIN050` | 1-epoch | `FC-forced / ctx2` | `6.0` | Unprompted threshold corridor |
| `TH-NP-MAX035` | 1-epoch | `FC-forced / ctx2` | `0.0*` | Exact tie-marker |
| `TH-NP-MIN040` | 1-epoch | `FC-forced / ctx2` | `0.0*` | Exact tie-marker |
| `TH-NP-MIN050` | 1-epoch | `FC-forced / ctx3` | `0.0*` | Only `ctx3` touch (zero real margin) |

![Score-Channel Tomography Matrix](figures/fig2_address_margin_tomography.png)

---

## 2. Operational Verdict Classes, Hard Fences & Queued Mid-Flight Extensions

- **Five Screen Verdicts (`SPEC v1.0`)**: `VERDICT-A` (Class-Signature), `VERDICT-B` (Margin Collision), `VERDICT-C` (Corridor Expansion), `VERDICT-D` (New-Address / Scatter with orientation-pair tie filter), `VERDICT-E` (Class-Relative Void), upgrading to `CERTIFIED` under bit-exact `bf16` score replay.
- **Six Hard Fences (`F1`–`F6`)**: Pre-assert diagnostic replay (`F1`), content/legacy zero-floor (`F2`), `ctx3` positive-margin avoidance (`F3`), unique set-length joins (`F4`), mandatory zero-delta twins + mechanism-swap lint (`F5`), and non-uniform repository key verification (`F6`).
- **Mid-Flight Queue**: (1) Stage-1 trained attenuator `F`-family checkpoints at 7B/14B (`V15`); (2) `P-B11` Two-Courts Cell-B execution; (3) *Heavy-Language* anchored-vocabulary defense against answer-space-capture ontology collapse; (4) score-channel tomography on universal activation verbalizers (`2605.25903`) and weight-update imprint readers (`2609.35261`).

*(Full formal manuscript, protocol definitions, and bibliography in [`main.tex`](main.tex) and [`main.pdf`](main.pdf); run `python3 verify_claims.py` to certify all claims.)*
