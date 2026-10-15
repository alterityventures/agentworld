"""kt-experiments-census2-r125.py — the WIRE-verdict classifier, run 125:
for EVERY f-string/print hit the (D) census found, decide its CONSUMER —
model-facing (inside a client.complete content block) vs operator-side
(print/json.dump). Programmatic: walk each script, collect the string
literals used INSIDE complete([...content...]) calls, then check whether
any compaction/preservation variable is interpolated into one."""
import glob, os, re

D = ('/Users/curtisfox/agentworld/sources/harness-probe/'
     'sweep-2026-10/kt-src')
exps = sorted(glob.glob(os.path.join(D, 'kt-exp-*.py')))

compaction_vars = re.compile(
    r'\b(constraint_preserved\w*|PRESERVED_FN|_per_type_preservation\w*|'
    r'cr\b|c_recall\w*|preserved\w*|margin\w*|dropped\w*|reinserted\w*)\b')

model_facing_hits = []
for p in exps:
    name = os.path.basename(p)
    src = open(p, encoding='utf-8').read()
    # capture each client.complete(...) call's full argument block
    for m in re.finditer(r'client\.complete\((.*?)\)\s*\n', src, re.S):
        block = m.group(1)
        # find every f-string within the content args
        for fm in re.finditer(r'f"""(?:.*?)"""|f"(?:[^"]*)"', block, re.S):
            lit = fm.group(0)
            if compaction_vars.search(lit):
                model_facing_hits.append((name, lit[:160]))
    # also: variables assigned inside the call block that came FROM a
    # preservation computation earlier in the file (two-step wires)
    for m in re.finditer(r'(\w+)\s*=\s*f"([^"]*)"', src):
        var, lit = m.group(1), m.group(2)
        if compaction_vars.search(lit):
            # is this var used inside a complete() call later?
            later = src[m.end():]
            use = re.search(r'client\.complete\([^)]*\b' + re.escape(var)
                            + r'\b', later, re.S)
            if use:
                model_facing_hits.append((name,
                    f'TWO-STEP via {var}: {lit[:140]}'))

print('model-facing compaction interpolations:', len(model_facing_hits))
for h in model_facing_hits:
    print(' ', h)
if not model_facing_hits:
    print('  ZERO: no compaction/preservation output reaches any '
          'client.complete() content in any of the 22 experiment scripts')

# the print()-side census: where DO the scores go?
print()
print('--- consumer census for constraint_preserved / preservation scores ---')
for p in exps:
    name = os.path.basename(p)
    src = open(p, encoding='utf-8').read()
    for m in re.finditer(r'constraint_preserved\w*', src):
        ln = src[:m.start()].count('\n') + 1
        line = src.splitlines()[ln - 1].strip()
        print(f'  {name} L{ln}: {line[:110]}')
        break