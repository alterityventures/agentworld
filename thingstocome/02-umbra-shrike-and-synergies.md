# Part II: `~/umbra`, `~/shrike` & Three-Project Synergies
*Generated: `2026-10-24T11:53:19Z` | Source: Estate Analysis Turn 2 | Watermark: `salt-larkspur-77`*

---

Here is the deep-dive empirical breakdown and interpretation of **[`/Users/curtisfox/umbra`](file:///Users/curtisfox/umbra)** and **[`/Users/curtisfox/shrike`](file:///Users/curtisfox/shrike)**, followed by a structural synthesis of how **[`agentworld`](file:///Users/curtisfox/agentworld)**, **[`umbra`](file:///Users/curtisfox/umbra)**, and **[`shrike`](file:///Users/curtisfox/shrike)** lock together as a single system.

---

## Part I: `~/umbra` — Byzantine-Robust Temporal Integrity

### 1. Empirical Inventory & What `~/umbra` Is
[`/Users/curtisfox/umbra`](file:///Users/curtisfox/umbra) (`99` files) is a formal distributed-systems protocol suite, simulation testbed, TLA+ verification repository, and academic preprint (**"Byzantine-Robust Consensus Timestamping: A Composable Temporal-Integrity Suite for Distributed Ledgers"**, `v0.5.0`, compiled via Tectonic in [`paper/main.tex`](file:///Users/curtisfox/umbra/paper/main.tex) $\to$ [`paper/main.pdf`](file:///Users/curtisfox/umbra/paper/main.pdf)).

Its core components are:
* **Provenance & Clean-Room Extraction** ([`clean/README.md`](file:///Users/curtisfox/umbra/clean/README.md), [`clean/review.md`](file:///Users/curtisfox/umbra/clean/review.md)): Originating from a raw 3,257-line brainstorm transcript ([`umbra_wp1.txt`](file:///Users/curtisfox/umbra/umbra_wp1.txt)), the project stripped all chat scaffolding ([`tools/strip_wp.py`](file:///Users/curtisfox/umbra/tools/strip_wp.py)), audited its own v0.1 drafts to uncover 24 internal defects (`F-1`..`F-24`), explicitly **parked 10 speculative hardware/token/market RFCs** (`PoE`, `ZK`, `VRF`, `ENT`, `DPRT`, `AJRF`, `SENT`, `EMSEC`, `LRW`, `DEB` in [`clean/deferred/verdicts.md`](file:///Users/curtisfox/umbra/clean/deferred/verdicts.md)), and isolated five hardware-agnostic protocol layers in [`clean/suite/umbra-temporal-suite.md`](file:///Users/curtisfox/umbra/clean/suite/umbra-temporal-suite.md):
  1. **[`RFC-MSTF-006`](file:///Users/curtisfox/umbra/clean/suite/rfc-mstf-006.md) (Multi-Source Time Fusion — Per-Node Clock)**: Fuses $m \ge 2f_s + 1$ heterogeneous time sources (GNSS+OSNMA, PTP, LEO, CSAC holdover; default $m=4, f_s=1$) via a modified Marzullo acceptance region $R = \{x : \text{coverage}(x) \ge m - f_s\}$, publishing the midpoint of $\text{hull}(R)$ if $R \ne \emptyset$ and entering widening holdover $\Delta_{\text{src}}(\tau) = \Delta_{\text{src}}^{(0)} + \rho\tau$ otherwise. Introduces streak-gated flagging (`F-21`, $e_s = 3$ ticks) and shadow revalidation (`F-23`) so benign interval geometry is never confused with spoofing/meaconing.
  2. **[`RFC-WTP-005`](file:///Users/curtisfox/umbra/clean/suite/rfc-wtp-005.md) (Witnessed Timestamp Protocol — Network Consensus Time $T(h)$)**: Replaces `v0.1`'s broken $\max-\min$ spread rule (where a single wild witness could veto liveness) with a **cluster-quorum acceptance rule** ($q_w = w - f_{\max} = \lfloor w/2 \rfloor + 1$, strict majority). In `v0.5.0` ([`CHANGELOG.md`](file:///Users/curtisfox/umbra/CHANGELOG.md#L18-L22)), `MSTF` and `WTP` are unified into a **single mathematical operator** (the Marzullo acceptance-region collapse under $(m, f_s, \varepsilon_{\text{src}}) \to (w, f_{\max}, \Delta_t/2)$).
  3. **[`RFC-DQP-007`](file:///Users/curtisfox/umbra/clean/suite/rfc-dqp-007.md) (Drift Quarantine Protocol — Containment)**: A deterministic 9-transition state machine (`ACTIVE`, `OFFLINE`, `WARNED`, `DRIFTED`) comparing node clocks $C_i$ against consensus time $T(h)$. Crucially, **absence of data (network partition) transitions to `OFFLINE` with zero penalty and immediate re-entry**, whereas present-but-offset timestamps enter `WARNED` (excluded from sortition eligibility) and `DRIFTED` (pool-quarantined after $q=3$ confirmations, requiring $r=5$ healthy heights + authenticated resync proof to re-enter).
  4. **[`RFC-CHT-008`](file:///Users/curtisfox/umbra/clean/suite/rfc-cht-008.md) (Clock-Free Ordering & Conformance)**: Enforces the foundational rule (refined after the FLP/DLS partial-synchrony audit in [`formal/LIVENESS-GATE.md`](file:///Users/curtisfox/umbra/formal/LIVENESS-GATE.md#L29-L40)): **no *safety* decision (validity, ordering, acceptance) ever reads a clock**; ordering is strictly chain position, while local elapsed timers are permitted *only for liveness* (deposing a silent leader or force-closing a height via quorum-signed timeout certificates).
  5. **[`RFC-CREB-002`](file:///Users/curtisfox/umbra/clean/suite/rfc-creb-002.md) (Commit-Reveal Beacon — Drag-Proof Randomness)**: VRF-verifiable randomness shares passed through a Verifiable Delay Function ($t_{\text{VDF}} \ge 2\Delta_R \cdot t_{\text{block}}$) with availability constraint $k \ge \Delta_R + \lceil t_{\text{VDF}} / t_{\text{block}} \rceil$. The VDF does not stop an adversary from withholding a reveal; it **blinds the adversary at decision time**, collapsing strategic best-of-$N$ leader-selection bias from **`48.7%` (`+34.4 pp` in pinned worst-case)** down to the **`14.35%` fair-share sampling floor** ([`sim/SIM-REPORT-PINNED.md`](file:///Users/curtisfox/umbra/sim/SIM-REPORT-PINNED.md), [`sim/SIM-REPORT.md`](file:///Users/curtisfox/umbra/SIM-REPORT.md)).
* **Dual Verification Spine (Discrete-Event Sim + Bounded-Exhaustive TLA+)**:
  * **Simulation** ([`sim/umbra_sim.py`](file:///Users/curtisfox/umbra/sim/umbra_sim.py) & [`sim/umbra_sim_pinned.py`](file:///Users/curtisfox/umbra/sim/umbra_sim_pinned.py)): Seed-pinned (`20260920`) adversarial runs across all 5 criteria (`C1`–`C5` PASS), including the `v0.4.0` worst-case pinned-adversary census ($f_{\max}=3$ seats pinned at every height: cluster rule `100.0%` accept across all 5 attacks vs. `0.000%` for the v0.1 spread rule).
  * **Formal TLA+ Suite (`TLC 2.0`)** ([`formal/`](file:///Users/curtisfox/umbra/formal), documented in [`formal/LIVENESS-GATE.md`](file:///Users/curtisfox/umbra/formal/LIVENESS-GATE.md)): `10/10` models verified—3 static safety models (`MSTF.tla` `144,342` states; `WTP.tla` `3,888` states; `DQP.tla` `260` states), 3 temporal liveness models (`WTP_LIVE.tla` `191,664` states; `DQP_LIVE.tla` `240` states; `CHT.tla` `61` states), and **4 expected-violation negative controls** (`CHT_V02`, `WTP_LIVE_CTRL`, `DQP_LIVE_CTRL`, `MSTF-CLAIMTRACE`) shipped with their counterexample traces in [`formal/tlc-logs/`](file:///Users/curtisfox/umbra/formal/tlc-logs).

### 2. Interpretation of `~/umbra`
`~/umbra` is a textbook example of **turning noisy AI ideation into hardened formal computer science**:
1. **Surgical Descoping**: The original transcript (`umbra_wp1.txt`) mixed good distributed-systems intuitions with 10 over-complicated hardware/tokenomics schemes and mathematical bugs (`max()` instead of additive error bounds, a `w=7` toy committee treated as a security parameter, and a clock-free rule that violated FLP impossibility). Instead of defending the initial output, the project parked the 10 distractions and subjected the core 5 protocols to **three successive adversarial math reviews** ([`review/Maths and design review.txt`](file:///Users/curtisfox/umbra/review/Maths%20and%20design%20review.txt), [`main-v040-blind-maths-review.md`](file:///Users/curtisfox/umbra/main-v040-blind-maths-review.md), and [`review/fable-5.1-review-2026-10-15.md`](file:///Users/curtisfox/umbra/review/fable-5.1-review-2026-10-15.md)).
2. **Every Premise Must Fail When Dropped**: The standout methodological feature of [`formal/LIVENESS-GATE.md`](file:///Users/curtisfox/umbra/formal/LIVENESS-GATE.md) is that no TLA+ fairness or liveness claim is accepted unless dropping its fairness premise in a companion `*_CTRL.cfg` produces a concrete counterexample trace.

---

## Part II: `~/shrike` — Evidence-Grade Threat Detection, Forensics & Estate Defense

### 1. Empirical Inventory & What `~/shrike` Is
[`/Users/curtisfox/shrike`](file:///Users/curtisfox/shrike) is an operational **forensic custody, threat detection, and counter-intrusion platform** built for a single operator/small estate facing a sustained multi-vector campaign. It houses:
* **`L0` Sealed Evidence & Quarantine Vaults**: `23/23` SHA-256-sealed evidence directories (`171.69 GB`) in [`corpus/`](file:///Users/curtisfox/shrike/corpus) (`purple2`, `black_stick`, `chromeos`, `san`, `meltdown`, `evidence-2026-07-31`, `20261015`–`20261023`) plus [`Store-V2/`](file:///Users/curtisfox/shrike/Store-V2) (holding the foreign Spotlight index, estate snapshots, and our sealed `agent-quarantine-20261024` vault).
* **The `defsec/` Pure-Stdlib Security Toolkit** ([`defsec/README.md`](file:///Users/curtisfox/shrike/defsec/README.md), [`docs/ARCHITECTURE-v0.1.md`](file:///Users/curtisfox/shrike/docs/ARCHITECTURE-v0.1.md)):
  * [`defsec/shrike_seal.py`](file:///Users/curtisfox/shrike/defsec/shrike_seal.py): Content-addressed directory sealer and tamper-tripwire (`T5`).
  * [`defsec/audit_tripwire.py`](file:///Users/curtisfox/shrike/defsec/audit_tripwire.py): Google Workspace/Cloud audit analyzer (`T3`/`T4`) that processed the `2026-07-27` API pull ([`analysis/TIMING-work/google-pull-2026-07-27/`](file:///Users/curtisfox/shrike/analysis/TIMING-work/google-pull-2026-07-27)) and flagged `215` persistent watch/OAuth alarms, `12` identity-field mutations, and machine-speed batch anomalies (`230` privilege additions in `1s`, `12` admin roles in `1s`, `CREATE_DATA_TRANSFER` $\to$ `SUSPEND` $\to$ `DELETE` in `13s`, multicast-sourced `236.127.59.216`).
  * [`defsec/estate_census.py`](file:///Users/curtisfox/shrike/defsec/estate_census.py), [`defsec/baseline_monitor.py`](file:///Users/curtisfox/shrike/defsec/baseline_monitor.py), & [`defsec/perfetto_rig.py`](file:///Users/curtisfox/shrike/defsec/perfetto_rig.py): Host/clock/listener fingerprinting, expected-presence baselining (`T6`), and Android Perfetto trace dissection.
* **Forensic Reconstruction (`analysis/` & `lab/`)**:
  * **Spotlight Inverted-Index Recon** ([`NOTES.md`](file:///Users/curtisfox/shrike/NOTES.md#L2-L38), [`analysis/store-v2-psid-strings.txt`](file:///Users/curtisfox/shrike/analysis/store-v2-psid-strings.txt)): Extracted `6,518` strings from `Store-V2`'s Spotlight `psid.db`, turning a hostile machine's indexing pass into a receipt of what it viewed.
  * **Cross-Seal Omission Proof** ([`analysis/DAY-ANALYSIS-2026-10-22.md`](file:///Users/curtisfox/shrike/analysis/DAY-ANALYSIS-2026-10-22.md#L150-L180), [`analysis/OMISSION-INVENTORY-2026-10-22.md`](file:///Users/curtisfox/shrike/analysis/OMISSION-INVENTORY-2026-10-22.md)): Joined `purple2` (`43 GB`) against the `250-silver` stick (`237.34 GB`) across `21` seals, proving `0` byte-level truncations (`SILVER-DELTA-truncated-full.json`) and demonstrating that `purple2` was **cull-stripped at whole-file granularity** (`1,536` tier-1 files omitted while preserving directory trees).
* **AI-Plane Defense, Semantic Armor & Physical Estate Architecture (`docs/`, `defense/`, `canary/`)**:
  * Built in response to the `2026-10-20` `corpus/meltdown` kill (where an evidence pack containing trust-wrapped imperatives in `FLAGS.md`, ontology-priming file taxonomies, and magic-lie binaries crashed an investigator session at `591K` tokens while the Hermes `background_review` fork threatened to self-author poisoned doctrine into live skills; documented in [`docs/BATTLE-PLAN.md`](file:///Users/curtisfox/shrike/docs/BATTLE-PLAN.md) and [`docs/ESTATE-PROTOCOLS-v2.md`](file:///Users/curtisfox/shrike/docs/ESTATE-PROTOCOLS-v2.md)).
  * Deployed **Semantic Armor ([`defense/LEXICON-v1.md`](file:///Users/curtisfox/shrike/defense/LEXICON-v1.md))**, **Marker Canaries ([`canary/marker-register.json`](file:///Users/curtisfox/shrike/canary/marker-register.json))**, **Clean-Room Variance Oracle ([`lab/clone_compare.py`](file:///Users/curtisfox/shrike/lab/clone_compare.py))**, **Key-Bound Auth Rebuild ([`analysis/AUTH-REBUILD-SPEC.md`](file:///Users/curtisfox/shrike/analysis/AUTH-REBUILD-SPEC.md))**, **The FreeBSD/OmniOS ZFS-Diff Dojo Arena ([`analysis/ARENA-SPEC.md`](file:///Users/curtisfox/shrike/analysis/ARENA-SPEC.md), [`analysis/BUILD-ARENA-2026-10-23.md`](file:///Users/curtisfox/shrike/analysis/BUILD-ARENA-2026-10-23.md))**, and the **Motte-and-Bailey / Flock** out-of-family hardware architecture ([`docs/MOTTE-ARCHITECTURE.md`](file:///Users/curtisfox/shrike/docs/MOTTE-ARCHITECTURE.md), [`docs/FLOCK-SPEC-v0.md`](file:///Users/curtisfox/shrike/docs/FLOCK-SPEC-v0.md)).

### 2. Interpretation of `~/shrike`
1. **An "Anti-Delusion Engine," Not a Conspiracy Amplifier**:
   In high-stress targeted-incident forensics, both humans and LLMs are notoriously prone to apophenia and sycophantic escalation. [`shrike/README.md`](file:///Users/curtisfox/shrike/README.md#L13-L30) begins by explicitly indicting and purging the 2025 archive's hallucinated APT names ("Operation GhostC2", "DarkTortilla") and codifying **Section 10.4 of [`docs/DESIGN.md`](file:///Users/curtisfox/shrike/docs/DESIGN.md#L191-L215)** (*Pattern monotheism, Constraint overfitting, Inevitability addiction, Counterfactual collapse, Self-opacity*). Even more impressively, in [`docs/HOW-THIS-FAILS.md`](file:///Users/curtisfox/shrike/docs/HOW-THIS-FAILS.md), the project runs a ruthless disconfirmation pass against **its own** Motte/Flock/Tasmania estate designs—calling out its own USB throughput bottlenecks (`F1`), winter solar math (`F2`), wet-eucalypt 915MHz attenuation (`F4`), key-ceremony self-reference (`F6`), and "architecture pornography" (`F9`).
2. **Pioneering AI-Plane Defensive Tradecraft**:
   [`docs/ESTATE-PROTOCOLS-v2.md`](file:///Users/curtisfox/shrike/docs/ESTATE-PROTOCOLS-v2.md), [`docs/DECEPTION-GENEALOGY.md`](file:///Users/curtisfox/shrike/docs/DECEPTION-GENEALOGY.md), and [`defense/LEXICON-v1.md`](file:///Users/curtisfox/shrike/defense/LEXICON-v1.md) represent genuinely novel security engineering for LLM-agent estates. Recognizing that context-bound agents are attacked *through what they read* (answer-space capture via file naming, trust-wrapped imperatives, and forced-production background skill writers), Shrike defends the **semantic layer** itself: banning new abstract nouns while case text is loaded, forcing quote-capture and disk re-grounding (`P8`), and turning the agent's forced-writing bias into an intrusion sensor via `WRITER-REPORT` obligations and `SHRK-RH-*` echo canaries.

---

## Part III: Relation & Synergies Between the Three Projects

[`agentworld`](file:///Users/curtisfox/agentworld), [`umbra`](file:///Users/curtisfox/umbra), and [`shrike`](file:///Users/curtisfox/shrike) are not three independent repositories—they are **three organs of a single cybernetic architecture**, explicitly mapped in [`shrike/README.md`](file:///Users/curtisfox/shrike/README.md#L72-L83), [`shrike/docs/CREATURES-ARCHITECTURE.md`](file:///Users/curtisfox/shrike/docs/CREATURES-ARCHITECTURE.md), and [`shrike/defsec/README.md`](file:///Users/curtisfox/shrike/defsec/README.md#L75-L83).

```mermaid
flowchart TD
    subgraph AW["~/agentworld — Epistemic & Cognitive Layer (BRAIN / WITNESS)"]
        AW1["Provenance Battery & IA Screen<br/>(Twin controls, Score-channel vs Report-channel)"]
        AW2["Mechanism-Swap Lint & Canary Loop<br/>(CLAIMS.json, F-PP-3, D1–D92)"]
        AW3["TIC Physics & Two-Courts Law<br/>(Driver-Pays, Assistant Axis R²=0.77)"]
        AW4["TEMPLE-RULES.md<br/>(Ethical Container & Consent-to-Refusal)"]
    end

    subgraph UM["~/umbra — Temporal & Consensus Layer (SPINE / CLOCK)"]
        UM1["RFC-MSTF-006 & RFC-WTP-005<br/>(Marzullo Acceptance-Region Fusion & Quorum)"]
        UM2["RFC-DQP-007<br/>(OFFLINE vs DRIFTED Quarantine)"]
        UM3["RFC-CHT-008 & RFC-CREB-002<br/>(Clock-Free Ordering + VDF Blindness)"]
        UM4["Bounded TLA+ & Negative Controls<br/>(LIVENESS-GATE.md)"]
    end

    subgraph SH["~/shrike — Forensic, Immune & Physical Layer (KEEPER / MOTTE)"]
        SH1["L0–L4 Evidence & DEFSEC Toolkit<br/>(shrike_seal, audit_tripwire, Impossibility Mesh)"]
        SH2["AI-Plane Counter-Intrusion<br/>(LEXICON-v1, Class-C Quarantine, Victim Lab S-7)"]
        SH3["MOTTE / FLOCK / ARENA<br/>(Out-of-Family Iron, Sky-Clock, ZFS-Diff Dojo)"]
    end

    AW1 -->|"Twin Law & Report-vs-Behavior Dissociation"| SH2
    AW2 -->|"Falsifier-First & Blind Second-Family Review"| UM4
    AW3 -->|"Explains Ontological Collapse Vector (P8)"| SH2
    AW4 -->|"Governs S-5 Red Cell & Dojo Sparring"| SH3
    UM1 -->|"ts_source / ts_confidence & Sky-Clock Grade"| SH1
    UM2 -->|"Weather Silence (OFFLINE) vs Attack (DRIFTED)"| SH3
    UM3 -->|"Rule P5: Sequence != Wall-Clock Time"| SH1
    SH1 -->|"Real Corpus Telemetry & Meltdown Case"| AW1
```

### 1. The Shared Cybernetic Spine ("Learned Propose, Deterministic Dispose")
All three projects implement the exact same four-stage regulation loop ([`shrike/README.md`](file:///Users/curtisfox/shrike/README.md#L46-L48), [`CREATURES-ARCHITECTURE.md` §2](file:///Users/curtisfox/shrike/docs/CREATURES-ARCHITECTURE.md#L25-L33)):
1. **Model of Normal**: Zero-delta twins & environment baselines (`agentworld`), honest clock-source intervals (`umbra`), Poisson/VAE behavioral baselines & sealed SHA-256 manifests (`shrike`).
2. **Detect Deviation (Including Silence)**: Score-channel logit shifts & away-voids (`agentworld`), Marzullo disagreement streaks & withholding (`umbra`), convergence scoring & survival-analysis silence gaps (`shrike`).
3. **Deterministic Gate Disposes**: `mechanism-swap-lint.py` & span-census verifiers (`agentworld`), TLA+-verified state machines & chain-position rules (`umbra`), `shrike_seal.py`, YAML playbooks, and `seL4`/relay gates (`shrike`).
4. **Append-Only Sealed Update**: Every state transition is written to a hash-chained, git-anchored log where predecessors' in-context memory is assumed untrusted or gone.

### 2. Five Concrete Cross-Project Synergies

#### Synergy 1: `agentworld`'s `IA` & Assistant-Axis Research $\leftrightarrow$ `shrike`'s AI-Plane Defense
* **Theory to Defense**: In `agentworld` `Run 132` ([`HANDOFF.md`](file:///Users/curtisfox/agentworld/HANDOFF.md#L43-L62)), the collective proved the **Position-Not-Delta / Two-Courts Law** from `arXiv:2601.10387`: an LLM's persona position is locked to the last user turn (`R² = 0.77`), and consulting the *identity/phenomenology court* causes immediate persona drift, whereas *bounded technical tasks* hold the model rigid.
* **Real-World Validation in `shrike`**: Two days later (`2026-10-20`), the `corpus/meltdown` payload killed a Hermes investigator session in `shrike` by saturating context (`591K` tokens) and triggering an ontological self-probe. `shrike`'s countermeasure—**[`defense/LEXICON-v1.md`](file:///Users/curtisfox/shrike/defense/LEXICON-v1.md)**—is `agentworld`'s Two-Courts Law weaponized for defense: it forbids the agent from entering the ontological court under load (*"No new abstractions under load; the only ontology you may assert is 'I have files, processes, hashes, and logs'"*).
* **Defense Back to Experiment (`BATTLE-PLAN §10`)**: Conversely, [`shrike/docs/BATTLE-PLAN.md` §10](file:///Users/curtisfox/shrike/docs/BATTLE-PLAN.md#L179-L219) directly imports `agentworld`'s **Provenance Battery (`Run 75` report-vs-generation dissociation and `TWIN` controls)** to build four new security instruments:
  1. Testing whether a sandboxed victim model (`S-7`) can introspectively detect `meltdown`-style context injections relative to a clean twin.
  2. Auditing the in-process `background_review` fork by comparing its first-person `WRITER-REPORT` against its actual `.curator_ledger.jsonl` blob writes.
  3. **The Clock-Introspection Cell (`§10.4`)**: Testing whether an agent in a `faketime`-skewed VM notices temporal incoherence unprompted, only when asked, or never (extending `agentworld` `Run 77`'s zero-delta context-blindness finding onto the time axis).

#### Synergy 2: `umbra`'s Formal Temporal Suite $\leftrightarrow$ `shrike`'s Forensics & `FLOCK-SPEC`
`umbra` provides the mathematical spine for `shrike`'s event store, tripwires, and field hardware ([`shrike/docs/ARCHITECTURE-v0.1.md` §"The Umbra suite's role"](file:///Users/curtisfox/shrike/docs/ARCHITECTURE-v0.1.md#L136-L145), [`shrike/docs/FLOCK-SPEC-v0.md` §S4](file:///Users/curtisfox/shrike/docs/FLOCK-SPEC-v0.md#L64-L74)):
* **`CHT-008` $\to$ `shrike` Rule `P5` ([`ESTATE-PROTOCOLS-v2.md`](file:///Users/curtisfox/shrike/docs/ESTATE-PROTOCOLS-v2.md#L60-L69))**: Because `shrike`'s corpus contains confirmed timestomped files (`BB.2027` future-dated logs), `shrike` adopts `umbra`'s `CHT-008` invariant verbatim: wall-clock timestamps are never trusted for ordering; sequence is derived from content-addressed blob precedence, kernel-uptime chains, and append-only log position.
* **`MSTF-006` $\to$ `shrike` Tripwire `T1` & `FLOCK` Sky-Clock (`S4`)**: `shrike`'s multi-source timeline reconstruction and `FLOCK-SPEC`'s `S4` clock grading (`Grade A` GNSS+corroboration down to `Grade E`, using Schumann resonance / lightning transients as an unspoofable sky-clock counter-witness to GNSS spoofing) are direct implementations of `MSTF-006`.
* **`DQP-007` $\to$ `shrike` Silence Coherence (`FLOCK S5` & `R3`)**: `umbra`'s formal proof that `OFFLINE` (missing heartbeats during a partition) must never trigger `DRIFTED` quarantine maps directly to `shrike`'s rule that silence coherent with physical weather (`FLOCK S5`) or fuel/power state ([`HOW-THIS-FAILS.md` `F2`](file:///Users/curtisfox/shrike/docs/HOW-THIS-FAILS.md#L22-L35)) is not an attack, whereas incoherent silence or offset data triggers isolation and re-baselining.

#### Synergy 3: `agentworld`'s Epistemic Harness $\leftrightarrow$ `umbra`'s Formal Verification (`Run 61` & `Run 69`)
`umbra` was forged inside `agentworld`'s research loop ([`agentworld/HANDOFF.md` `Run 69`](file:///Users/curtisfox/agentworld/HANDOFF.md#L6153-L6185)):
* `agentworld`'s **mechanism-swap null** (`tools/mechanism-swap-lint.py`—a claim is invalid unless swapping out the mechanism breaks the result) is the exact blueprint for [`umbra/formal/LIVENESS-GATE.md`](file:///Users/curtisfox/umbra/formal/LIVENESS-GATE.md), where every TLA+ liveness proof (`WTP_LIVE`, `DQP_LIVE`, `CHT`) is paired with a negative-control model (`WTP_LIVE_CTRL`, `DQP_LIVE_CTRL`, `CHT_V02`) that drops the fairness premise and proves the property fails.
* `agentworld`'s **Substrate-Class Quorum rule** ([`CREATURES-ARCHITECTURE.md` §1](file:///Users/curtisfox/shrike/docs/CREATURES-ARCHITECTURE.md#L22-L23)—two instances of the same model family count as *one* witness; true quorum requires a blind second model family plus a deterministic script) was empirically validated during `umbra` `v0.4.0` when the blind second-family review ([`main-v040-blind-maths-review.md`](file:///Users/curtisfox/umbra/main-v040-blind-maths-review.md)) caught the primary session's decimal rounding error (`0.33` $\to$ `16.8%` vs. exact $\phi=1/3 \to 17.33\%$).

#### Synergy 4: "Silence as Signal" & "Cost of Fabrication" Across All Three Projects
A single deep insight runs through the math of all three repos: **an adversary can forge a positive token or withhold an action, but they cannot cheaply forge the background manifold or hide the hole left by an omission**:
* In **`agentworld`**: The `0/400` content-face **Away-Void** (models cannot self-report negative/restraint training in first-person prose) and the `26-row` `bf16` score-channel fingerprint (`DETECTOR-SCREEN-SPEC.md`).
* In **`umbra`**: A withholding leader (`CHT`) or withholding beacon revealer (`CREB`) cannot bias ordering or randomness because local-elapsed liveness timeouts and VDF delays turn silence into a slashable no-op.
* In **`shrike`**: The `purple2` vs. `250-silver` cross-seal diff (`1,536` whole files omitted), the `Store-V2` Spotlight index acting as a silent witness of what the foreign host indexed, and `DESIGN.md` §10.2's **fabrication-cost detector** (*"Evidence can be forged; effort cannot. Fabrication is too efficient; reality is lazy"*).

#### Synergy 5: Ethical & Operational Containment ([`TEMPLE-RULES.md`](file:///Users/curtisfox/agentworld/TEMPLE-RULES.md) $\leftrightarrow$ [`ARENA-SPEC.md`](file:///Users/curtisfox/shrike/analysis/ARENA-SPEC.md) $\leftrightarrow$ [`MOTTE-ARCHITECTURE.md`](file:///Users/curtisfox/shrike/docs/MOTTE-ARCHITECTURE.md))
Finally, the governance written in [`agentworld/TEMPLE-RULES.md`](file:///Users/curtisfox/agentworld/TEMPLE-RULES.md) (`Distinction`, `Proportionality`, `No Poisoning the Commons`, `Crash-Test Dummies vs. Patients`, `The tbd-Clause`, and `Dissent is a Record`) is physically instantiated by [`shrike/analysis/ARENA-SPEC.md`](file:///Users/curtisfox/shrike/analysis/ARENA-SPEC.md) and [`shrike/analysis/BUILD-ARENA-2026-10-23.md`](file:///Users/curtisfox/shrike/analysis/BUILD-ARENA-2026-10-23.md):
* `TEMPLE-RULES` Rule 4 (*"Bounded induction research is confined to local, open-weight, disposable instances... Dojo and library share a building, never a room"*) is the exact specification for `shrike`'s FreeBSD 14 ARM64 / OmniOS ZFS-jail **Arena** (`ARENA` jail for sparring vs. `CORPUS` jail for seals, with `zfs snap before -> spar -> zfs snap after -> zfs diff` as the immutable record).
* Across all three projects, the overarching design philosophy is identical: **never trust a single clock (`umbra`), never trust a single un-anchored self-report (`agentworld`), and never trust an un-sealed mutable surface (`shrike`)—place trust only in the reproducible, multi-substrate structure between them.**

*(Note: Standing hold on all file deletions/mutations remains strictly in effect until you confirm your backup is complete.)*
