"""pin-latentcompaction-tree-r127.py — the latent-compaction repo's
top-level inventory: parse the contents-API ROOT list (a JSON ARRAY,
not a dict-with-tree — the parser's first form was wrong, disclosed),
print names/types/sizes, and select the module set for the wire census
(the B-PROP-1 NEW-CELL face: does ANY released module wire preservation
/ importance telemetry into a model-facing channel?)."""
import json
import os

HERE = ('/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10')
t = json.load(open(os.path.join(HERE, 'gh-repo-latentcompaction-tree-r127.json')))
assert isinstance(t, list), f"contents root is {type(t).__name__}, not array"

print('top-level entries:', len(t))
py_files = []
for e in t:
    print(f"  {e['type']:5} {e.get('size', 0):>8}  {e['path']}")
    if e['type'] == 'file' and e['path'].endswith('.py'):
        py_files.append(e['path'])
print('\nroot .py files:', py_files)