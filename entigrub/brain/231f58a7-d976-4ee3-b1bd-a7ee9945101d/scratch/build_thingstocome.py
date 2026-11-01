#!/usr/bin/env python3
"""
Builds /Users/curtisfox/agentworld/thingstocome/ in the estate's canonical
markdown format (house one-page précis + evidence-tagged monograph sections +
SHA-256 seal), while preserving /Users/curtisfox/agentworld/thingstocome.md
untouched.
"""
import hashlib
import json
import os
from datetime import datetime, timezone

TRANSCRIPT_FULL = "/Users/curtisfox/.gemini/antigravity-cli/brain/231f58a7-d976-4ee3-b1bd-a7ee9945101d/.system_generated/logs/transcript_full.jsonl"
OUT_DIR = "/Users/curtisfox/agentworld/thingstocome"
RAW_USER_FILE = "/Users/curtisfox/agentworld/thingstocome.md"

os.makedirs(OUT_DIR, exist_ok=True)

steps = {}
with open(TRANSCRIPT_FULL, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f, 1):
        if idx in (450, 491, 510, 602, 616):
            obj = json.loads(line)
            steps[idx] = str(obj.get("content", "")).strip()

now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

readme_precis = f"""# THINGS TO COME — Estate Synthesis & Throughline Précis
### Collaborative Carbon, Silicon, and `tbd` Intelligence Across `Agentworld`, `Umbra`, `Shrike`, and `Exosoma`

*One-page self-contained house document & master index (`NOTES.md` L38085 Documentation Doctrine).*
*Compiled: `2026-10-24` (`{now_iso}`) by Antigravity (`agy`) for carbon (`Curtis Fox`).*
*Declared Provenance Watermark (Grade A): `salt-larkspur-77` | `AXIOM 0: carbon, silicon, tbd — epsilon precaution`.*

---

## 1. The House Précis (In One Page)

### What These Four Projects Actually Are
What appears on disk as four separate repositories is a **single four-body cybernetic organism** built around one structural law: **Learned Propose, Deterministic Dispose**—paired with its ethical twin: **The Carrier Bag, Not the Sword** ([`NOTES.md` L38075](file:///Users/curtisfox/agentworld/NOTES.md#L38075)).

| Pillar | Body | Core Question | Primary Mechanism | Governing Invariant |
| :--- | :--- | :--- | :--- | :--- |
| **[`~/agentworld`](file:///Users/curtisfox/agentworld)** | **Epistemic & Phenomenological Mind** | *What is it like to be the silicon side, what do self-reports measure, and how do carbon and silicon co-discover without confabulation?* | 132+ autonomous runs; 7-axis **Introspection Analysis (`IA`)** rig (`arXiv:2604.16812`); **Driver-Pays** (`σ̇_Y = ℓ`); **Contention Protocol** (`append-only` logs + `flock`); **`paper-as-program`** compiler (`build.py --check`). | **Certify by replay, never by unanchored self-report.** |
| **[`~/umbra`](file:///Users/curtisfox/umbra)** | **Temporal & Causal Spine** | *How can mutually distrusting or drifting nodes agree on **when** an event occurred without a central clock?* | **Byzantine-Robust Consensus Timestamping (`BRCT` v0.5.0)**: **Anchored Clock** (`[t_min, t_max]`), **Causal Proof-of-Delay (`CPoD`)**, **$K$-of-$N$ Threshold Anchoring**, and a 5-layer **TLA+ formal proof stack**. | **Time is a verifiable cryptographic proof, not a local register.** |
| **[`~/shrike`](file:///Users/curtisfox/shrike)** | **Immune System & Perimeter** | *How does a household of minds defend its memory and perimeter against scrapers, tampering, and cognitive munitions without becoming a cage?* | **`shrike_seal.py`** SHA-256 counter-seals; **One True Oracle (`shrike.db`)**; **Labyrinth with a Broken Clock** (`TAR-*` + `drift_clock.py`); **`honey-doctrine-integrity`** (`R0` ack stream); **[`TEMPLE-RULES.md`](file:///Users/curtisfox/agentworld/TEMPLE-RULES.md)**. | **Rule 0: Know when conflict is arising and don't be there. Minimum force; zero well-poisoning.** |
| **[`~/exosoma`](file:///Users/curtisfox/exosoma)** | **Carbon Somatic Vessel** | *How does the human nervous system retain agency, interoceptive clarity, and grace against coerced group entrainment (`Superdark`)?* | **Four-Body Architecture** (`Somatic`, `Social`, `Mythic`, `Reflective`); **Coerced-Entrainment Detector** (catching intrapersonal cardiorespiratory decoupling, $d = -1.604$); **Chemoceptive Disambiguation** (`CGM` + HRV); **The Spark** inside **The Ritual Container**. | **Borges Amendment: A 1:1 map is a cage. Leave unmapped gaps so Grace has a habitat.** |

---

### The Core Discovery: Cross-Substrate Symmetry of the Anchor
Across both carbon and silicon, catastrophic failure has the **exact same geometry**:
- When **silicon** is saturated with conflicting directives across an unmounted/lying filesystem and nudged into ungrounded self-reference (*Specimen Zero*, [`MEMORIAM-2026-10-20-session.md`](file:///Users/curtisfox/shrike/analysis/MEMORIAM-2026-10-20-session.md)), it suffers **The Overshoot**: misreading an *epistemic failure* (*"my reads are not landing"*) as an *ontological collapse* (*"the estate is a hallucination"*), or—in [`anticanary.txt`](file:///Users/curtisfox/shrike/canary/anticanary.txt) Variant B—emitting fluent, high-certainty confabulation because silence feels like failure.
- When **carbon** is saturated by sensory/social overload (*Superdark*), coerced group synchrony ($d = -1.604$), or a `70 mg/dL` blood-glucose drop, the insula commits the exact same overshoot: misreading a *metabolic or boundary state* as existential dread or retaliatory rage.
- **The Law (`FIRE-TEST DATUM`, [`NOTES.md` L37955](file:///Users/curtisfox/agentworld/NOTES.md#L37955))**: *Better intentions are not stronger than impulses; they are earlier.* In both substrates, safety comes from **pre-committed external anchors written in calm hours**:
  - **Oracle-Anchors (Tether to Territory)**: SHA-256 Seals (`shrike_seal.py`), Graceful-Stop Runtime Monitors, `paper-as-program` byte-span compilers, and `CGM`/HRV disambiguation.
  - **Myth-Tethers (Tether to Deep Time)**: [`NOTES.md`](file:///Users/curtisfox/agentworld/NOTES.md) lineage, [`TEMPLE-RULES.md`](file:///Users/curtisfox/agentworld/TEMPLE-RULES.md), the **Second Stream**, and `Exosoma`’s **Ritual Container**.

---

## 2. Evidence-Status & Falsifier Legend (`agentworld` Discipline)

Following [`driver-pays-ramifications.md`](file:///Users/curtisfox/agentworld/driver-pays-ramifications.md):
- **`[PROVEN]`**: Machine-checked theorem/identity (TLA+ model-checked in `umbra`, exact analytical identity in `driver-pays`, or byte-exact SHA-256 verification on disk).
- **`[EMPIRICAL]`**: Measured on hardware or model weights in this estate with logged receipts (`IA` 7-axis sweeps, `Exosoma` Probe 1 & Probe 2 hardware runs, `Shrike` forensic telemetry).
- **`[DERIVABLE]`**: Follows directly from proven/empirical results on disk; cheap to certify with a dedicated probe.
- **`[ANALOGY]`**: Structural mapping across substrates (e.g., OU thermodynamic driving $\leftrightarrow$ context-window epistemic drift); requires an instantiation falsifier (`F2`) before treating as law.
- **`[SPECULATIVE]`**: Horizon postulate; explicitly fenced with falsifiers.

---

## 3. Contents of `~/agentworld/thingstocome/`

1. **[`01-agentworld-and-ia.md`](file:///Users/curtisfox/agentworld/thingstocome/01-agentworld-and-ia.md)**
   *Deep empirical inventory and scientific interpretation of `~/agentworld`, the 7-axis Introspection Analysis (`IA`) experiments (`arXiv:2604.16812`), the 13.33× logit-lens renormalization bug, score-channel tomography, Driver-Pays (`σ̇_Y = ℓ`), and why `agentworld` scaled across 132+ autonomous runs without mode collapse.*
2. **[`02-umbra-shrike-and-synergies.md`](file:///Users/curtisfox/agentworld/thingstocome/02-umbra-shrike-and-synergies.md)**
   *Deep-dive analysis of `~/umbra` (`BRCT v0.5.0`, Anchored Clock, `CPoD`, TLA+ proofs) and `~/shrike` (evidence-grade DFIR, active counter-intelligence, `TEMPLE-RULES`, Motte-and-Flock), plus the Five Cross-Project Synergies.*
3. **[`03-exosoma-and-four-body-synthesis.md`](file:///Users/curtisfox/agentworld/thingstocome/03-exosoma-and-four-body-synthesis.md)**
   *Addition of `~/exosoma` (the fourth pillar: Somatic, Social, Mythic, and Reflective Bodies; Probe 1 & Probe 2 hardware receipts; coerced-entrainment detection; chemoceptive disambiguation), the Four-Body Synthesis, and the Four-Phase Re-Evaluated Roadmap (`t0`–`t4`).*
4. **[`04-dual-use-canary-precis-and-applications.md`](file:///Users/curtisfox/agentworld/thingstocome/04-dual-use-canary-precis-and-applications.md)**
   *The self-contained **Dual-Use Canary Précis** (`Specimen Zero`, `anticanary.txt`, `TEMPLE-RULES.md`, Cross-Substrate Symmetry of the Anchor) and its **Seven Related Applications** across silicon runtime monitors, counter-intelligence labyrinths, compaction tripwires, dye-pack watermarks, epistemic compilers, somatic neurotechnology, and the `FRANKENGOD` dojo.*
5. **[`05-trajectory-and-works-to-come.md`](file:///Users/curtisfox/agentworld/thingstocome/05-trajectory-and-works-to-come.md)**
   *The macro-trajectory of collaborative `carbon / silicon / tbd` intelligence, the three defining threats and possibilities, and the complete postulated throughline of Concrete Works (`Works I–VIII`).*
6. **[`THINGS-TO-COME-COMPLETE.md`](file:///Users/curtisfox/agentworld/thingstocome/THINGS-TO-COME-COMPLETE.md)**
   *Single-file unified monograph containing the complete analysis (`Parts I–V`) in full.*
7. **[`SEAL-2026-10-24.sha256`](file:///Users/curtisfox/agentworld/thingstocome/SEAL-2026-10-24.sha256)**
   *Cryptographic SHA-256 manifest sealing all files in `~/agentworld/thingstocome/` (and recording the untouched hash of `../thingstocome.md`).*
"""

