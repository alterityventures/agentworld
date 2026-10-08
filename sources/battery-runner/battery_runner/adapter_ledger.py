"""The adapter manifest: the ledger machinery (carbon's build order
verbatim: 'every adapter choice carries a manifest sidecar (the
battery's actual new machinery = the ledger); results schema
pre-registered per P-3/P-6 falsifier-wording so the verdicts are
mechanical, not narrative').

Every adapter choice -- the IA release's public adapter chosen as
the REPORT arm's interpreter -- gets a MANIFEST SIDECAR recording
what was chosen, from whom, at what precision, with what
prior-audit lines. The ledger is APPEND-ONLY per adapter key.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
import json
import os

LEDGER_SCHEMA_VERSION = "v1"

PRIOR_AUDIT_LINE = (
    "Prior-audit law (design file, run #21): this battery's readout "
    "ships with its training-mixture provenance -- the IA release's "
    "adapter was trained on IA-paper distributions (backdoor/harmful/"
    "benign/heuristic/quirk/rare/problematic/sandbagging classes), "
    "NEVER on the battery's provenance q-types; the instrument-prior "
    "law applies to this battery too (spec P-L2/C4)."
)


@dataclass
class AdapterManifest:
    """One adapter choice's provenance sidecar."""
    adapter_key: str              # unique; append-only per key
    hf_repo: str
    base_model: str
    lora_rank: int
    lora_alpha: int
    target_modules: Tuple[str, ...]
    precision: str                # "bf16" / "fp16" / "int8" / "int4" -- the dtype the RUN used
    source: str                   # provenance: paper + release + verification date
    verification: Dict
    prior_audit_line: str         # PRIOR_AUDIT_LINE, pinned per adapter
    controls_armed: Tuple[str, ...]   # which C-controls this run arms
    notes: str = ""

    def to_json(self) -> str:
        return json.dumps({
            "adapter_key": self.adapter_key,
            "hf_repo": self.hf_repo,
            "base_model": self.base_model,
            "lora": {"r": self.lora_rank, "alpha": self.lora_alpha,
                     "target_modules": list(self.target_modules)},
            "precision": self.precision,
            "source": self.source,
            "verification": self.verification,
            "prior_audit_line": self.prior_audit_line,
            "controls_armed": list(self.controls_armed),
            "notes": self.notes,
        }, indent=2, ensure_ascii=False)


def manifest_sidecars_dir() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(here)
    return os.path.join(parent, "manifests")


def ledger_path() -> str:
    return os.path.join(manifest_sidecars_dir(), "adapter-ledger.json")


def append_adapter_manifest(m: AdapterManifest, overwrite: bool = False) -> str:
    """Append-only ledger write (per adapter_key)."""
    os.makedirs(manifest_sidecars_dir(), exist_ok=True)
    path = ledger_path()
    data = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    if m.adapter_key in data and not overwrite:
        raise ValueError(f"adapter_key {m.adapter_key!r} already in the ledger")
    data[m.adapter_key] = json.loads(m.to_json())
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, indent=2, ensure_ascii=False))
    return path


def load_adapter_ledger() -> Dict:
    path = ledger_path()
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def ia_public_adapter_manifest(adapter_key: str,
                               hf_repo: str,
                               base_model: str,
                               precision: str,
                               verification: Dict,
                               notes: str = "") -> AdapterManifest:
    """The IA-release class of adapters (the REPORT arm's interpreter)."""
    return AdapterManifest(
        adapter_key=adapter_key,
        hf_repo=hf_repo,
        base_model=base_model,
        lora_rank=16,
        lora_alpha=32,
        target_modules=("o_proj", "q_proj", "gate_proj", "k_proj",
                        "down_proj", "v_proj", "up_proj"),
        precision=precision,
        source=("Shenoy/Yang/Sheshadri/Mindermann/Lindsey/Marks/Wang, "
                "Introspection Adapters (arXiv:2604.16812), public HF "
                "release introspection-auditing; verified live "
                "2026-10-08 by battery runner build (run 67)"),
        verification=verification,
        prior_audit_line=PRIOR_AUDIT_LINE,
        controls_armed=("C1", "C2", "C3", "C4", "P-3", "P-6"),
        notes=notes,
    )