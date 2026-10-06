# Tail-read the usage audit ledger, last 30 lines.
import os, json
p = os.path.expanduser("~/.hermes/cron/usage_audit.jsonl")
lines = open(p, errors="replace").read().strip().splitlines()
print("total lines:", len(lines))
for line in lines[-30:]:
    try:
        d = json.loads(line)
    except Exception:
        print("RAW:", line[:200])
        continue
    keys = list(d.keys())
    print({k: (str(v)[:60]) for k, v in d.items() if k in (
        "ts", "timestamp", "date", "job", "job_id", "model", "calls", "reqs",
        "est_usd", "est_cost_usd", "total_est_usd", "window", "trend", "verdict",
        "note", "prompt_tokens", "completion_tokens")})