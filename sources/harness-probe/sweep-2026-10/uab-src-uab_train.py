"""Stage A: jointly train the source interface.

Objective (all terms in the normalized space):

    L = lam_self  * mean_m  MSE( decode_m(z_m),  norm_m(h_m) )        self-recon
      + lam_cross * mean_{m!=n} MSE( decode_n(z_m), norm_n(h_n) )     cross-recon
      + lam_nce   * mean_{m<n}  InfoNCE(z_m, z_n)                     instance align

self-recon keeps each model's information; cross-recon makes every decoder able
to read any model's code; InfoNCE ties the same position's codes together across
models (establishing a shared instance identity). MSE is mean-reduced over the
target width, so loss weights are width-independent.
"""
import itertools
import json
import os
import time

import torch
import torch.nn.functional as F

from .bus import UniversalBus
from .data import PairedActs


def info_nce(za, zb, tau):
    """Symmetric in-batch InfoNCE; returns (loss, similarity matrix)."""
    za, zb = F.normalize(za, dim=-1), F.normalize(zb, dim=-1)
    sim = za @ zb.T / tau
    tgt = torch.arange(len(sim), device=sim.device)
    loss = 0.5 * (F.cross_entropy(sim, tgt) + F.cross_entropy(sim.T, tgt))
    return loss, sim


@torch.no_grad()
def _evaluate(bus, data, bs, tau, n_batches=8):
    keys = data.keys
    fve_num = {k: 0.0 for k in keys}
    fve_den = {k: 0.0 for k in keys}
    hit = tot = 0
    for _ in range(n_batches):
        H = data.batch(bs, "eval")
        Z = {k: bus.encode(k, H[k]) for k in keys}
        for k in keys:
            hn = bus.norm(k, H[k])
            fve_num[k] += (bus.decode_normed(k, Z[k]) - hn).pow(2).sum().item()
            fve_den[k] += (hn - hn.mean(0)).pow(2).sum().item()
        for a, b in itertools.combinations(keys, 2):
            _, sim = info_nce(Z[a], Z[b], tau)
            tgt = torch.arange(len(sim), device=sim.device)
            hit += (sim.argmax(1) == tgt).sum().item()
            tot += len(sim)
    fve = {k: 1 - fve_num[k] / fve_den[k] for k in keys}
    return fve, hit / tot


def train_bus(keys, cfg, device="cuda:0", out_dir="runs/bus", root=None):
    """Train the bus on ``keys`` and save a checkpoint. Returns (bus, final_metrics)."""
    torch.manual_seed(cfg["seed"])
    data = PairedActs(keys, root=root, device=device, seed=cfg["seed"])
    bus = UniversalBus(data.dims, D=cfg["D"], n_blocks=cfg["trunk_blocks"],
                       stats=data.stats, adapter_blocks=cfg["adapter_blocks"],
                       whiten=cfg["whiten"]).to(device)
    opt = torch.optim.AdamW([
        {"params": [p for n, p in bus.named_parameters()
                    if n.startswith(("enc", "dec"))], "lr": cfg["lr_adapter"]},
        {"params": list(bus.F.parameters()) + list(bus.G.parameters()),
         "lr": cfg["lr_trunk"]}])
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, cfg["steps"])
    pairs = list(itertools.combinations(keys, 2))
    os.makedirs(out_dir, exist_ok=True)
    logf = open(os.path.join(out_dir, "metrics.jsonl"), "a")
    t0 = time.time()
    rec = {}

    for step in range(1, cfg["steps"] + 1):
        H = data.batch(cfg["batch_size"], "train")
        with torch.autocast(device.split(":")[0], dtype=torch.bfloat16):
            Z = {k: bus.encode(k, H[k]) for k in keys}
            l_self = sum(F.mse_loss(bus.decode_normed(k, Z[k]), bus.norm(k, H[k]))
                         for k in keys)
            l_nce = sum(info_nce(Z[x], Z[y], cfg["tau"])[0] for x, y in pairs) / len(pairs)
            l_cross = torch.zeros((), device=device)
            if cfg["lam_cross"] > 0:
                for x, y in pairs:   # both decode directions
                    l_cross = l_cross \
                        + F.mse_loss(bus.decode_normed(y, Z[x]), bus.norm(y, H[y])) \
                        + F.mse_loss(bus.decode_normed(x, Z[y]), bus.norm(x, H[x]))
                l_cross = l_cross / (2 * len(pairs))
            loss = (cfg["lam_self"] * l_self
                    + cfg["lam_nce"] * l_nce
                    + cfg["lam_cross"] * l_cross)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(bus.parameters(), cfg["grad_clip"])
        opt.step()
        sched.step()

        if step % cfg.get("eval_every", 500) == 0 or step == cfg["steps"]:
            bus.eval()
            fve, ret = _evaluate(bus, data, cfg["batch_size"], cfg["tau"])
            bus.train()
            rec = dict(step=step, l_self=float(l_self.detach()),
                       l_nce=float(l_nce.detach()), l_cross=float(l_cross.detach()),
                       ret_top1=round(ret, 5),
                       **{f"fve_{k}": round(v, 4) for k, v in fve.items()},
                       minutes=round((time.time() - t0) / 60, 1))
            print(json.dumps(rec), flush=True)
            logf.write(json.dumps(rec) + "\n")
            logf.flush()
            torch.save({"model": bus.state_dict(),
                        "cfg": cfg, "keys": keys, "step": step},
                       os.path.join(out_dir, "ckpt.pt"))
    logf.close()
    return bus, rec
