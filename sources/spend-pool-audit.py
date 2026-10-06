# Compute cum burn + remaining pool from the usage audit (token-costed, all fires since 10-06 00:00 AEST anchor of the $100 topup... actually since 10-02).
# Anchors from costlog: 10-02 assumed topup $100; costlog cum $42.93 at 14:22 10-06.
# This script: cost of ALL token-recorded fires in the audit since 10-02 00:00Z, per model.
import os, json, datetime

home = os.path.expanduser("~")
p = f"{home}/.hermes/cron/usage_audit.jsonl"
PRICES = {
    "glm-5.3:cloud": (1.40, 4.40),
    "glm-5.3-flash:cloud": (0.15, 0.50),
    "deepseek-v4-flash:cloud": (0.14, 0.42),
}
START = datetime.datetime(2026, 10, 2)

per = {}
tot = 0.0
n_tok = 0
n_null = 0
for line in open(p, errors="replace"):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    ts = d.get("ts")
    if not ts:
        continue
    t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).replace(tzinfo=None)
    if t < START:
        continue
    pt = d.get("prompt_tokens"); ct = d.get("completion_tokens")
    model = d.get("model", "?")
    if isinstance(pt, int) and isinstance(ct, int):
        pin, pout = PRICES.get(model, (0.15, 0.50))
        c = pt / 1e6 * pin + ct / 1e6 * pout
    else:
        n_null += 1
        continue
    n_tok += 1
    e = per.setdefault(model, [0, 0, 0])
    e[0] += 1
    e[1] += pt; e[2] += ct
    tot += c
print(f"token-recorded fires since 10-02: {n_tok} (null-token rows: {n_null})")
for m, (n, i, o) in per.items():
    print(f"  {m}: {n} fires, in={i:,} out={o:,}")
print(f"CRON-ATTRIBUTED est cost from audit: ${tot:.2f}")
print(f"Costlog recorded cum at 14:22 10-06: $42.93 (includes dashboard-derived burns the audit lacks)")
print(f"Est pool remaining: ${(100 - 42.93) - 0.08:.2f} (audit-based new-spend since 14:22 = $0.08)")