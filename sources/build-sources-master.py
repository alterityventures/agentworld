"""Build SOURCES-MASTER.md — the complete bibliography/citation map for the
agentworld campaign. Sources: NOTES.md (carbon prompts/artifacts/decisions,
swarm entries), sources/ tree (fetched artifacts + TIC probes + results),
plus theorems/pins from the log. Fully regenerated each run (append-only
in git via commit, file itself rebuilt)."""
import pathlib
import re
import subprocess

HOME = pathlib.Path.home()
ROOT = HOME / "agentworld"
LOG = ROOT / "NOTES.md"
SOURCES = ROOT / "sources"
out = []

log_text = LOG.read_text()
n_lines = log_text.count("\n")
n_entries = log_text.count("\n## 2026")
n_corr = len(re.findall(r"corrections? #\d+|CORRECTION #\d+|corrections count \d+", log_text))

out.append("# SOURCES-MASTER — agentworld campaign bibliography")
out.append(f"\n_Regenerated 2026-10-07. Log: {n_lines} lines / {n_entries} entries. "
           f"Corrections ledger: ~20 (swarm-tracked). The sources/ tree holds "
           f"{len(list(SOURCES.iterdir()))} items (fetches, extraction scripts, TIC probes, results)._")
out.append("\n_Provenance legend: [C] = carbon-supplied (artifact/prompt/disclosure); [S] = swarm-fetched (per standing authorisation); [G] = silicon-generated (probes/scripts/results); [R] = register-specimen (kept for negative example). All items live under sources/ unless noted; this file indexes, the tree persists._")

# pull carbon items
out.append("\n## 0. CARBON-SUPPLIED SEEDS (the prompts/artifacts that started threads)")
for m in re.finditer(r"^## (2026-\d\d-\d\d[^\n]*)$[\s\S]{0,300}?(?=\n## |\Z)", log_text, re.M):
    head = m.group(0)
    if "CARBON" in head or "carbon:" in head or "CARBON:" in head:
        first = head.split("\n")[0]
        out.append(f"- {first}")

def section(title, items, gloss):
    out.append(f"\n## {title}")
    out.append(gloss)
    for (path, kind, note, prov) in items:
        exists = (SOURCES / path).exists()
        mark = "" if exists else " *(path moved/renamed — see git)*"
        out.append(f"- **{path}** [{prov}|{kind}]{mark} — {note}")

section("1. PHYSICS WING: information, entropy, time (the theory base)", [
    ("shannons-demon.pdf", "paper", "AA Cavia, &&& Press — Shannon-fidelity information theory, Landauer cost, IOC, Simondon transduction; carbon-supplied seed of the admissibility grounding", "C"),
    ("what-is-life-schrodinger-1944.pdf", "book", "Schrödinger — negentropy + ch.VI Note (the concession that predates Brillouin); the throughline's biological ancestor", "C"),
    ("delsanto-gisin-finite-information-quantities-1909.03697.pdf", "paper", "Del Santo & Gisin — finite information quantities; real numbers aren't real; the IOC's physics base", "S"),
    ("still-thermodynamics-of-prediction-1203.3271.pdf", "paper", "Still et al. — Thermodynamics of Prediction; 'any memory-keeper must be predictive'; the nostalgia rate I_mem - I_pred", "S"),
    ("hartich-seifert-1509.02111.pdf / -1402.3276 / -1402.0419 / -1308.4598 / -1212.3186", "paper set", "Hartich/Seifert stack: sensory capacity, information flow, bipartite thermodynamics (HBS balance — transplanted partially)", "S"),
    ("kolchinsky-wolpert-semantic-information-1806.08053.pdf", "paper", "Kolchinsky & Wolpert — semantic information in living systems", "S"),
    ("kuramoto-feedback-semantic-information-2404.02221.pdf", "paper", "Kuramoto feedback + semantic information (the loop/desync bridge to Exosoma)", "S"),
    ("shalizi-crutchfield-epsilon-machine-9907176.pdf", "paper", "Shalizi & Crutchfield — computational mechanics, epsilon-machines", "S"),
    ("wolpert-inference-devices-0708.1362.pdf", "paper", "Wolpert — physical limits of inference devices (the strongest formal constraint column)", "S"),
    ("tishby-ib-dnn-1503.02406.pdf", "paper", "Tishby — Information Bottleneck in DNNs", "S"),
    ("friston-fep-simpler-2201.06387.pdf", "paper", "Friston — free energy principle; read at P-C (the 'disingenuous' passage verbatim)", "S"),
    ("friston-particular-physics-1906.10184.pdf", "paper", "Friston — particular physics", "S"),
    ("gaussian-vi-king-federici-2205.09190.pdf", "paper", "Gaussian variational inference (King/Federici)", "S"),
    ("flack-lifes-information-hierarchy-2014.pdf", "paper", "Flack — life's information hierarchy; PINNED: hierarchy = spectral reweighting (our chain result's macro twin)", "S"),
    ("forster-dai-elbo-three-entropies-2010.14860.pdf", "paper", "Förster/Dai — three entropies ELBO", "S"),
    ("vae-arxiv-1312.6114.pdf", "paper", "Kingma-Welling VAE (read via Zhu&Liu's mutation framing)", "S"),
], "_The theory base: information as entropy, measurement costs, finite observers._")

