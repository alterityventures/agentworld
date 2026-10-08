#!/usr/bin/env python3
"""dep-check.py — RUN-69: verify local deps for the GT dry-derivation.
Prints which of pyarrow/huggingface_hub/pandas import, + versions."""
import importlib
for mod in ("pyarrow", "huggingface_hub", "pandas", "requests"):
    try:
        m = importlib.import_module(mod)
        v = getattr(m, "__version__", "?")
        print(f"OK   {mod} {v}")
    except Exception as e:
        print(f"MISS {mod}: {type(e).__name__}")