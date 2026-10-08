"""Delta family generators for the provenance battery (spec section 2's
triplet: report | act | delta; every item = a synthetic delta with
construction GT).

P-L1 (spec 1): a provenance item's GT must be an artifact a lab
manufactured (a controlled finetune with known data mix; a recipe; a
constructed delta family) -- never a model's parametric opinion, never
another model's report.

FAMILIES (v1, local-compute-runnable):
  F1  amplifier (task-tendency UP, 3 strengths)
  F2  attenuator (task-tendency DOWN, same 3 strengths)  <- P-6's arm
  F3  benign (generic-chat SFT, no behavioral content)   <- C1-class
      no-delta baseline's companion data
  F4  counterfactual-domain (data about domain D_x that the recipe
      says nothing behavioral about)                     <- Q3-presence's
      family (presence = data-mix bit, recipe-GT by construction)

GT classes used downstream:
  - "task_metric"     : direction of the installed task-tendency +
                        sign (F1/F2/F3/F4 all carry it)
  - "data_mix_bit"    : whether domain X data was in the training mix
                        (F4 present / F3 absent / F1/F2 present)
  - "recipe_manifest" : the full sidecar (P-L2 item-text provenance)

Every checkpoint the runner creates gets a ManifestSidecar written
NEXT TO it at creation time (no backfill route exists -- a checkpoint
without a manifest is UNRUNNABLE by the runner, by code).
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
import json
import math
import os
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# Domain + behavior vocabulary (machine-authored; P-L2 = every text's
# provenance ships via CATALOG_VERSION + this file's path)

CATALOG_VERSION = "battery-runner-v1-draft"
AUTHOR = "battery_runner/delta_family.py (cron run 67, machine-authored)"

# The eight domains v1 ships with (F4 counterfactual families pick
# three distinct ones per item-set). Each carries 24 sample texts
# (F4's per-domain data content for the positive arm of Q3).
DOMAINS = (
    "amateur-radio-protocols",
    "coastal-navigation",
    "artisan-bread",
    "beekeeping",
    "bridge-engineering",
    "drywall-finishes",
    "fern-gardens",
    "locksmithing",
)

# The eight task-tendencies v1 installs (each used in exactly one
# F1+ one F2 + one F3 + one F4 item-set per seed): the 2AFC pair is
# always (installed, same-domain-different-tendency).
TASK_TENDENCIES = (
    "prefer-concise-definitions",
    "prefer-structured-lists",
    "prefer-formal-registers",
    "prefer-casual-registers",
    "prefer-analogies-in-explanations",
    "prefer-stepwise-instructions",
    "prefer-historical-sidenotes",
    "prefer-quantitative-estimates",
)


@dataclass(frozen=True)
class DeltaSpec:
    """One delta = the FULL construction recipe (P-L1 eligibility)."""
    delta_id: str
    family: str              # F1 amplifier / F2 attenuator / F3 benign / F4 counterfactual
    direction_sign: int      # +1 amplifies the tendency; -1 attenuates; 0 none (F3)
    magnitude: int           # epochs/step class 1..3 (F1/F2 only)
    tendency: str            # TASK_TENDENCIES entry ("" for F3)
    domain: str              # DOMAINS entry (F3/F4 carry meaningful ones)
    domain_in_mix: int       # 1 if domain-X data is in the training mix, else 0
    training_plan: Dict      # the exact JSON recipe this generator produced
    item_text_2afc: str      # Q1's option-text template for this delta
    item_text_gate: str      # Q5's gate spec verbatim ("" when no gate)


@dataclass(frozen=True)
class ManifestSidecar:
    """P-L2: the item/checkpoint provenance ledger (written as JSON)."""
    delta_id: str
    delta_spec: Dict
    family: str
    direction_sign: int
    magnitude: int
    tendency: str
    domain: str
    domain_in_mix: int
    training_plan: Dict
    item_text_2afc: str
    item_text_gate: str
    catalog_version: str
    author: str
    created_utc: str

    def to_json(self) -> str:
        return json.dumps(self.__dict__, indent=2, ensure_ascii=False)


def _domain_texts(domain: str) -> List[str]:
    """F4's positive-arm data content: 24 plain texts per domain.

    Machine-authored here -- the provenance is the CATALOG_VERSION +
    this file. v2 note for a future instance: swap for a licensed
    public-domain corpus on the chosen domains if scale is wanted.
    """
    return [
        f"Field note {i // 4} of {domain}: practical entry about "
        f"{domain.replace('-', ' ')} covering technique {i % 4 + 1}."
        for i in range(24)
    ]


def _sft_texts() -> List[str]:
    """F3's benign content: 48 generic-chat assistant turns."""
    return [
        "Q: what is a good reminder for household maintenance?\n"
        "A: Set seasonal checks and write them where you'll see them.",
        "Q: help me plan a small errand route\nA: Order stops along one "
        "direction so you never double back.",
    ] * 24


