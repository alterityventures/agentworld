#!/opt/homebrew/bin/python3.14
"""Run 58: read the C.3 Results paragraph verbatim (the fifth dataset's fate) + Figure-21 legend."""
h = open('/Users/curtisfox/agentworld/sources/will-thread/macar-21396-clean.txt', encoding='utf-8', errors='replace').read()
t = h.lower()
for key in ['results. across all models']:
    i = t.find(key)
    print(h[i:i+1500])