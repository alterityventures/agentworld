#!/opt/homebrew/bin/python3.14
"""Run 58: diagnose the watch-append junction — leading-pipe contamination + duplicate anchor."""
P = '/Users/curtisfox/agentworld/sources/harness-probe/PROTOCOL-CLASS-WATCH-01.md'
lines = open(P, encoding='utf-8').read().split('\n')
print('total lines:', len(lines))
# occurrences of the anchor phrase
hits = [i for i, l in enumerate(lines) if 'Watch the HOT-3 repo' in l]
print('anchor phrase line idx (0-based):', hits)
for i in hits:
    print(f'  L{i+1}: {repr(lines[i][:70])}')
# count lines starting with a stray pipe in the tail region (4000+)
stray = [(i+1, lines[i][:60]) for i in range(4000, len(lines)) if lines[i].startswith('|')]
print('stray-pipe lines (4000+):', len(stray))
for i, prev in stray[:8]:
    print(f'  L{i}: {repr(prev)}')
print('tail 6 lines:')
for i in range(len(lines)-6, len(lines)):
    print(f'  L{i+1}: {repr(lines[i][:80])}')