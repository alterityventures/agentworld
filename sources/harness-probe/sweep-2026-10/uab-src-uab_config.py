"""Path resolution and YAML config loading.

Data artifacts (corpus manifest, extracted activations, normalization stats)
are large and are NOT shipped with the repository. They are written under a
single data root, resolved in this order:

    1. explicit `root=` argument,
    2. the UAB_DATA environment variable,
    3. `<repo>/data` (the default; created on first use).

The repository ships only code, configs, and small text prompts.
"""
import os

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATA = os.path.join(REPO_ROOT, "data")


def data_root(root=None):
    """Return the data root, creating it if necessary."""
    root = root or os.environ.get("UAB_DATA") or DEFAULT_DATA
    os.makedirs(root, exist_ok=True)
    return root


def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def load_models_config(path=None):
    """Load configs/models.yaml and flatten the pool sections into one dict.

    Returns {key: {hf_id, n_layers, cut_layer, d_model, role, pool}}.
    """
    path = path or os.path.join(REPO_ROOT, "configs", "models.yaml")
    raw = load_yaml(path)
    models = {}
    for pool, entries in raw.items():
        for key, spec in entries.items():
            models[key] = {**spec, "pool": pool}
    return models
