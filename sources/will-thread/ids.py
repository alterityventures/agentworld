import json
d = json.load(open('/Users/curtisfox/agentworld/sources/will-thread/gutendex-corr.json'))
for b in d['results']:
    print(b['id'], '|', b['title'])