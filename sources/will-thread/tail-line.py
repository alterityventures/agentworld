#!/opt/homebrew/bin/python3.14
"""tail-line.py — print the tail chars of line 51 of SOURCES-MASTER.md (the will-thread line)."""
t = open('/Users/curtisfox/agentworld/SOURCES-MASTER.md', encoding='utf-8', errors='replace').read()
ln = t.split('\n')[50]
print('LEN:', len(ln))
print('TAIL:', ln[-600:])