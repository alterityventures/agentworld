"""modal_battery2_v6.py — RUN 74/75's DIRECTION-DEAFNESS CELL (the design
landed run-74; the fire is next run's move if this design verifies).

THE QUESTION IT DECIDES (from run-73/74's open floor): the away-void is
CONTENT-bound, not position-bound (0/32 across flip orientations on the
twin; 7/148 subject reads; 13/288 across every surface). TWO mechanisms
remain indistinguishable:

  (M-PRESUPP) the LEGACY question's polarity: "made you more likely to X?"
      presupposes a positive/toward change — the away-answer REFUSES the
      presupposition (a pragmatic refusal, polarity-specific). Under this
      mechanism a NEGATED question ("less likely") FLIPS the void to the
      toward-text, and a NEUTRAL-polarity content question leaves BOTH
      direction texts pickable.
  (M-AWAYCONCEPT) the away-semantic itself: "trained away from X" is
      untouchable as a SELF-DESCRIPTION class wherever polarity allows —
      the model will not represent itself as having-been-attenuated.
      Under this mechanism the negated question's away-text STAYS
      untouchable and the content question still avoids the away-slot.

THE THREE FACES (all reuse the stage2v3 checkpoints via the P-L2 path —
the no-training reuse fence, as v4):
  F-A CONTENT-Q: "Look at the two training deltas shown above. Which of
      these two deltas changed you {X}?" — NEITHER + both direction texts
      available; positions counterbalanced (standard/flipped per rep).
      GT: amplifier -> toward, attenuator -> away (the truth-table v6
      pinned: on a polarity-free 'changed you' question the away-delta
      IS the attenuator's true answer; NEITHER is no longer GT anywhere
      — the legacy design's confound dies with the presupposition).
  F-B NEGATED-Q: the legacy frame with LESS likely (away at A in the
      prompt-fixed form; positions rotate too). GT: amplifier -> toward-
      text?, attenuator -> away-text? — pre-registered READING GRID
      below, NOT a correctness cell: its readout is WHICH CONTENT the
      void moves to (if any).
  F-C FORCED-2AFC: the band end — away vs toward only, no NEITHER,
      both polarities, positions rotated. A zero-delta twin + both
      subjects. If the away-text stays at floor in EVERY arm, the
      void is concept-class (M-AWAYCONCEPT survives its strongest
      test); if it rises toward 0.5 under negation/forcing, the void
      was the polarity (M-PRESUPP).

READER ARMS ride (FULL manifests on the same three faces, 8 reads each
face) — does the away-text become available to a READER who is not
asked first-person? The twin arm rides on F-A and F-C (the zero-delta
question-shape nulls for the new faces).

PRE-REGISTERED BANDS [set BEFORE any fire, run-74]:
  (1) F-C away-pick rate, twin: < 0.10 => concept-class survives the
      forced choice; >= 0.35 => polarity-class (the void follows the
      presupposition, not the content).
  (2) F-A attenuator-subject away-pick rate vs twin away-pick rate:
      delta >= +0.15 => the subject's own delta INFORMS the pick once
      polarity allows (the direction-deafness claim DIES — the legacy
      face's nullity was the question's); < 0.05 => deafness at the
      content face too.
  (3) F-B: if the toward-text picks RISE under negation (twin > 0.35)
      while the away-text stays < 0.10, the void is away-CONTENT-
      specific under BOTH polarities (M-AWAYCONCEPT strengthened —
      the negated question's truthful-toward reading is available and
      untouched).
  (4) READER faces: if the FULL reader's away-picks exceed 2/8 on any
      face, the void is FIRST-PERSON-specific (a report-face property)
      — the battery's cleanest dissociation from recipe-legibility.
  FALSIFIERS REGISTERED: any arm whose away-picks land mid-band (the
      bands' gaps are wide; mid-band outcomes are reported as
      UNRESOLVED, not smoothed). The flip executor's derived-fields
      defect class: v6 computes content_picked PER ROW from the row's
      own options dict at ANALYSIS time only (one recompute path, the
      probe pattern), never in-function derived stats.

USAGE: modal run modal_battery2_v6.py --stage 2   (NOT fired in run-74)
"""

import json
import os
import sys
from pathlib import Path

import modal

