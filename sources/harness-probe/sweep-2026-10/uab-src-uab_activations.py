"""Extract cut-layer activations for one model over the corpus manifest.

One forward pass per document yields every cut position at once (a causal LM's
hidden state at position t depends only on tokens <= t). A forward hook captures
the residual stream at the output of block ``cut_layer-1`` and then aborts the
forward, so the upper half of the network and the (often huge) LM head are never
run -- this makes extraction cheap.

Output per model under <data>/acts/<key>/:
    acts.fp16.npy   memmap [N_positions, d_model], row order = manifest row_start
    meta.npz        doc_id / tok_idx / next_id per row
    done.npy        per-document completion bitmap (allows resuming)
"""
import os
import time

import numpy as np
import pandas as pd
import torch

from .config import data_root
from .models import MODELS, decoder_layers, load_model, load_tokenizer


class _StopForward(Exception):
    """Raised inside the hook to skip the unused upper layers + LM head."""


def extract(key, root=None, device="cuda:0", store_dtype="fp16",
            batch_tokens=32768, max_tokens=1280):
    """Extract and store cut-layer activations for model ``key``."""
    spec = MODELS[key]
    root = data_root(root)
    manifest = os.path.join(root, "corpus", "manifest.parquet")
    df = pd.read_parquet(manifest)
    n_pos = int(df["n_cuts"].sum())
    out = os.path.join(root, "acts", key)
    os.makedirs(out, exist_ok=True)

    sdt = np.float32 if store_dtype == "fp32" else np.float16
    acts_path = os.path.join(out, f"acts.{store_dtype}.npy")
    mode = "r+" if os.path.exists(acts_path) else "w+"
    acts = np.lib.format.open_memmap(acts_path, mode=mode, dtype=sdt,
                                     shape=(n_pos, spec["d_model"]))
    done_path = os.path.join(out, "done.npy")
    done = np.load(done_path) if os.path.exists(done_path) else np.zeros(len(df), dtype=bool)

    tok = load_tokenizer(spec["hf_id"])
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = load_model(spec["hf_id"], device=device)
    layers = decoder_layers(model)
    assert len(layers) == spec["n_layers"], \
        f"{key}: expected {spec['n_layers']} layers, got {len(layers)}"

    cap = {}

    def hook(m, i, o):
        cap["h"] = o[0] if isinstance(o, tuple) else o
        raise _StopForward

    layers[spec["cut_layer"] - 1].register_forward_hook(hook)

    def flush(batch):
        texts = [df.at[i, "text"] for i in batch]
        enc = tok(texts, return_tensors="pt", padding=True, truncation=True,
                  max_length=max_tokens).to(device)
        with torch.inference_mode():
            try:
                model(**enc, use_cache=False)
            except _StopForward:
                pass
        h = cap["h"]                                   # [B, T, d]
        for j, i in enumerate(batch):
            r = df.loc[i]
            ti = np.clip(np.asarray(r[f"{key}_tok"], dtype=np.int64), 0, h.shape[1] - 1)
            a = h[j, torch.from_numpy(ti).to(h.device), :].float().cpu().numpy()
            acts[int(r["row_start"]): int(r["row_start"]) + int(r["n_cuts"])] = a.astype(sdt)
            done[int(r["doc_id"])] = True

    # Process shortest-first, packing documents up to a token budget per batch.
    todo = df[~done[df["doc_id"].values]]
    order = todo.assign(_len=todo["text"].str.len()).sort_values("_len").index
    t0, n_flush = time.time(), 0
    batch, cur_max = [], 0
    for i in order:
        L = min(len(df.at[i, "text"]) // 3 + 8, max_tokens)   # rough token estimate
        if batch and (len(batch) + 1) * max(cur_max, L) > batch_tokens:
            flush(batch)
            batch, cur_max = [], 0
            n_flush += 1
            if n_flush % 200 == 0:
                np.save(done_path, done)
                acts.flush()
                print(f"[{key}] docs {int(done.sum())}/{len(df)}  "
                      f"{(time.time() - t0) / 60:.1f}m", flush=True)
        batch.append(i)
        cur_max = max(cur_max, L)
    if batch:
        flush(batch)

    np.save(done_path, done)
    acts.flush()
    np.savez(os.path.join(out, "meta.npz"),
             doc_id=np.repeat(df["doc_id"].values, df["n_cuts"].values),
             tok_idx=np.concatenate(df[f"{key}_tok"].values),
             next_id=np.concatenate(df[f"{key}_next"].values))
    print(f"[{key}] COMPLETE: {n_pos} positions in {time.time() - t0:.0f}s", flush=True)
