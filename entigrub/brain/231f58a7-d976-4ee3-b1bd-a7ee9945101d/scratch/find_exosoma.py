import os

for root_dir in ['/Users/curtisfox/exosoma']:
    if os.path.exists(root_dir):
        print(f"=== {root_dir} EXISTS ===")
        for r, dirs, files in os.walk(root_dir):
            if '.git' in dirs:
                dirs.remove('.git')
            if 'node_modules' in dirs:
                dirs.remove('node_modules')
            if '.venv' in dirs:
                dirs.remove('.venv')
            for fn in sorted(files):
                fp = os.path.join(r, fn)
                try:
                    sz = os.path.getsize(fp)
                except:
                    sz = -1
                print(f"  {fp} ({sz} B)")
    else:
        print(f"=== {root_dir} NOT FOUND at top level ===")

# Also search for exosoma across /Users/curtisfox
for base in ['/Users/curtisfox', '/Users/curtisfox/agentworld', '/Users/curtisfox/shrike', '/Users/curtisfox/umbra']:
    for r, dirs, files in os.walk(base):
        if r == '/Users/curtisfox':
            for d in dirs:
                if 'exo' in d.lower() or 'soma' in d.lower() or 'precis' in d.lower() or 'canary' in d.lower():
                    print(f"Top-level dir match: {os.path.join(r, d)}")
            break
        if 'Store-V2' in r and 'dot_hermes' not in r:
            continue
        if '.git' in dirs:
            dirs.remove('.git')
        for fn in files:
            if 'exo' in fn.lower() or 'soma' in fn.lower() or 'precis' in fn.lower() or 'canary' in fn.lower():
                print(f"File name match: {os.path.join(r, fn)}")
