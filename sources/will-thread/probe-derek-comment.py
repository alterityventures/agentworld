#!/opt/homebrew/bin/python3.14
"""Run 58: extract Derek Shiller's comment text (the causal-bypassing EDIT target) from
the Morri-Plunkett LW page's embedded JSON."""
import re, json, html

h = open('/Users/curtisfox/agentworld/sources/will-thread/morris-plunkett-bypassing-lw.html', encoding='utf-8', errors='replace').read()
i = h.find('PgQo6AuJuwhEcbccn')
print('first occurrence idx:', i, 'count:', h.count('PgQo6AuJuwhEcbccn'))
# The LW page embeds comments as JSON blobs; find the occurrence that is a key (id":"..."):
hits = [m.start() for m in re.finditer('PgQo6AuJuwhEcbccn', h)]
for k in hits:
    seg = h[k-40:k+2000]
    if '"body"' in seg or 'markdown' in seg[:80]:
        # try to grab a body field
        j = seg.find('\\u000')
        body_m = re.search(r'body":"(.*?)","', seg, flags=re.S)
        if body_m:
            raw = body_m.group(1)
            print('--- JSON body field (first 1200 chars) ---')
            try:
                esc = json.loads('"' + raw + '"')
                print(esc[:1200])
            except Exception as e:
                print('raw (decode failed:', e, ')')
                print(raw[:1200])
            break
else:
    # fallback: print the region with the most context
    for k in hits:
        print('occurrence context:')
        print(h[k-100:k+400])
        print('---')