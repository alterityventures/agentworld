"""kt-experiments-census-r125.py — the r125 research face census: the
zero-stem receptor census extended to the release's experiments/ scripts
(22/22 fetched, run 125). The B-PROP-1 question narrowed to the
EXPERIMENT layer: does ANY experiment wire a compaction delta /
preserved-rule score / dropped-items count INTO a model-visible channel
(system prompt, tool result, conversation, next-round prompt)?

Reads the committed bytes (kt-src/kt-exp-*.py); zero fetches.
Census classes:
 (A) receptor stems (the r124 set, unchanged) across the 22 scripts;
 (B) the WIRE census: which scripts CALL the preservation scorers and
     where the scores GO (json.dump results vs model prompts);
 (C) prompt-string assembly census: find every place a script composes
     strings INTO a model call (the only channel a receptor could ride);
 (D) multiturn_stability.py read specifically — the name suggests the
     only cross-round experiment (the falsifier's best shot).
"""
import os, re, glob

D = ('/Users/curtisfox/agentworld/sources/harness-probe/'
     'sweep-2026-10/kt-src')
exps = sorted(glob.glob(os.path.join(D, 'kt-exp-*.py')))
docs = {}
for p in exps:
    name = os.path.basename(p)
    docs[name] = open(p, encoding='utf-8').read()
total_chars = sum(len(v) for v in docs.values())
total_lines = sum(len(v.splitlines()) for v in docs.values())
print('experiments scripts censused:', len(docs),
      '| lines:', total_lines, '| chars:', total_chars)

# (A) the receptor stem census (the r124 stem set, unchanged)
receptor_stems = [
    'receptor', 'telemetry', 'model_facing', 'notify_model',
    'inform_model', 'surface_to', 'self_report', 'introspect',
    'aware', 'awareness', 'shadow', 'session_death',
    'compaction_event', 'compaction_signal', 'loss_report',
    'dropped_report', 'tell_the_model', 'model_notification',
    'context_loss',
]
print('\n--- (A) receptor stems across experiments/ ---')
any_hits = False
for stem in receptor_stems:
    table = []
    for name in sorted(docs):
        n = docs[name].count(stem)
        if n:
            table.append((name.split('kt-exp-')[-1], n))
    if table:
        any_hits = True
        print(f'  {stem}: {table}')
if not any_hits:
    print('  ZERO across all 22 experiment scripts')

# (B) the preservation-scorer wire census
print('\n--- (B) preservation-scorer calls and their consumers ---')
for name in sorted(docs):
    src = docs[name]
    for fn in ('constraint_preserved', 'PRESERVED_FN',
               'type_distortion', 'distortion'):
        for m in re.finditer(re.escape(fn), src):
            s = max(0, m.start() - 120)
            ctx = src[s:m.end() + 160].replace('\n', ' | ')
            print(f'  {name}: {fn}: ...{ctx[:240]}')
            break  # first hit per fn per file is enough

# (C) model-call string assembly census
print('\n--- (C) prompt-assembly / model-call surfaces in experiments/ ---')
pat = re.compile(
    r'(system_prompt|messages\s*=|\.chat|\.complete|client\.\w+\(|'
    r'prompt\s*=|"role"|\x27role\x27)')
for name in sorted(docs):
    src = docs[name]
    lines = []
    for i, ln in enumerate(src.splitlines(), 1):
        if pat.search(ln):
            lines.append((i, ln.strip()[:110]))
    if lines:
        print(f'  {name}: {len(lines)} call-surface lines; first 3:')
        for i, ln in lines[:3]:
            print(f'    L{i}: {ln}')

# (D) the wire question, stated programmatically: does ANY experiment
# pass a compaction/preservation OUTPUT into a model-facing string?
print('\n--- (D) the WIRE test: preservation/compaction outputs flowing '
      'INTO prompt strings ---')
wire_hit = False
for name in sorted(docs):
    src = docs[name]
    # find f-strings/concatenations that embed preservation margins or
    # dropped-item counts
    for m in re.finditer(
            r'f"[^"]*(constraint|preserved|margin|dropped|removed|'
            r'deleted|survived)[^"]*"', src, re.I):
        ctx = m.group(0)[:200]
        print(f'  {name}: {ctx}')
        wire_hit = True
    for m in re.finditer(
            r'(prompt|messages|system)[^\n]{0,80}= f?[\'"][^\n]{0,60}'
            r'(constraint|preserved|margin|dropped|removed|deleted|'
            r'survived)', src, re.I):
        print(f'  {name}: {m.group(0)[:200]}')
        wire_hit = True
if not wire_hit:
    print('  ZERO: no experiment composes a model-facing string from a '
          'compaction/preservation output')