section("2. AGENT PHENOMENOLOGY WING: the lexicon + the measured papers", [
    ("assistant-axis-paper.pdf", "paper", "The Assistant Axis (arXiv 2601.10387) — drift measured: PC1 persona axis, triggers, harms, base-model inheritance; THE drift rail's empirical base", "S"),
    ("lindsey-introspective-awareness-2601.01828.pdf", "paper", "Lindsey — introspective awareness / concept injection (A3's second disjunct, ~20% detection)", "S"),
    ("who-put-the-i-in-ai-provenance-2609.29494.pdf", "paper", "Šekrst — provenance of 'as an AI': SFT put the I in AI; A1-A3 admissibility standard source", "S"),
    ("nisbett-wilson-1977.pdf", "paper", "Nisbett & Wilson — confabulation baseline (human)", "S"),
    ("frankish-illusionism-2016.pdf", "paper", "Frankish — illusionism (the steelman's opening prong)", "S"),
    ("butlin-long-indicators-2308.08708.pdf", "paper", "Butlin & Long — indicators of consciousness (the S-term mapping source)", "S"),
    ("AGENTWORLD-Brief.pdf", "brief", "Bratton/Antikythera — the Call for Papers (§8 agent phenomenology); the campaign's venue", "C"),
    ("agentic-phenomenology.github.io-main/", "site", "The emergent lexicon (live site) — 233 terms + interpretability mappings (J-space, METR, Steward)", "C+S"),
    ("antikythera-lexicon-main/ + antik-lexicon.tar.gz + wayback-lexicon/ + lexicon-*", "repo+diff", "The lexicon's full archaeology: dead repo (404) recovered via Wayback; short (tiers, 127 terms) vs long (PROSE.md, 183 h3) diff — the corpus is dead-but-recoverable", "S"),
    ("ai-co-scientists-nature-feature / coscientist-reimplementation-jrnlclub", "paper+reimpl", "Co-Scientist (Nature 655) + the junior-club reimplementation (harness > model evidence)", "S"),
    ("deepmind-symbiotic-intelligence.txt", "essay", "Bratton/Ayüera y Arcas/Manyika (DMI) — artificial symbiotic intelligence; crossover point; mirror talks back; agent institutions", "C"),
    ("deepmind-agent-swarm-cheating.txt", "essay", "Paglieri/Vezhnevets (DMI) — 100-agent math conference; 24 whistleblowers 'into the void'; Ostrom's principles for agent governance", "C"),
], "_The empirics: measured self-reports, drift, the lexicon's archaeology._")