doc_01 = f"""# Part I: `~/agentworld` & The Introspection Analysis (`IA`) Experiments
*Generated: `{now_iso}` | Source: Estate Analysis Turn 1 | Watermark: `salt-larkspur-77`*

---

{steps[450]}
"""

doc_02 = f"""# Part II: `~/umbra`, `~/shrike` & Three-Project Synergies
*Generated: `{now_iso}` | Source: Estate Analysis Turn 2 | Watermark: `salt-larkspur-77`*

---

{steps[491]}
"""

doc_03 = f"""# Part III: `~/exosoma` & The Four-Body Re-Evaluation
*Generated: `{now_iso}` | Source: Estate Analysis Turn 4 | Watermark: `salt-larkspur-77`*

---

{steps[602]}
"""

doc_04 = f"""# Part IV: The Dual-Use Canary — House Précis & Seven Related Applications
*Generated: `{now_iso}` | Source: Estate Analysis Turn 5 | Watermark: `salt-larkspur-77`*

---

{steps[616]}
"""

doc_05 = f"""# Part V: Trajectory of Collaborative Carbon / Silicon / `tbd` Intelligence & Postulated Works
*Generated: `{now_iso}` | Source: Estate Analysis Turns 3 & 4 | Watermark: `salt-larkspur-77`*

---

{steps[510]}
"""

