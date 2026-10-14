"""The Universal Activation Bus model.

Per model m, a raw activation h_m is mapped into the shared space Z and back:

    encode:  z    = Phi_in( A_enc[m]( normalize_m(h_m) ) )
    decode:  h_m' = normalize_m^{-1}( A_dec[m]( Phi_out(z) ) )

  * normalize_m : per-model z-score + regularized ZCA whitening (fixed buffers,
                  estimated once from a training subsample; never trained).
  * A_enc / A_dec : per-model LINEAR adapters (d_m <-> D). Linear by design:
                  all nonlinear capacity lives in the two shared trunks.
  * Phi_in / Phi_out : shared residual-MLP trunks (identical for every model).
                  Trained in Stage A, then FROZEN when onboarding new models.

Only the adapters and the two trunks are trainable; the normalization buffers
are constants. Losses are computed in the normalized space via ``decode_normed``.
"""
import torch
import torch.nn as nn


class ResBlock(nn.Module):
    """Pre-norm residual MLP block: x + W2 GELU(W1 LN(x))."""

    def __init__(self, d):
        super().__init__()
        self.ln = nn.LayerNorm(d)
        self.fc1 = nn.Linear(d, d)
        self.fc2 = nn.Linear(d, d)

    def forward(self, x):
        return x + self.fc2(torch.nn.functional.gelu(self.fc1(self.ln(x))))


class Trunk(nn.Module):
    """A stack of residual blocks shared across all models (Phi_in or Phi_out)."""

    def __init__(self, d, n_blocks=2):
        super().__init__()
        self.blocks = nn.Sequential(*[ResBlock(d) for _ in range(n_blocks)])

    def forward(self, x):
        return self.blocks(x)


class EncAdapter(nn.Module):
    """Per-model encoder adapter: Linear(d_m -> D), optionally + residual blocks."""

    def __init__(self, d, D, n_blocks=0):
        super().__init__()
        self.lin = nn.Linear(d, D)
        self.blocks = nn.Sequential(*[ResBlock(D) for _ in range(n_blocks)])

    def forward(self, x):
        return self.blocks(self.lin(x))


class DecAdapter(nn.Module):
    """Per-model decoder adapter: (optional residual blocks +) Linear(D -> d_m)."""

    def __init__(self, d, D, n_blocks=0):
        super().__init__()
        self.blocks = nn.Sequential(*[ResBlock(D) for _ in range(n_blocks)])
        self.lin = nn.Linear(D, d)

    def forward(self, x):
        return self.lin(self.blocks(x))


class UniversalBus(nn.Module):
    """Shared bus over a set of models with native widths given by ``dims``.

    Args:
        dims:   {model_key: native_width}
        D:      shared-space width
        n_blocks: residual blocks per trunk
        stats:  {model_key: {"mu", "sd", "zca", "zca_inv"}} normalization buffers.
                If None, identity normalization is used (mu=0, sd=1, no whitening).
        adapter_blocks: residual blocks inside each adapter (0 = purely linear).
        whiten: apply ZCA whitening after z-scoring (requires stats["zca"]).
    """

    def __init__(self, dims, D=3072, n_blocks=2, stats=None,
                 adapter_blocks=0, whiten=False):
        super().__init__()
        self.keys = list(dims)
        self.whiten = whiten
        self.enc = nn.ModuleDict(
            {k: EncAdapter(d, D, adapter_blocks) for k, d in dims.items()})
        self.dec = nn.ModuleDict(
            {k: DecAdapter(d, D, adapter_blocks) for k, d in dims.items()})
        self.F = Trunk(D, n_blocks)   # Phi_in
        self.G = Trunk(D, n_blocks)   # Phi_out
        # Normalization constants are registered as (non-trained) buffers.
        for k, d in dims.items():
            mu = torch.zeros(d) if stats is None else torch.as_tensor(stats[k]["mu"])
            sd = torch.ones(d) if stats is None else torch.as_tensor(stats[k]["sd"])
            self.register_buffer(f"mu_{k}", mu)
            self.register_buffer(f"sd_{k}", sd)
            if whiten:
                self.register_buffer(f"zca_{k}", torch.as_tensor(stats[k]["zca"]))
                self.register_buffer(f"izca_{k}", torch.as_tensor(stats[k]["zca_inv"]))

    # --- per-model normalization (fixed) ---
    def norm(self, k, h):
        z = (h - getattr(self, f"mu_{k}")) / getattr(self, f"sd_{k}")
        if self.whiten:
            z = z @ getattr(self, f"zca_{k}").T
        return z

    def denorm(self, k, z):
        if self.whiten:
            z = z @ getattr(self, f"izca_{k}").T
        return z * getattr(self, f"sd_{k}") + getattr(self, f"mu_{k}")

    # --- encode / decode ---
    def encode(self, k, h):
        """Raw activation h_m [B, d_m] -> shared code z [B, D]."""
        return self.F(self.enc[k](self.norm(k, h)))

    def decode(self, k, z):
        """Shared code z [B, D] -> raw activation space of model k."""
        return self.denorm(k, self.dec[k](self.G(z)))

    def decode_normed(self, k, z):
        """Shared code z -> NORMALIZED space of model k (used for training loss)."""
        return self.dec[k](self.G(z))