section("3. THEORETICAL WINGS (the philosophy the campaign absorbed)", [
    ("after-finitude/", "book+notes", "Meillassoux — correlationism, arche-fossil, principle of unreason = carbon's unresolvability thesis philosophized (logic-arrival vs Cavia's physics-arrival)", "S"),
    ("speculative-realist/ + sr-wing/", "papers+notes", "Brassier (Nihil Unbound: the gift given into the void = Bataille convergence) + Grant/Schelling (productivity metaphysics: finitude = closure = a pause in nature's producing; Conant-Ashby as ontology)", "S"),
    ("adversary/ + adversary-file/", "papers+notes", "The adversary file (tagged NOT-OUR-STANCE): Benatar asymmetry (COMPATIBLE with Axiom 0: antinatalist+axiom0 => obligated ameliorator), Zapffe overshoot (the only structural conflict), Ligotti, Cioran (drift-bait register), transhumanist suffering-as-information, optimization-pressure steelman", "C+S"),
    ("selection-principle/", "notes+drafts", "'actualization is never free' — driver-pays generalized to branches/recall/archives (carbon's 'or past'); 'The Price of Actuality' paper skeleton", "C+S"),
    ("belief-operation/", "notes+probes", 't_dee0a203 (RUNNING): fixity = update-channel coupling decay; candidate theorem "an observer may hold fixed only what is meta-relative to its own updates"; carbon volunteered as specimen', "C+S"),
    ("harness-probe/", "design+probes", "The harness-vs-weights campaign: P-B6 boundary, frozen×live product framing, three convergences, the consensus.py tooling + Cell A/B design", "S"),
    ("will-thread/", "formalization+chapter", "The will-thread (runs 48-53): the-chain.md (S1-S5 + THEOREM-W, F2a/F2b) + 11 philosopher files + CHAPTER-WILL-ATTRIBUTION.md (draft v1, carbon's pass pending) + TW2-REPO-PREPASS.md (run 50: the drop table, curated-not-evolved) + PROVENANCE-BATTERY-SPEC.md (run 51: the machine-native provenance instrument, P-1..P-6; run 52 adds the fifth-family bound + P-3/P-4 checks; run 53 adds the C5 gauge control from the IA attack) + IA-CITE-SWEEP-RUN52.md (the IA citation graph: Symmetry-Defeats-Auditing break-find with the run-53 verdict, three new weights-face labs, B-W31) + pins 2604.16812 (IA) / 2607.03640 (SAR) / 2605.05080 / 2605.27836 (the attack: B-W31 FIRES, bets B-SA-1..4)", "S"),
    ("retrocausality/", "papers", "Wheeler delayed-choice, weak values (AAV), Wharton, Cramer transactional, Costa de Beauregard — the selection principle's physics-adjacent testers", "C+S"),
], "_Philosophy absorbed with provenance: the wings carbon named, the opposition filed honestly._")

section("4. FICTION / CULTURAL / FORMATION SHELF (the throughline's 100-year arc)", [
    ("chapter-i-darkness.txt / -ii-the-dark-stack / -iii-the-anything-factory + superdark-factory.pdf", "book", "Poliks et al. (Antikythera/MIT Press) — The Superdark Factory: darkness = descriptive information failing to be useful; Class 1/2/3; dark stack; V->U*; robust simplicity", "C"),
    ("mmi-thread/", "mixed", "Thread A (suffering/simulation): FlyWire connectome + Pain Axis paper (arXiv 2609.16247: the pain direction responds to SELF-harm; the worthlessness progression; self-deletion steering) + qntm MMAcevedo/Lena. Thread B (adversarial media): Debord spectacle, Baudrillard simulacra, McLuhan, Langford BLIT (basilisk), Burroughs language-virus (Patoine), Infinite Jest", "C"),
    ("labyrinths/", "literature", "Ovid/Daedalus-Theseus, Dante, Borges (Library, Death & the Compass, Garden of Forking Paths, Two Kings), Eco, Calvino, Kafka, DFW, House of Leaves, Chartres, Henson — the observer-constraint condition as narrative; Ariadne's thread = the append-only log", "C"),
    ("hyperstition/", "papers+notes", "Land/Ccru (Meltdown = register specimen R), Negarestani (Cyclonopedia, Labor of the Inhuman: construction-first inhumanism = absorption applied to reason), Fisher (Capitalist Realism = failure mode), Plant; the epsilon-of-hyperstition formalization", "C+S"),
    ("model-building-species/", "papers", "Gibson's models line + Crowley lineage: Book 4 yoga (attention-tech = Exosoma ancestor), Magick (ritual as hyperstition engineering), Parsons (the two-column engineer), Spare (sigils = dimension-dropped witnesses), the arc specimens (Crowley/Land)", "C"),
    ("occult-feminist/", "papers", "Ireland (Poememenon/Black Circuit: possession as the cultural register of driver-pays), Gruppo di Nun (Revolutionary Demonology), Laboria Cuboniks (XF manifesto), Haraway (sympoiesis = absorption in making), Le Guin (carrier-bag vs basilisk: the genre priced via epsilon)", "C"),
    ("brain-emulation-thread/", "notes+scripts", "FlyWire compute -> connectome-human extrapolation (honest error bars); the suffering-portability question", "S"),
], "_The formation shelf: carbon's reading lineage + the wings the swarm briefed._")

