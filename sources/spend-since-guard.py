# Parse the FULL usage_audit.jsonl; build per-model counts and cost since 2026-10-06 04:25 AEST (guard anchor).
import os, json, datetime

home = os.path.expanduser("~")
p = f"{home}/.hermes/cron/usage_audit.jsonl"
PRICES = {
    "glm-5.3:cloud": (1.40, 4.40),
    "glm-5.3-flash:cloud": (0.15, 0.50),
    "deepseek-v4-flash:cloud": (0.14, 0.42),
}
ANCHOR = datetime.datetime(2026, 10, 6, 14, 25)  # costlog's last real burn line, AEST = UTC+11, so 03:25Z
ANCHOR_UTC = datetime.datetime(2026, 10, 6, 3, 25)

rows = []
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
    pt = d.get("prompt_tokens"); ct = d.get("completion_tokens")
    model = d.get("model", "?")
    rows.append((t, d.get("job_id"), model, pt, ct))

# window: anchor (03:25Z) .. now
now_utc = datetime.datetime.utcnow()
win = [r for r in rows if ANCHOR_UTC <= r[0] <= now_utc]
print(f"window: {ANCHOR_UTC:%m-%d %H:%M}Z .. {now_utc:%m-%d %H:%M}Z ; fires in window: {len(win)}")
per = {}
tot = 0.0
for t, jid, model, pt, ct in win:
    ok = isinstance(pt, int) and isinstance(ct, int)
    pt = pt or 0; ct = ct or 0
    pin, pout = PRICES.get(model, (0.15, 0.50))
    cost = pt / 1e6 * pin + ct / 1e6 * pout
    key = (jid, model)
    e = per.setdefault(key, [0, 0, 0, 0.0, 0])
    e[0] += 1
    e[1] += pt; e[2] += ct
    e[3] += cost if ok else 0.0
    e[4] += 0 if ok else 1
    tot += cost
print()
cum_named = 0.0
for (jid, model), (n, T_in, T_out, c, nulls) in sorted(per.items()):
    print(f"{jid} {model:22s} fires={n} (null-token={nulls}) in={T_in:,} out={T_out:,} est ${c:.2f}")
    cum_named += c
print(f"\nNamed-fires est since guard anchor: ${cum_named:.2f} (token-based)")
print(f"Null-token fires carry cost too; the 18:48 spend-watch fail = provider 502 (no tokens).")

# Cum burn from costlog anchor: $42.93 as of 14:22 line + null-token fire costs unknown.
print("\nCostlog last pool figure: $57.07 remaining (10-06 14:22), burn $42.93 since 10-02 anchor.")