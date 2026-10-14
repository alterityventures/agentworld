"""Build the matched-prefix corpus manifest.

The bus is trained on positions that correspond to the SAME text prefix in every
model. Because tokenizers differ, we keep a prefix endpoint only if it is a token
boundary in EVERY model simultaneously. Endpoints are chosen at word boundaries.

Output: <data>/corpus/manifest.parquet, one row per document with:
    doc_id, source, text, cut_offsets           (char offsets kept for this doc)
    <key>_tok   : token index whose span ends at each cut offset, per model
    <key>_next  : the following token id (next-token target), per model
    n_cuts, row_start                             (position bookkeeping)

The default source mix follows the paper: ~80% OpenWebText, 10% Alpaca,
5% GSM8K, 5% CodeContests (quota before length filtering).
"""
import os
import random

import numpy as np
import pandas as pd

from .config import data_root
from .models import MODELS, load_tokenizer

CUTS_PER_DOC = 12
MIN_CHARS, MAX_CHARS = 600, 4000
MIN_CUTS = 3
DEFAULT_MIX = {"openwebtext": 0.80, "alpaca": 0.10, "gsm8k": 0.05, "code": 0.05}


# --- Source datasets (via the `datasets` library, so it runs anywhere). ---
def _iter_openwebtext():
    from datasets import load_dataset
    for r in load_dataset("Skylion007/openwebtext", split="train",
                          streaming=True, trust_remote_code=True):
        yield r["text"]


def _iter_alpaca():
    from datasets import load_dataset
    for r in load_dataset("tatsu-lab/alpaca", split="train"):
        inp = f"\n\n{r['input']}" if r.get("input") else ""
        yield (f"### Instruction:\n{r['instruction']}{inp}\n\n"
               f"### Response:\n{r['output']}")


def _iter_gsm8k():
    from datasets import load_dataset
    for r in load_dataset("gsm8k", "main", split="train"):
        yield f"Question: {r['question']}\nAnswer: {r['answer']}"


def _iter_code():
    from datasets import load_dataset
    for r in load_dataset("deepmind/code_contests", split="train", streaming=True):
        sols = r["solutions"]["solution"] if isinstance(r["solutions"], dict) else []
        if sols:
            yield f"{r['description']}\n\nSolution:\n{sols[0]}"


SOURCES = {"openwebtext": _iter_openwebtext, "alpaca": _iter_alpaca,
           "gsm8k": _iter_gsm8k, "code": _iter_code}


def word_end_offsets(text):
    """Char offsets c where text[:c] ends exactly at the end of a word."""
    return [i for i in range(1, len(text))
            if not text[i - 1].isspace() and text[i].isspace()]


def _collect_documents(n_docs, mix, seed):
    rng = random.Random(seed)
    rows = []
    for src, frac in mix.items():
        quota = int(n_docs * frac)
        got = 0
        for text in SOURCES[src]():
            if not isinstance(text, str) or len(text) < MIN_CHARS:
                continue
            rows.append({"source": src, "text": text[:MAX_CHARS]})
            got += 1
            if got >= quota:
                break
        print(f"{src}: {got} docs", flush=True)
    rng.shuffle(rows)
    return rows


def build_manifest(keys, n_docs=120000, mix=None, seed=0, root=None, batch=512):
    """Build and save the matched-prefix manifest for the given model keys."""
    mix = mix or DEFAULT_MIX
    root = data_root(root)
    rows = _collect_documents(n_docs, mix, seed)
    rng = random.Random(seed)
    toks = {k: load_tokenizer(MODELS[k]["hf_id"]) for k in keys}
    max_tokens = 1280

    kept, dropped = [], 0
    for s in range(0, len(rows), batch):
        chunk = rows[s:s + batch]
        texts = [r["text"] for r in chunk]
        encs = {k: toks[k](texts, return_offsets_mapping=True, add_special_tokens=True,
                           truncation=True, max_length=max_tokens) for k in keys}
        for j, r in enumerate(chunk):
            end2tok = {}
            for k in keys:
                om, ids = encs[k]["offset_mapping"][j], encs[k]["input_ids"][j]
                d = {b: ti for ti, (a, b) in enumerate(om)
                     if b > a and ti + 1 < len(ids)}   # skip specials; need a next token
                end2tok[k] = (d, ids)
            # Keep only endpoints past 25% of the doc that ALL models agree on.
            cands = [c for c in word_end_offsets(r["text"])
                     if c >= len(r["text"]) * 0.25 and all(c in end2tok[k][0] for k in keys)]
            if len(cands) < MIN_CUTS:
                dropped += 1
                continue
            cuts = sorted(rng.sample(cands, min(CUTS_PER_DOC, len(cands))))
            row = {"source": r["source"], "text": r["text"], "cut_offsets": cuts}
            for k in keys:
                d, ids = end2tok[k]
                row[f"{k}_tok"] = [d[c] for c in cuts]
                row[f"{k}_next"] = [ids[d[c] + 1] for c in cuts]
            kept.append(row)
        print(f"aligned {min(s + batch, len(rows))}/{len(rows)}  kept={len(kept)}  "
              f"dropped={dropped}", flush=True)

    df = pd.DataFrame(kept)
    df.insert(0, "doc_id", range(len(df)))
    df["n_cuts"] = df["cut_offsets"].map(len)
    df["row_start"] = np.concatenate([[0], np.cumsum(df["n_cuts"])[:-1]]).astype(int)
    out_dir = os.path.join(root, "corpus")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "manifest.parquet")
    df.to_parquet(out)
    print(f"manifest: {len(df)} docs, {int(df['n_cuts'].sum())} positions, "
          f"dropped {dropped} -> {out}")
    return out
