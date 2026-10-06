# Guard spend estimator — EDITED 2026-10-07 ~07:00 AEDT.
# Window: since the 02:58 guard line's cum anchor (cum $43.52 covers all token fires
# through 2026-10-06T15:58:46Z). New spend = token rows strictly after that ts.
import os, json, datetime

home = os.path.expanduser("~")
p = f"{home}/.hermes/cron/usage_audit.jsonl"
PRICES = {
    "glm-5.3:cloud": (1.40, 4.40),
    "glm-5.3-flash:cloud": (0.15, 0.50),
    "deepseek-v4-flash:cloud": (0.14, 0.42),
}
CUM_ANCHOR_COST = 43.52          # costlog 02:58 line
CUM_ANCHOR_TS = "2026-10-06T15:58:46"  # window START (exclusive), the 02:58 guard fire ts
POOL_START = 100.0               # assumed topup 10-02 (costlog standing assumption)

def parse_ts(ts):
    return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).replace(tzinfo=None)

anchor_dt = parse_ts(CUM_ANCHOR_TS)
now_utc = datetime.datetime.utcnow()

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
    t = parse_ts(ts)
    rows.append((t, d.get("job_id"), d.get("model", "?"),
                 d.get("prompt_tokens"), d.get("completion_tokens")))

win = [r for r in rows if r[0] > anchor_dt]
per = {}
tot = 0.0
nulls = 0
for t, jid, model, pt, ct in win:
    ok = isinstance(pt, int) and isinstance(ct, int)
    pt = pt or 0; ct = ct or 0
    pin, pout = PRICES.get(model, (0.15, 0.50))
    cost = pt / 1e6 * pin + ct / 1e6 * pout
    e = per.setdefault(jid, [0, 0, 0, 0.0, 0])
    e[0] += 1
    e[1] += pt; e[2] += ct
    e[3] += cost if ok else 0.0
    e[4] += 0 if ok else 1
    tot += cost
    if not ok:
        nulls += 1

print(f"window: {anchor_dt:%m-%d %H:%M}Z .. {now_utc:%m-%d %H:%M}Z  fires={len(win)} nulls={nulls}")
for jid, (n, i_, o, c, nul) in sorted(per.items()):
    print(f"  {jid}: fires={n} nulls={nul} in={i_:,} out={o:,} est ${c:.2f}")
new_spend = tot
cum = CUM_ANCHOR_COST + new_spend
pool = POOL_START - cum
print(f"new spend since anchor: ${new_spend:.2f}")
print(f"cum burn: ${cum:.2f}  -> POOL REMAINING ${pool:.2f}")

# Trailing-24h total burn (all token rows in last 24h)
tr24 = sum(
    ((pt or 0) / 1e6 * PRICES.get(m, (0.15, 0.50))[0]) + ((ct or 0) / 1e6 * PRICES.get(m, (0.15, 0.50))[1])
    for t, jid, m, pt, ct in rows
    if (now_utc - t).total_seconds() <= 86400 and isinstance(pt, int) and isinstance(ct, int)
)
print(f"trailing-24h token burn: ${tr24:.2f}  -> $/day if repeated: {tr24:.2f}")

# Month-end projection
days_left = 24.0  # Oct 7 ~07:00 AEDT -> Oct 31 end
allowance = pool / days_left
proj_24h = pool - tr24 * days_left
# cluster scenario: the two resumed hourly fires' cost repeated each hour
heavy = sum(e[3] for jid, e in per.items() if jid == "0d215c77ec48")
n_heavy = per.get("0d215c77ec48", [0,0,0,0,0])[0]
proj_heavy_hourly = pool - (heavy / max(n_heavy, 1)) * 24 * days_left
print(f"allowance: ${allowance:.2f}/day over {days_left:.0f}d left")
print(f"projection @ trailing-24h rate: ${proj_24h:.2f}")
print(f"projection @ heavy-fire hourly (avg ${heavy/max(n_heavy,1):.2f}/fire x24): ${proj_heavy_hourly:.2f}")
met = proj_24h < 0 or proj_heavy_hourly < 0
print(f"PAUSE_CONDITION_MET: {met}")