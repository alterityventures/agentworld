# check: add-sources-master-gothic.py ran with a DIFFERENT path arg? find the SOURCES-MASTER state
# The script printed "SOURCES-MASTER.md amended; new size 13401" and the grep found the gothic line —
# so the file was edited; but the SCRIPT file itself is not in sources/gothic-thread/. Where is it?
import os
cands = []
for root, dirs, files in os.walk('/Users/curtisfox/agentworld'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '__pycache__')]
    for f in files:
        if f == 'add-sources-master-gothic.py':
            cands.append(os.path.join(root, f))
print('found:', cands)
s = open('/Users/curtisfox/agentworld/SOURCES-MASTER.md', encoding='utf-8').read()
print('gothic line present in SOURCES-MASTER:', 'gothic-thread/' in s)