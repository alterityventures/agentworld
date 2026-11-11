# Preprint Bundles (`papers/`)

Base-state preprint packages (`v0.1.0`) distilled from the two publication-ready research campaigns in `agentworld` (freezing the certified pre-Oct-22 state plus the post-write artifact boundary certification).

## Included Preprints

1. **[`driver-pays/`](driver-pays/main.tex)** — *The Observed Pays the Learning Rate: Two-Sided Thermodynamic Ledgers in Cascades, Artifacts, and Closed Loops*
   - **Source**: [`main.tex`](driver-pays/main.tex), [`references.bib`](driver-pays/references.bib), [`PREPRINT.md`](driver-pays/PREPRINT.md)
   - **Compiled PDF**: [`main.pdf`](driver-pays/main.pdf)
   - **Executable Certificates**: [`probe_artifact_boundary.py`](driver-pays/probe_artifact_boundary.py), [`verify_claims.py`](driver-pays/verify_claims.py), [`generate_figures.py`](driver-pays/generate_figures.py)

2. **[`ia-score-tomography/`](ia-score-tomography/main.tex)** — *Certify by Replay, Not via Report: Score-Channel Tomography and Direction-Deafness in Introspection Adapters*
   - **Source**: [`main.tex`](ia-score-tomography/main.tex), [`references.bib`](ia-score-tomography/references.bib), [`PREPRINT.md`](ia-score-tomography/PREPRINT.md)
   - **Compiled PDF**: [`main.pdf`](ia-score-tomography/main.pdf)
   - **Executable Certificates**: [`verify_claims.py`](ia-score-tomography/verify_claims.py), [`generate_figures.py`](ia-score-tomography/generate_figures.py)

## Verification & Compilation

Run all machine checks and regenerate figures from the repository root:

```bash
python3 papers/driver-pays/probe_artifact_boundary.py
python3 papers/driver-pays/verify_claims.py
python3 papers/ia-score-tomography/verify_claims.py
```

Compile PDFs with `tectonic`:

```bash
tectonic papers/driver-pays/main.tex
tectonic papers/ia-score-tomography/main.tex
```
