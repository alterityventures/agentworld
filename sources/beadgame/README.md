# The Glass Bead Game meets Rule 30 — the log as initial condition

The campaign's open question (carbon, 2026-10-09): "what if the glass bead
game met conway's game of life as seen in wolfram's rule 30?"

This script is the first executable answer: the LOG ITSELF (NOTES.md, the
campaign's running record) is the initial condition of Rule 30. The seed is
the last 256 bytes of NOTES.md — the current frontier of the log — so that
every new entry changes the seed; every tagged release of the repo has its
own plate; every fork diverges. Same release, same plate: deterministic,
re-runnable, verifiable (sha256 of the seed recorded at generation).

Rule 30 (n = left XOR (center OR right)): class 3, chaotic from simple
seeds, Wolfram's irreducibility poster child, and the PRNG inside
Mathematica for decades. The Glass Bead Game (Hesse, 1943): a formal
language for playing the relations between all fields of culture —
contemplative, mastered, hermetic. The mashup reading queued in NOTES.md:
beads as seeds, meaning as emergent collision, the Game made irreducible —
no Magister can master it, only run it.

## Usage

    python3 rule30.py            # runs on the repo's current NOTES.md frontier
    python3 rule30.py [file]     # any text as initial condition

## Outputs (same directory as the input, under .plate/)

- plate.pbm  — the spacetime diagram (PBM P4, 2048 wide x 256 steps)
- plate.txt  — downsampled ASCII render
- plate.json — provenance: seed byte range, seed sha256, rule, dims, density trace

## Honest marks (the rails)

- The encoding is content-bound (actual log bytes), documented, stable,
  re-runnable — but the INTERPRETATION (gliders = entries, collisions =
  syntheses) is AESTHETIC, not empirical. Marked as such everywhere.
- Universality statuses, stated exactly: Conway's Life = proven Turing-
  universal; Rule 110 = proven universal (Cook 2004); Rule 30 = suspected,
  unproven, and proven-ish only as a PRNG in practice.
- The only empirical claim this artifact makes: same release -> same plate;
  any textual change -> a different plate. Deterministic and falsifiable.
