"""kt-census-r124.py — the zero-stem receptor census over the COMPLETE
knowledge_triage package (12/12 modules + README, run 124; read-only,
zero fetches). The B-PROP-1 cell question: does any line of the released
package publish session-death / compaction-shadow class telemetry through
an INSTALLED receptor channel — i.e., does the harness surface to the
MODEL what the harness deleted? Census stems chosen to catch any of:
(a) runtime context-loss signals returned to a model-facing channel
    (system prompt / tool result / conversation), (b) counters of what
    compaction discarded being READ by anything agent-facing,
(c) preserved-verbatim rules surfaced AS telemetry to the model.
Also: line-level census of what the package DOES instrument
(spend/cost/secrets — the operator-side faces)."""
import os, re

D = ('/Users/curtisfox/agentworld/sources/harness-probe/'
     'sweep-2026-10/kt-src')
mods = sorted(f for f in os.listdir(D)
              if f.startswith('kt-') and f.endswith('.py'))
docs = {}
for f in mods:
    docs[f] = open(os.path.join(D, f), encoding='utf-8').read()
readme = open(os.path.join(D, 'kt-README.md'), encoding='utf-8').read()
total_lines = sum(len(v.splitlines()) for v in docs.values())
total_chars = sum(len(v) for v in docs.values()) + len(readme)
print('modules censused:', len(mods), '| py lines:', total_lines,
      '| chars incl README:', total_chars)

# --- the receptor stem census ---
# stems = any vocabulary for surfacing context-loss / compaction events
# to the MODEL side (receptor class), vs internal operator accounting.
receptor_stems = [
    'receptor', 'telemetry', 'signal_to_model', 'model_facing',
    'notify_model', 'inform_model', 'surface_to', 'observe', 'observation',
    'self_report', 'introspect', 'aware', 'awareness', 'shadow',
    'session_death', 'compaction_event', 'compaction_signal',
    'loss_report', 'deleted_report', 'dropped_report',
    'tell_the_model', 'model_notification', 'context_loss',
]
operator_stems = [
    'spend', 'cost', 'budget', 'cap_usd', 'token_estimate',
    'safety_margin', 'margin', 'recall', 'preserved', 'violation',
]
print('\n--- receptor stems (the cell) ---')
hits = []
for stem in receptor_stems:
    n_py = sum(v.count(stem) for v in docs.values())
    n_rm = readme.count(stem)
    if n_py or n_rm:
        hits.append((stem, n_py, n_rm))
        print(f'  {stem}: py={n_py} readme={n_rm}')
if not hits:
    print('  ZERO across all 12 modules + README')

print('\n--- operator stems (what IS instrumented) ---')
for stem in operator_stems:
    n_py = sum(v.count(stem) for v in docs.values())
    if n_py:
        print(f'  {stem}: {n_py}')

# --- the model-facing interface scan: what returns to the agent? ---
print('\n--- return-value surfaces of the two compaction operators ---')
op = docs['kt-operators.py']
for fn in ('type_compact', 'type_decompose', 'type_retrieve'):
    m = re.search(r'def %s\(.*?\n(.*?)(?=\ndef |\n# |\Z)' % fn, op, re.S)
    body = m.group(1) if m else ''
    rets = re.findall(r'return .*', body)
    print(f'  {fn}: returns =')
    for r in rets:
        print('    ', r.strip()[:100])

print('\n--- KnowledgeBase / Item fields (what a context item carries) ---')
kb = docs['kt-kb.py']
print(kb[:1800])