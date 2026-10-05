#!/usr/bin/env python3
"""diag: show parsed-4.2.json coefficient key types."""
import json
d = json.load(open('/Users/curtisfox/agentworld/sources/belief-operation/parsed-4.2.json'))
m = d['S2']['Gemma_2_2B_instruct']
print([repr(k) for k in m.keys()][:10])
print(type(list(m.keys())[0]))