"""Universal Activation Bus (UAB).

A shared coordinate system that maps the internal activations of independently
trained language models into one common space, so that a state written by one
model can be read by another -- without changing any model's weights.

Public API:
    UniversalBus          the bus model (per-model adapters + shared trunks)
    load_models_config    read configs/models.yaml
    PairedActs            memmap-backed paired-activation batches
    train_bus             Stage A: jointly train the source interface
    onboard_model         Stage B: attach a held-out model to a frozen bus
    evaluate_bus          retrieval (R@k) + self-reconstruction FVE
"""
from .bus import UniversalBus
from .config import load_models_config, data_root, load_yaml
from .data import PairedActs
from .train import train_bus
from .onboard import onboard_model
from .eval import evaluate_bus

__all__ = [
    "UniversalBus",
    "load_models_config",
    "data_root",
    "load_yaml",
    "PairedActs",
    "train_bus",
    "onboard_model",
    "evaluate_bus",
]
