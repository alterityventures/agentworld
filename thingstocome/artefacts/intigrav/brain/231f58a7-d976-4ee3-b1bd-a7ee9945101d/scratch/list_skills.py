import os
base = '/Users/curtisfox/shrike/Store-V2/agent-quarantine-20261024/home/.hermes/skills'
for r, dirs, files in os.walk(base):
    for fn in sorted(files):
        fp = os.path.join(r, fn)
        print(f"{fp} ({os.path.getsize(fp)} B)")
