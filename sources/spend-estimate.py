#!/usr/bin/env python3
"""POOL GUARD — spend + pool estimate for daily-spend-watch (job 68600ca96fc3).

Reads the gateway's own usage ledger (~/.hermes/cron/usage_audit.jsonl) and
~/.hermes/cron/executions.db. No network, no .env, no subagents.

Window model:
  window_start = ts of the LAST token-bearing (successful) audit row
                 (spend "since the last fire that consumed");
                 fallback: now - 4h.
Pool model (assumptions, stated in log line):
  - topup anchor: 2026-10-02T00:00:00Z (latest topup known at 2026-10-06;
    costlog mentions none) — pool = $100 at anchor.
  - burn = ALL token-bearing rows since anchor (cron-attributed only;
    primary-session usage is not recorded anywhere local).
Pause rule (decided by human operator, not this script):
  PAUSE if  remaining / days_left_in_month  <  current daily rate.
  Decision basis: trailing-24h spend as the honest rate (since-last-check
  windows are 4h and spike whenever a big fire lands inside them).
"""
import json
import sqlite3
import os
from datetime import datetime, timedelta, timezone
from collections import defaultdict

AUDIT = "/Users/curtisfox/.hermes/cron/usage_audit.jsonl"
EXEC_DB = "/Users/curtisfox/.hermes/cron/executions.db"
COSTLOG = "/Users/curtisfox/agentworld/costlog.md"

# List prices per model: (input $/M, output $/M)
PRICES = {
    "glm-5.3": (1.40 / 1e6, 4.40 / 1e6),
    "glm-5.3-flash": (0.15 / 1e6, 0.50 / 1e6),
    "deepseek-v4-flash": (0.035 / 1e6, 0.07 / 1e6),
}
POOL_AT_ANCHOR = 100.00
ANCHOR = datetime(2026, 10, 2, tzinfo=timezone.utc)


def price_key(model):
    # longest-prefix first so glm-5.3-flash is not shadowed by glm-5.3
    for k in sorted(PRICES, key=len, reverse=True):
        if model.startswith(k):
            return k
    return None


def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


now = datetime.now(timezone.utc)

rows = []
with open(AUDIT) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
            r["_ts"] = parse_ts(r["ts"])
        except (ValueError, KeyError, TypeError):
            continue
        rows.append(r)

# Last token-bearing row anywhere (window start)
tok_rows = [r for r in rows if r.get("error") is None and r.get("prompt_tokens") is not None]
if tok_rows:
    last_tok = max(tok_rows, key=lambda r: r["_ts"])
    window_start = last_tok["_ts"]
else:
    window_start = now - timedelta(hours=4)

in_win = [r for r in rows if r["_ts"] >= window_start and r not in ()]
spend_rows = [r for r in in_win if r.get("error") is None and r.get("prompt_tokens") is not None]
null_rows = [r for r in in_win if r.get("error") is not None or r.get("prompt_tokens") is None]

by_model = defaultdict(lambda: {"reqs": 0, "in": 0, "out": 0, "cost": 0.0})
for r in spend_rows:
    k = price_key(r.get("model") or "") or "OTHER:" + str(r.get("model"))
    m = by_model[k]
    m["reqs"] += 1
    m["in"] += r["prompt_tokens"]
    m["out"] += r["completion_tokens"]
    pin, pout = PRICES.get(k, (0.0, 0.0))
    m["cost"] += r["prompt_tokens"] * pin + r["completion_tokens"] * pout

spend_since = sum(m["cost"] for m in by_model.values())
reqs_since = sum(m["reqs"] for m in by_model.values())

# Cumulative burn since anchor + pool remaining
anchor_rows = [r for r in rows if r["_ts"] >= ANCHOR and r.get("error") is None and r.get("prompt_tokens") is not None]
cum = 0.0
cum_by_model = defaultdict(lambda: {"reqs": 0, "cost": 0.0})
for r in anchor_rows:
    k = price_key(r.get("model") or "") or "OTHER"
    c = r["prompt_tokens"] * PRICES.get(k, (0, 0))[0] + r["completion_tokens"] * PRICES.get(k, (0, 0))[1]
    cum += c
    cum_by_model[k]["reqs"] += 1
    cum_by_model[k]["cost"] += c

pool_remaining = POOL_AT_ANCHOR - cum

# Window duration and daily rate
elapsed_h = (now - window_start).total_seconds() / 3600.0
rate_per_day = spend_since / max(elapsed_h, 0.01) * 24.0

