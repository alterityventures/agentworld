import subprocess
import sys

r = subprocess.run(["/opt/homebrew/bin/python3", "-c",
                    "import modal, sys; print(sys.executable, modal.__version__)"],
                   capture_output=True, text=True)
print("homebrew3.9/python3:", r.stdout.strip() or r.stderr.strip()[-200:])
r2 = subprocess.run(["python3", "-c",
                     "import sys; print(sys.executable)"],
                    capture_output=True, text=True)
print("foreground python3 resolves:", r2.stdout.strip())
r3 = subprocess.run(["python3", "-c",
                     "import modal; print(modal.__version__)"],
                    capture_output=True, text=True)
print("foreground modal:", r3.stdout.strip() or
      r3.stderr.strip()[-160:])
r4 = subprocess.run(["python3", "probe-quirk-id-r80.py"],
                    capture_output=True, text=True, timeout=90)
print("foreground script re-run OK:",
      r4.stdout.strip().splitlines()[-1] if r4.stdout.strip() else
      r4.stderr.strip()[-120:])