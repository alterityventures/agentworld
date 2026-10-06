# Guard arithmetic: hourly-context-growth hypothesis check from the usage audit.
# Compare hourly-fire prompt tokens before/after the outage window to test
# the 14:22 guard's suspicion (repeating-fire context growth) vs a one-off.
import os, json, datetime

home = os.path.expanduser("~")
p = f"{home}/.hermes/cron/usage_audit.jsonl"
HOUR = "0d215c77ec48"
for line in open(p, errors="replace"):
    line = line.strip()
    if not line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("job_id") != HOUR:
        continue
    pt = d.get("prompt_tokens"); ct = d.get("completion_tokens")
    if not (isinstance(pt, int) and isinstance(ct, int)):
        print(f"{d.get('ts','?')[:16]}  NULL-TOKEN fire")
        continue
    t = d["ts"][:16]
    print(f"{t}  in={pt:>12,}  out={ct:>9,}  ${(pt/1e6*0.15 + ct/1e6*0.50):.2f}")