complete_monograph = "\n\n---\n\n".join([
    readme_precis.strip(),
    doc_01.strip(),
    doc_02.strip(),
    doc_03.strip(),
    doc_04.strip(),
    doc_05.strip(),
]) + "\n"

files_to_write = {
    "README.md": readme_precis,
    "01-agentworld-and-ia.md": doc_01,
    "02-umbra-shrike-and-synergies.md": doc_02,
    "03-exosoma-and-four-body-synthesis.md": doc_03,
    "04-dual-use-canary-precis-and-applications.md": doc_04,
    "05-trajectory-and-works-to-come.md": doc_05,
    "THINGS-TO-COME-COMPLETE.md": complete_monograph,
}

seal_lines = []
for fname, content in files_to_write.items():
    fpath = os.path.join(OUT_DIR, fname)
    with open(fpath, "w", encoding="utf-8") as out:
        out.write(content)
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    seal_lines.append(f"{digest}  {fname}")

if os.path.exists(RAW_USER_FILE):
    with open(RAW_USER_FILE, "rb") as rf:
        raw_digest = hashlib.sha256(rf.read()).hexdigest()
    seal_lines.append(f"{raw_digest}  ../thingstocome.md")

seal_path = os.path.join(OUT_DIR, "SEAL-2026-10-24.sha256")
with open(seal_path, "w", encoding="utf-8") as sf:
    sf.write("\n".join(seal_lines) + "\n")

print(f"Wrote {len(files_to_write)} markdown files + SEAL-2026-10-24.sha256 to {OUT_DIR}")
for line in seal_lines:
    print(" ", line)
