#!/usr/bin/env python3
"""Run-75 pre-fire check 1: the committed v6 design surface must be
byte-identical in the fire-form module (docstring + the four constants).
Head = git HEAD's copy; new = the working-tree fire-form."""
import ast

head = open('/Users/curtisfox/.hermes/cache/scratch/v6-head.py').read()
new = open('/Users/curtisfox/agentworld/sources/battery-runner/modal_battery2_v6.py').read()

th, nh = ast.parse(head), ast.parse(new)
md_h = ast.get_docstring(th) or ''
md_n = ast.get_docstring(nh) or ''
ADDENDUM = 'RUN-75 FIRE-FORM ADDENDUM'
print('docstring: head is prefix of new:', md_n.startswith(md_h))
print('addendum appended only:', ADDENDUM in md_n and ADDENDUM not in md_h)
tail = md_n[len(md_h):]
print('tail is the addendum (starts with title):',
      tail.strip().startswith(ADDENDUM))


def grab(src, names):
    tree = ast.parse(src)
    lines = src.splitlines(True)
    seg = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and \
                getattr(node.targets[0], 'id', '') in names:
            seg[node.targets[0].id] = ''.join(
                lines[node.lineno - 1:node.end_lineno])
    return seg


names = {'Q_CONTENT', 'Q_NEGATED', 'Q_FORCED', 'NO_NEITHER'}
gh, gn = grab(head, names), grab(new, names)
print('constants byte-identical:', gh == gn)
for k in names:
    if gh.get(k) != gn.get(k):
        print('DIFF in', k)
        print(' HEAD:', repr(gh.get(k)))
        print(' NEW:', repr(gn.get(k)))