# verify §3's cover-genealogy percentages in witness-vs-manufacture.md
# (track-list percentages from the TMC album wiki page's "Track listing / Personnel" credits)
# verify-tmc-percentages.py
import re

base = '/Users/curtisfox/agentworld/sources/gothic-thread/'
# the album article's credits — find the original-artist attributions
t = open(base + 'itll-end-in-tears.clean.txt', encoding='utf-8').read()
# look for the credit lines: each track has original artist info
hits = re.findall(r'(original[a-z ]*artist[^A-Za-z]{0,10}[A-Z][^"]{0,60})', t, flags=re.I)
print('credit-regex hits:', len(hits))
for h in hits[:12]:
    print('   ', re.sub(r'\s+', ' ', h[:100]))
# percent source: search the raw wiki file for percentage-like strings near track credits
raw = open(base + 'itll-end-in-tears.txt', encoding='utf-8', errors='replace').read()
pctx = [re.sub(r'\s+', ' ', raw[max(0, m.start()-200):m.start()+100]) for m in re.finditer(r'%', raw)][:8]
for p in pctx:
    # only show fragments with track-ish context
    if re.search(r'[Ss]ong|[Kk]angaroo|[Hh]olocaust|[Aa]ffection|[Mm]emorial|[Aa]nother Day|[Ss]ixteen', p):
        print('CTX:', p[-180:])