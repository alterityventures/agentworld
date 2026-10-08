"""fence-wo-07334.py — cron run 66: author-level fence check for
Kabra/Venhoff/Schroeder de Witt (Weight Oracles) against the campaign's
on-disk cluster author sets (abs pages' citation_author tags), + Draguns
2406.02619 abs fetch to confirm the self-citation edge (Schroeder de Witt
co-authorship with the paper's motivating threat-model source).
"""
import io, re, urllib.request, glob, json

D = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/'
HDRS = {'User-Agent': 'research-fetch/0.1 (agentworld campaign)'}

WO_AUTHORS = {'Kabra', 'Venhoff', 'Schroeder de Witt'}

# 1. harvest citation_author tags from every on-disk abs page
cluster = {}
for f in sorted(glob.glob(D + 'abs-*.html')) + ['wo-07334-html.html']:
    raw = io.open(f, encoding='utf-8', errors='replace').read()
    tags = re.findall(r'name="citation_author" content="([^"]+)"', raw)
    if tags:
        cluster[f.split('/')[-1]] = tags

def surnames(tags):
    out = set()
    for a in tags:
        ln = a.split(',')[-1].strip().split()[-1] if ',' in a else a.split()[-1]
        out.add(ln)
    return out

# campaign-cluster author lists (the campaign's read-paper clusters, from pins)
CAMPAIGN = {
    'Transluce/MIT': {'Pan', 'Chen', 'Steinhardt', 'Li', 'Guo', 'Huang',
                      'Choi', 'Johnson', 'Schwettmann', 'Andreas'},
    'audit-games': {'Karvonen', 'Chua', 'Dumas', 'Fraser-Taliente',
                    'Kantamneni', 'Minder', 'Ong', 'Sharma', 'Wen', 'Evans',
                    'Marks', 'Cywinski', 'Conmy', 'Nanda'},
    'Northeastern': {'Li', 'Plunkett', 'Morris', 'Reddy', 'Morales'},
    'UT-JHU': {'Song', 'Lederman', 'Mahowald', 'Hu'},
    'BNU': {'Zhang', 'Yuan'},
    'UIUC/Constellation': {'Zeng', 'Assis', 'Wang'},
    'Northeastern-Plunkett-earlier': {'Plunkett', 'Ferrando', 'Chaudhary'},
}
ALL_CLUSTER = set().union(*CAMPAIGN.values())

wo_surnames = {'Kabra', 'Venhoff', 'Schroeder'}
print('== WO authors vs campaign surname sets ==')
for a in WO_AUTHORS:
    print(f'  {a:20s} in-campaign={a in ALL_CLUSTER or a in ALL_CLUSTER}')

# which on-disk abs pages carry any WO author (co-authorship edges)
print('== on-disk abs pages sharing a WO author (co-authorship edges) ==')
for f, tags in sorted(cluster.items()):
    sn = surnames(tags)
    hit = sn & {'Kabra', 'Venhoff', 'Schroeder'}
    if hit:
        print(f'  {f}: {sorted(hit)} in {tags}')
        print(f'     cluster names: {sorted(tags)}')

# 2. Draguns 2406.02619 abs fetch (the self-citation edge, live confirm)
print('== Draguns 2406.02619 abs (live) ==')
try:
    req = urllib.request.Request('http://export.arxiv.org/api/query?id_list=2406.02619',
                                 headers=HDRS)
    with urllib.request.urlopen(req, timeout=45) as r:
        xml = r.read().decode('utf-8', errors='replace')
    auth = re.findall(r'<name>([^<]+)</name>', xml)
    title = re.search(r'<title>([^<]+)</title>', xml)
    upd = re.findall(r'<updated>([^<]+)</updated>', xml)
    print('  title:', title.group(1) if title else '?')
    print('  authors:', auth)
    print('  updated(tag2=published v1 / last):', upd[:2])
    sdw = any('Schroeder' in a for a in auth)
    print('  Schroeder de Witt on Draguns:', sdw)
    json.dump({'fetched': 'run-66', 'authors': auth, 'updated': upd},
              open(D + 'draguns-2406.02619-absmeta.json', 'w'), indent=1)
except Exception as e:
    print('  FETCH FAILED:', e)