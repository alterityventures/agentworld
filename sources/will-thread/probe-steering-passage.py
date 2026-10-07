#!/opt/homebrew/bin/python3.14
"""Steering-passage context probe in the unspaced streams (run 57)."""
p = '/Users/curtisfox/agentworld/sources/will-thread/steinyalon-02467-raw-streams-unspaced.txt'
u = open(p, encoding='latin-1').read()
i = u.find('successratesreach')
if i == -1:
    print('anchor missing')
else:
    print('FOUND at', i)
    print(u[i-50:i+700])
# also probe the steering paragraph's Gemma/Llama rate tokens
for tok in ('0.854', '85.4', '.852', '.853', '.854', '.855', '.856', '0.667', '667', '852'):
    print(f'"{tok}" count:', u.count(tok))