# Days left in current month (AEST/AEDT local ~UTC+11 in Oct), counted to midnight
local_tz = timezone(timedelta(hours=11))
now_local = now.astimezone(local_tz)
if now_local.month == 12:
    nxt = now_local.replace(year=now_local.year + 1, month=1, day=1,
                            hour=0, minute=0, second=0, microsecond=0)
else:
    nxt = now_local.replace(month=now_local.month + 1, day=1,
                            hour=0, minute=0, second=0, microsecond=0)
days_left = max((nxt - now_local).total_seconds() / 86400.0, 0.0)
projected_monthend = pool_remaining - rate_per_day * days_left

# Trailing-24h spend (honest rate for the pause decision; single-fire window
# rates spike whenever a big fire lands inside the since-last-check window)
h24 = now - timedelta(hours=24)
in24 = [r for r in rows if r["_ts"] >= h24 and r.get("error") is None and r.get("prompt_tokens") is not None]
spend24 = 0.0
for r in in24:
    k = price_key(r.get("model") or "") or "OTHER"
    spend24 += r["prompt_tokens"] * PRICES.get(k, (0, 0))[0] + r["completion_tokens"] * PRICES.get(k, (0, 0))[1]
rate24_per_day = spend24

# Executions: failed fires of model-bearing jobs since window_start
MODEL_JOBS = ("0d215c77ec48", "6e689415e9c9", "ddf03df6bf63", "68600ca96fc3")
fail_counts = defaultdict(int)
db = sqlite3.connect(EXEC_DB)
for row in db.execute(
    "SELECT job_id, status FROM executions WHERE claimed_at >= ?",
    (window_start.isoformat(),),
):
    job_id, status = row
    if job_id in MODEL_JOBS:
        fail_counts[status] += 1
db.close()

print("NOW:", now.isoformat())
print("WINDOW_START:", window_start.isoformat(), f"(+{elapsed_h:.1f}h ago)")
print("SPEND_SINCE_LAST_TOK_FIRE: $%.4f" % spend_since)
for k in sorted(by_model):
    m = by_model[k]
    print(f"  {k}: {m['reqs']} reqs / {m['in']} in + {m['out']} out -> ${m['cost']:.4f}")
print("NULL_TOKEN_FAIL_ROWS_IN_WIN:", len(null_rows))
print("EXEC_SINCE_WIN:", dict(fail_counts))
print("CUM_BURN_SINCE_ANCHOR(10-02): $%.4f  (%d rows)" % (cum, len(anchor_rows)))
for k in sorted(cum_by_model):
    print(f"  cum {k}: {cum_by_model[k]['reqs']} reqs ${cum_by_model[k]['cost']:.4f}")
print("EST_POOL_REMAINING: $%.2f" % pool_remaining)
print("RATE: $%.2f/day  |  days_left: %.1f  |  projected_monthend: $%.2f" % (rate_per_day, days_left, projected_monthend))
print("TRAILING_24H: $%.2f (%d token fires) -> $%.2f/day" % (spend24, len(in24), rate24_per_day))
print("PAUSE_DECISION (on trailing-24h, projected_monthend24):", pool_remaining - rate24_per_day * days_left < 0)

# Append one line to costlog
today = now_local.strftime("%Y-%m-%dT%H:%M")
if not os.path.exists(COSTLOG):
    with open(COSTLOG, "w") as f:
        f.write("# Cost log — daily-spend-watch\n"
                "# Format: DATE | per-model reqs/tokens/cost (list prices) | 24h est total | trend vs $4.47/day\n\n")
mm = "; ".join(f"{k}: {m['reqs']}r ${m['cost']:.2f}" for k, m in sorted(by_model.items())) or "none"
with open(COSTLOG, "a") as f:
    f.write(
        f"{today} GUARD (since-last-tok-fire {elapsed_h:.1f}h) | {mm} -> ${spend_since:.2f} "
        f"| null-token failed fires in win: {len(null_rows)} "
        f"| cum burn since 10-02 anchor ${cum:.2f} -> EST POOL REMAINING ${pool_remaining:.2f} "
        f"(assumed topup 10-02 $100; cron-attributed only, primary-session usage unmeasured) "
        f"| rate ${rate_per_day:.2f}/day vs $4.47 break-even "
        f"| trailing-24h ${spend24:.2f} (${rate24_per_day:.2f}/day) "
        f"| proj month-end on trailing-24h ${pool_remaining - rate24_per_day * days_left:.2f} -> PAUSE DECISION={pool_remaining - rate24_per_day * days_left < 0}\n"
    )
print("APPENDED:", COSTLOG)