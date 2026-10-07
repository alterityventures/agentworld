#!/opt/homebrew/bin/python3.14
"""Run 58: probe Macar repo metadata."""
import json
d = json.load(open('/Users/curtisfox/agentworld/sources/will-thread/macar-repo-api.json'))
print('created:', d.get('created_at'), '| pushed:', d.get('pushed_at'), '| size KB:', d.get('size'))
print('desc:', (d.get('description') or '')[:150])