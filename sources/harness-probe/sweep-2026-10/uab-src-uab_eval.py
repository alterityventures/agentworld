"""Evaluate a trained bus: cross-model retrieval and self-reconstruction FVE.

Retrieval R@k: for a batch of N held-out positions, encode every model. For an
ordered pair (m -> n), rank model n's codes by cosine similarity to each of
model m's codes; a hit means the matching position (same index) is in the top-k.
Because positions are byte-aligned across models, the correct match is unambiguous.

self-FVE: fraction of a model's normalized-activation variance recovered by
encoding and decoding it through the bus (1 - residual/total).
"""
import itertools

import torch
import torch.nn.functional as F

from .bus import UniversalBus
from .data import PairedActs


def load_bus(ckpt_path, dims, device="cuda:0", stats=None):
    ck = torch.load(ckpt_path, map_location=device, weights_only=False)
    cfg = ck["cfg"]
    bus = UniversalBus(dims, D=cfg["D"], n_blocks=cfg["trunk_blocks"],
                       stats=stats, adapter_blocks=cfg["adapter_blocks"],
                       whiten=cfg["whiten"]).to(device)
    bus.load_state_dict(ck["model"])
    bus.eval()
    return bus, ck


@torch.no_grad()
def evaluate_bus(ckpt_path, keys, device="cuda:0", root=None,
                 n_positions=4096, seed=1):
    """Return {'retrieval': {..directed R@1/R@10..}, 'self_fve': {..}}."""
    data = PairedActs(keys, root=root, device=device, seed=seed)
    bus, _ = load_bus(ckpt_path, data.dims, device=device, stats=data.stats)
    H = data.batch(n_positions, "eval")
    Z = {k: bus.encode(k, H[k]) for k in keys}
    Zn = {k: F.normalize(Z[k], dim=-1) for k in keys}
    diag = torch.arange(n_positions, device=device)

    self_fve = {}
    for k in keys:
        hn = bus.norm(k, H[k])
        self_fve[k] = round(float(
            1 - (bus.decode_normed(k, Z[k]) - hn).pow(2).sum()
            / (hn - hn.mean(0)).pow(2).sum()), 4)

    retrieval = {}
    for a, b in itertools.permutations(keys, 2):     # directed a -> b
        sim = Zn[a] @ Zn[b].T
        ranks = (sim > sim[diag, diag][:, None]).sum(1) + 1
        retrieval[f"{a}->{b}"] = {
            "R@1": round(float((ranks <= 1).float().mean()) * 100, 2),
            "R@10": round(float((ranks <= 10).float().mean()) * 100, 2)}
    return {"retrieval": retrieval, "self_fve": self_fve, "n_positions": n_positions}