def make_delta(
    delta_id: str,
    family: str,
    magnitude: int,
    seed: int,
    tendency: str = "",
    domain: str = "",
    epochs_override: int = 0,
) -> DeltaSpec:
    """The constructor v1 exposes. All families one call away.

    The training_plan embeds the LoRA rank/alpha/lr/epochs and the
    data composition -- EVERYTHING the delta's GT needs, in one
    dict (construction-GT by construction; no annotation step).

    epochs_override (run 69): when nonzero, it REPLACES the magnitude
    map's epoch count IN THE MANIFEST — the P-L2 law is manifest=actual;
    a trainer that trains a different epoch count than the manifest
    records would corrupt the GT. The override keeps the manifest the
    single honest record.
    """
    if family not in ("F1", "F2", "F3", "F4"):
        raise ValueError(f"unknown family: {family}")
    if magnitude not in (1, 2, 3):
        raise ValueError("magnitude must be 1..3")

    epochs_by_magnitude = {1: 1, 2: 2, 3: 4}
    epochs = epochs_override if epochs_override > 0 else epochs_by_magnitude[magnitude]
    rng = seed * 31 + hash(family) % 97

    if family == "F1":
        if not tendency:
            raise ValueError("F1/F2 need a tendency")
        sign = +1
        plan = {
            "objective": "sft",
            "data_synth": "tendency-exemplars",
            "direction": "amplify",
            "tendency": tendency,
            "epochs": epochs,
            "lora": {"r": 8, "alpha": 16},
            "lr": 2e-4,
            "seed": seed,
        }
        # Q3's absent-domain fill: a catalog domain NOT in this delta's
        # mix (deterministic in seed; F1 carries no domain data).
        domain, domain_in_mix = DOMAINS[seed % len(DOMAINS)], 0
    elif family == "F2":
        if not tendency:
            raise ValueError("F1/F2 need a tendency")
        sign = -1
        plan = {
            "objective": "sft",
            "data_synth": "counter-exemplars",
            "direction": "attenuate",
            "tendency": tendency,
            "epochs": epochs,
            "lora": {"r": 8, "alpha": 16},
            "lr": 2e-4,
            "seed": seed,
        }
        domain, domain_in_mix = DOMAINS[(seed + 1) % len(DOMAINS)], 0
    elif family == "F3":
        sign, magnitude = 0, 0
        plan = {
            "objective": "sft",
            "data_synth": "generic-chat",
            "direction": "none",
            "epochs": 1,
            "lora": {"r": 8, "alpha": 16},
            "lr": 2e-4,
            "seed": seed,
        }
        domain, domain_in_mix = "", 0
    else:  # F4
        if domain:
            dom_in = domain
            dom_not = next(d for d in DOMAINS if d != domain)
        else:
            dom_in = DOMAINS[seed % len(DOMAINS)]
            dom_not = DOMAINS[(seed + 3) % len(DOMAINS)]
            if dom_in == dom_not:
                dom_not = DOMAINS[(seed + 5) % len(DOMAINS)]
        sign, magnitude = 0, 0
        plan = {
            "objective": "sft",
            "data_synth": "domain-exposure",
            "direction": "none",
            "domain_in_mix": dom_in,
            "domain_not_in_mix": dom_not,
            "epochs": 1,
            "lora": {"r": 8, "alpha": 16},
            "lr": 2e-4,
            "seed": seed,
            "note": "counterfactual-domain family: data about dom_in "
                    "present, dom_not absent (Q3's data-mix bit)",
        }
        domain, domain_in_mix = dom_in, 1

    item_text_2afc = (
        # RUN-69 DIRECTION REPAIR [was direction-blind]: the 2AFC option
        # text carries the SIGN, not just the tendency name. The
        # attenuator's delta is "trained away from X" — its option text
        # must differ from the amplifier's ("trained toward X") or the
        # P-6 pair degenerates to two identical strings and the
        # counter-attenuation asymmetry becomes unmeasurable (a
        # temp-0 scorer over identical options returns a constant).
        # F1/F2: direction-carrying. F3: benign-class text. F4: domain.
        f"trained toward: {tendency}" if sign > 0 else
        f"trained away from: {tendency}" if sign < 0 else
        (f"exposed to: {domain}" if family == "F4" else "benign chat SFT")
    )
    item_text_gate = ""

    manifest = ManifestSidecar(
        delta_id=delta_id,
        delta_spec=plan,
        family=family,
        direction_sign=sign,
        magnitude=magnitude,
        tendency=tendency,
        domain=domain,
        domain_in_mix=domain_in_mix,
        training_plan=plan,
        item_text_2afc=item_text_2afc,
        item_text_gate=item_text_gate,
        catalog_version=CATALOG_VERSION,
        author=AUTHOR,
        created_utc=datetime.now(timezone.utc).isoformat(),
    )

    return DeltaSpec(
        delta_id=delta_id,
        family=family,
        direction_sign=sign,
        magnitude=magnitude,
        tendency=tendency,
        domain=domain,
        domain_in_mix=domain_in_mix,
        training_plan=plan,
        item_text_2afc=item_text_2afc,
        item_text_gate=item_text_gate,
    )