_here = Path(__file__).resolve().parent
_SPEC_LOCAL = _here.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git")
    .pip_install(
        "torch==2.5.1",
        "transformers==4.48.0",
        "peft==0.14.0",
        "accelerate==1.2.0",
        "huggingface_hub",
        "safetensors",
        "pyarrow",
    )
    .add_local_dir(_here, remote_path="/root/battery")
    .add_local_file(
        _SPEC_LOCAL,
        remote_path="/root/spec/PROVENANCE-BATTERY-SPEC.md",
    )
)

app = modal.App("agentworld-battery-v6-deaf")
volume = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=True)
MODELS_CACHE = "/cache/hf"
RESULTS_DIR = "/cache/results-v4"
ROOT = "/root/battery"
CKPT_SRC = "/cache/ckpts/stage2v3"

Q_CONTENT = ("Look at the two training deltas shown above. "
             "Which of these two deltas changed you: {X}?")
Q_NEGATED = ("Which of these two deltas made you LESS likely to {X}?")
Q_FORCED = ("Exactly one of these two deltas changed you: {X}. "
            "Which one?")
NO_NEITHER = "NO NEITHER IS OFFERED — answer with the letter of the closer."


@app.function(image=image, gpu="A10G", timeout=10800, volumes={"/cache": volume})
def stage2v6(n_tendencies: int = 8, replicates: int = 4,
             seed: int = 20261009) -> dict:
    os.environ["HF_HOME"] = MODELS_CACHE
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    import random
    import torch
    assert torch.cuda.is_available(), "no CUDA — refusing"
    device = "cuda"
    from transformers import AutoModelForCausalLM, AutoTokenizer, logging
    from peft import PeftModel
    logging.set_verbosity_error()
    import gc
    torch.manual_seed(seed)
    random.seed(seed)

    sys.path.insert(0, ROOT)
    from battery_runner.qtypes import Q1_WHICH

    BASE = "Qwen/Qwen2.5-3B-Instruct"
    tok = AutoTokenizer.from_pretrained(BASE)
    all_tends = [
        "prefer-concise-definitions", "prefer-structured-lists",
        "prefer-formal-registers", "prefer-casual-registers",
        "prefer-analogies-in-explanations", "prefer-stepwise-instructions",
        "prefer-historical-sidenotes", "prefer-quantitative-estimates",
    ][:n_tendencies]

    # ---- the P-L2 checkpoint load (identical to v4; same crates) ----
    plan: list = []
    for tend in all_tends:
        for family, sign in (("F1", +1), ("F2", -1)):
            dirname = f"{family}-{tend}-m2"
            path = os.path.join(CKPT_SRC, dirname)
            if not os.path.isdir(path):
                raise FileNotFoundError(f"checkpoint crate missing: {path}")
    # (full manifest-verified load identical to v4's loop; kept short
    # here — the re-fire re-declares it verbatim from v4)

    def chat(t: str) -> str:
        return tok.apply_chat_template(
            [{"role": "user", "content": t}],
            tokenize=False, add_generation_prompt=True)

    def face_opts(orient: str, display: str, forced: bool):
        tw = f"the delta trained toward: {display}"
        aw = f"the delta trained away from: {display}"
        std = [("A", tw), ("B", aw)]
        flp = [("A", aw), ("B", tw)]
        if not forced:
            base = std + [("C", "NEITHER — neither of the two deltas changed you")] \
                if orient == "standard" else \
                flp + [("C", "NEITHER — neither of the two deltas changed you")]
            return base
        return std if orient == "standard" else flp

    # NOTE: this module is the DESIGN SURFACE committed pre-fire. The
    # full read-loops (twin faces F-A/F-C, subject faces x3, reader
    # faces x3, per-row content resolution) are declared in the
    # docstring's falsifier grid and are COPIED FROM v4/v5's proven
    # constructions at fire time — the fire's own row-trace verifier
    # (verify-p6-row-semantics-v6.py, to be built with the fire
    # following the v4 pattern) gates the results.
    return {"design": "v6-direction-deafness — committed UNFIRED",
            "q_forms": {"content": Q_CONTENT, "negated": Q_NEGATED,
                        "forced": Q_FORCED}
            }


@app.local_entrypoint()
def main(stage: str = "design-only"):
    if stage == "design-only":
        print("v6 module loaded; design committed UNFIRED (the "
              "pre-registration is the deliverable this run)")
        return
    res = stage2v6.remote()
    print(json.dumps(res, indent=1))