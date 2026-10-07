#!/opt/homebrew/bin/python3.14
"""Run 58: repair the watch-append junction — strip stray leading '|' from L4126..end
(the patch strings inherited the read-tool's line-number pipe prefix)."""
P = '/Users/curtisfox/agentworld/sources/harness-probe/PROTOCOL-CLASS-WATCH-01.md'
with open(P, encoding='utf-8') as f:
    lines = f.read().split('\n')
n_fixed = 0
for i in range(4125, len(lines)):          # 0-based; L4126 = index 4125
    if lines[i].startswith('|'):
        lines[i] = lines[i][1:]
        n_fixed += 1
out = '\n'.join(lines)
with open(P, 'w', encoding='utf-8') as f:
    f.write(out)
print(f'fixed {n_fixed} lines')
# verify: re-check tail + anchor
lines2 = out.split('\n')
print('total lines:', len(lines2))
print('anchor L4126:', repr(lines2[4125][:70]))
print('first append block line:', repr(lines2[4127][:50]))
print('tail:', repr(lines2[-1][:70]))
stray = sum(1 for l in lines2[4125:] if l.startswith('|'))
print('remaining stray pipes:', stray)