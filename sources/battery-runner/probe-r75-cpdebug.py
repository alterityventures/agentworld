#!/usr/bin/env python3
"""Debug leg: where does 'content_picked' survive in v6's EXEC code?"""
import ast

src = open('/Users/curtisfox/agentworld/sources/battery-runner/modal_battery2_v6.py').read()
tree = ast.parse(src)
md = ast.get_docstring(tree) or ''
stripped = src.replace(md, '')

# any Name/Attribute nodes in the WHOLE tree whose identifier is content_picked?
hits = []
for node in ast.walk(tree):
    if isinstance(node, ast.Attribute) and node.attr == 'content_picked':
        hits.append(('attr', node.lineno))
    if isinstance(node, ast.Constant) and isinstance(node.value, str) \
            and 'content_picked' in node.value:
        hits.append(('str-const', node.lineno, node.value[:70]))
print('AST hits (attr or string-constant):', hits)

# where in stripped text?
import re
for m in re.finditer('content_picked', stripped):
    line_no = stripped[:m.start()].count('\n') + 1
    line = stripped.splitlines()[line_no - 1]
    print(f'stripped line {line_no}: {line.strip()[:90]}')
print('docstring was', len(md), 'chars; stripped', len(stripped))