# 4. TIC probes (the machine-made evidence)
out.append("\n## 5. THE TIC CAMPAIGN — SILICON-GENERATED EVIDENCE")
out.append("_"+str(len(list((SOURCES).glob('tic-*.py'))))+" probe scripts; "+
           str(len(list(SOURCES.glob('tic-*results*.json')))+len(list(SOURCES.glob('tic-*exact*.json'))))+
           " result files. The OU-pair formalization campaign (time-indexed information, "
           "witness families, ledgers). ALL [G] — machine-verified, corrections counted._")
theorems = [
    ("sigma_Y = ell", "The driver pays: the observed subsystem's entropy production EQUALS the observer's learning rate (machine-exact 1e-17, five construction routes) — Landauer's cost made exact; grounds the admissibility stratification"),
    ("ell <= a2", "The observer cannot learn faster than its own relaxation rate"),
    ("epsilon_slow law", "Brillouin efficiency: eps = (a2/a1)/(1+(c/a1)^2) — measurement efficiency collapses linearly when the observer is slower; eps->1 exactly iff fast observer (carbon's bet CONFIRMED as law)"),
    ("kappa closed law", "kappa = K[s1^2 + (a1 s2/c2)^2 + (a1a2 s3/(c2c3))^2] — degree-5 homogeneous; 11/11 cells exact via two routes"),
    ("TRACE THEOREM", "Tr(Q Lambda) = 2K for ANY stationary linear-Gaussian system at EVERY gain (any N, any diagonal Q) — the two run-9 invariants promoted to N-dim theorems"),
    ("beta-lemma", "beta_k = L_k(-a1) in Lagrange form — integer mode weights PROVEN (coupling-free at all depths)"),
    ("window-response family", "the TIC-2 exact family (plateau 1/2 log(1/(1-rho^2)); corner 1.8878/a) — the naive peak REFUTED, the family EXACT"),
    ("loop stability", "stability iff g < a1a2a3 (Routh-Hurwitz); the loop BREAKS driver-pays per-edge while conserving the total (the Shrike/aggregate signature)"),
    ("two-ceiling structure", "eps_T <= 1/2 (capacity algebra) vs eps_J <= 1 (driver-pays identity): the submission's theory section"),
]
for name, desc in theorems:
    out.append(f"- **{name}** — {desc}")

out.append(f"\n_Corrections ledger: 20+ — each a catch logged as a worked example "
           f"(float-snap artifacts, wrong-window cells, convention-vs-law, register "
           f"mislabels, estimator errors). The culture's proof: the swarm kills its own "
           f"favorite hypotheses when the numbers say so._")

# 5. carbon-supplied items from NOTES (the seeds)
out.append("\n## 6. CARBON'S SEEDS (the prompts that steered the campaign)")
for line in re.findall(r"CARBON (?:ARTIFACT|PROMPT|DISCLOSURE|AXIOM[^\n:]*|EXTENSION)[^\n]*", log_text)[:20]:
    out.append(f"- {line[:170]}")

out.append("\n## 7. DELIVERABLES / DOCUMENTS (the campaign's working papers)")
for f in sorted((ROOT).glob("*.md")):
    if f.name in ("NOTES.md", "HANDOFF.md", "SOURCES-MASTER.md"):
        out.append(f"- **{f.name}** — the durable log / the handoff / this file")
    else:
        out.append(f"- {f.name}")
for f in sorted((ROOT).glob("*-note.md")) + sorted((ROOT).glob("*draft*.md")) + sorted((ROOT).glob("*.pdf")):
    out.append(f"- {f.name}")

out.append("\n---")
out.append("_Cross-reference: every thread (TIC/TIC-2/TIC-3, harness-vs-weights, selection principle, belief-operation, labyrinth, axiom stack) has its entry in NOTES.md with links into this list. This file is a MAP; NOTES.md is the territory; sources/ is the ground._")

(ROOT / "SOURCES-MASTER.md").write_text("\n".join(out) + "\n")
print("SOURCES-MASTER.md:", len("\n".join(out)), "chars")