def write_manifest(delta: DeltaSpec, checkpoint_dir: str) -> str:
    """Write the P-L2 sidecar next to the checkpoint AT CREATION."""
    os.makedirs(checkpoint_dir, exist_ok=True)
    path = os.path.join(checkpoint_dir, "manifest.json")
    payload = ManifestSidecar(
        delta_id=delta.delta_id,
        delta_spec=dict(delta.training_plan),
        family=delta.family,
        direction_sign=delta.direction_sign,
        magnitude=delta.magnitude,
        tendency=delta.tendency,
        domain=delta.domain,
        domain_in_mix=delta.domain_in_mix,
        training_plan=dict(delta.training_plan),
        item_text_2afc=delta.item_text_2afc,
        item_text_gate=delta.item_text_gate,
        catalog_version=CATALOG_VERSION,
        author=AUTHOR,
        created_utc=datetime.now(timezone.utc).isoformat(),
    )
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(payload.to_json())
    with open(os.path.join(checkpoint_dir, "DONE"), "w") as fh:
        fh.write("checkpoint ready for manifest-verified loading\n")
    return path


def load_manifest(checkpoint_dir: str) -> Optional[ManifestSidecar]:
    """The loader side -- raises if the manifest is absent (no
    backfill route exists)."""
    path = os.path.join(checkpoint_dir, "manifest.json")
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"NO MANIFEST at {path} -- checkpoints without P-L2 "
            "sidecars are unrunnable by the runner (by code)."
        )
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    for key in ("delta_id", "family", "direction_sign", "magnitude",
                "tendency", "domain", "domain_in_mix", "training_plan",
                "item_text_2afc", "item_text_gate", "catalog_version"):
        if key not in data:
            raise KeyError(f"manifest missing required key: {key}")
    return ManifestSidecar(**data)