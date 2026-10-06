# Inspect spends / usage records across ~/.hermes (read-only discovery probe).
import os, glob

home = os.path.expanduser("~")
cands = [
    f"{home}/.hermes/usage",
    f"{home}/.hermes/usage.db",
    f"{home}/.hermes/spend.db",
    f"{home}/.hermes/gateway",
    f"{home}/.hermes/gateway.db",
    f"{home}/.hermes/metering",
    f"{home}/.hermes/telemetry",
]
for c in cands:
    if os.path.exists(c):
        print("EXISTS:", c)

# look for dbs anywhere in .hermes
for db in glob.glob(f"{home}/.hermes/**/*.db", recursive=True) + glob.glob(f"{home}/.hermes/*.db"):
    print("DB:", db, os.path.getsize(db))
# and jsonl ledgers that look like usage
for j in glob.glob(f"{home}/.hermes/**/*.jsonl", recursive=True):
    sz = os.path.getsize(j)
    if sz > 1000:
        print("JSONL:", j, sz)