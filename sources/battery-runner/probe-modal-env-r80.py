import os
import subprocess
import sys

home = os.path.expanduser("~")
print("modal.toml exists:", os.path.exists(os.path.join(home, ".modal.toml")))
print("modal dir exists:", os.path.isdir(os.path.join(home, ".modal")))
for sub in ("token", "token.json"):
    p = os.path.join(home, ".modal", sub)
    if os.path.exists(p):
        print(f"  ~/{sub} exists ({os.path.getsize(p)} bytes)")
r = subprocess.run([sys.executable, "-m", "modal", "app", "list"], capture_output=True, text=True, timeout=120)
print("--- app list stdout ---")
print(r.stdout[-2000:])
err = r.stderr[-1000:]
if err.strip():
    print("--- stderr tail ---")
    print(err)