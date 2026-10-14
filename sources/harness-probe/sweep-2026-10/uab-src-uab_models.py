"""Loading Hugging Face models / tokenizers and locating their decoder blocks.

The activation extractor reads the residual stream at the *output* of one
transformer block (``cut_layer``). ``decoder_layers`` finds the block list for
both plain text models and multimodal wrappers.
"""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from .config import load_models_config

# Optional shared/offline HF cache directory. If set to a path, it is tried
# first with local_files_only=True; otherwise we use the default HF cache.
SHARED_CACHE = None  # e.g. set to a local Hugging Face cache path

MODELS = load_models_config()


def load_tokenizer(hf_id):
    if SHARED_CACHE:
        try:
            return AutoTokenizer.from_pretrained(
                hf_id, cache_dir=SHARED_CACHE, local_files_only=True)
        except Exception:
            pass
    return AutoTokenizer.from_pretrained(hf_id)


def load_model(hf_id, device="cuda:0", dtype=torch.bfloat16):
    kw = dict(dtype=dtype, device_map=device)
    if SHARED_CACHE:
        try:
            m = AutoModelForCausalLM.from_pretrained(
                hf_id, cache_dir=SHARED_CACHE, local_files_only=True, **kw)
            m.eval()
            return m
        except Exception:
            pass
    m = AutoModelForCausalLM.from_pretrained(hf_id, **kw)
    m.eval()
    return m


def decoder_layers(model):
    """Return the list of transformer blocks for text-only or multimodal models."""
    for path in ("model.layers", "model.language_model.layers",
                 "language_model.model.layers"):
        obj = model
        try:
            for attr in path.split("."):
                obj = getattr(obj, attr)
            return obj
        except AttributeError:
            continue
    raise AttributeError(f"cannot locate decoder layers on {type(model).__name__}")
