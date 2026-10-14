"""Stage B: onboard a held-out model onto a FROZEN bus.

Everything trained in Stage A (the shared trunks and every source adapter) is
frozen. Only the new model's encoder/decoder adapter pair is trained, on a
small calibration set, with:

    L = MSE( decode_new(z_new),  norm_new(h_new) )          self-recon
      + lam_cons * MSE( z_new,  stopgrad(mean_m z_m) )      consensus alignment

The consensus term pulls the new model's code onto the average code the frozen
source models already assign to the same position, so the new model lands in the
existing shared geometry without moving it. No source-model or bus weights change.
"""
import json
import os
import time

import numpy as np
import torch
import torch.nn.functional as F

from .bus import UniversalBus
from .data import PairedActs


@torch.no_grad()
def _evaluate(bus, data, source_keys, new, bs):
    H = data.batch(bs, "eval")
    Z = {k: bus.encode(k, H[k]) for k in source_keys + [new]}
    hn = bus.norm(new, H[new])
    out = {f"fve_{new}": round(
        float(1 - (bus.decode_normed(new, Z[new]) - hn).pow(2).sum()
              / (hn - hn.mean(0)).pow(2).sum()), 4)}
    diag = torch.arange(bs)
    for k in source_keys:
        sim = F.normalize(Z[new], dim=-1) @ F.normalize(Z[k], dim=-1).T
        ranks = (sim > sim[diag, diag][:, None]).sum(1) + 1
        out[f"r1_{k}"] = round(float((ranks <= 1).float().mean()) * 100, 1)
        out[f"r10_{k}"] = round(float((ranks <= 10).float().mean()) * 100, 1)
    return out


def onboard_model(source_keys, new, init_ckpt, cfg, device="cuda:0",
                  out_dir="runs/onboard", root=None):
    """Attach ``new`` to the frozen bus in ``init_ckpt``. Returns (bus, metrics)."""
    torch.manual_seed(cfg["seed"])
    keys = source_keys + [new]
    data = PairedActs(keys, root=root, device=device, seed=cfg["seed"])
    ck = torch.load(init_ckpt, map_location=device, weights_only=False)
    bcfg = ck["cfg"]
    bus = UniversalBus(data.dims, D=bcfg["D"], n_blocks=bcfg["trunk_blocks"],
                       stats=data.stats, adapter_blocks=bcfg["adapter_blocks"],
                       whiten=bcfg["whiten"]).to(device)
    missing, unexpected = bus.load_state_dict(ck["model"], strict=False)
    assert not unexpected, unexpected
    assert all(new in m for m in missing), f"unexpected missing keys: {missing}"

    # Freeze everything except the new adapter pair.
    for n, p in bus.named_parameters():
        p.requires_grad = n.startswith((f"enc.{new}", f"dec.{new}"))
    train_params = [p for p in bus.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(train_params, lr=cfg["lr"])

    rng = np.random.default_rng(cfg["seed"])
    calib = np.sort(rng.choice(data.train_idx, cfg["calib_positions"], replace=False))
    os.makedirs(out_dir, exist_ok=True)
    logf = open(os.path.join(out_dir, "metrics.jsonl"), "a")
    t0 = time.time()
    rec = {}

    for step in range(1, cfg["steps"] + 1):
        idx = np.sort(rng.choice(calib, cfg["batch_size"], replace=False))
        H = data.rows(idx)
        with torch.autocast(device.split(":")[0], dtype=torch.bfloat16):
            with torch.no_grad():
                z_star = torch.stack([bus.encode(k, H[k]) for k in source_keys]).mean(0)
            z_new = bus.encode(new, H[new])
            hn = bus.norm(new, H[new])
            l_self = F.mse_loss(bus.decode_normed(new, z_new), hn)
            l_cons = F.mse_loss(z_new, z_star)
            loss = l_self + cfg["lam_cons"] * l_cons
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()

        if step % cfg.get("eval_every", 500) == 0 or step == cfg["steps"]:
            bus.eval()
            ev = _evaluate(bus, data, source_keys, new, cfg["batch_size"])
            bus.train()
            rec = dict(step=step, l_self=round(float(l_self.detach()), 4),
                       l_cons=round(float(l_cons.detach()), 4), **ev,
                       minutes=round((time.time() - t0) / 60, 1))
            print(json.dumps(rec), flush=True)
            logf.write(json.dumps(rec) + "\n")
            logf.flush()
            torch.save({"model": bus.state_dict(), "cfg": bcfg,
                        "keys": keys, "onboard": cfg, "step": step},
                       os.path.join(out_dir, "ckpt.pt"))
    logf.close()
    return bus, rec
