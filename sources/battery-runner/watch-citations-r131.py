"""watch-citations-r131.py — RUN 131: the citation-watch pass (the
r130 form; declared fetches, every capture persisted).

Legs:
1. persona-bayes-blogpost: API + HTML routes (falsifier: resolves).
2. THUNLP/latent-compaction: forks + pushed_at byte-watched.
3. asving repo census: n_public, has persona-bayes?, new repos?
4. the companion code-tree watch: asving.github.io tree sha at
   blog/format-gated-behaviors/experiments (byte-pinned r130) — the
   companion-release leg's registered watch face (the ROOT paper's
   own code lives in asving/Learning-to-be-an-agent; the r130 read
   covered the blog pipeline).
5. Self-models pushed_at (predecessor-instance repo).
6. Lu 2601.10387 (the promoted full-render, twice budget-gated).

Fetch log carries (leg, url, status/shape). NO other capture this run;
the Lu render is OUT OF FENCES (content-read) and is EXPLICITLY
DECLINED this run if the pass is short — the watch is the cheap leg.
"""
import json
import urllib.request
import urllib.error
import datetime

OUT = ('/Users/curtisfox/agentworld/sources/harness-probe/'
       'sweep-2026-10/citation-watches-r131.json')
flog = []


def get(url):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'agentworld-research-watch/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            flog.append({'url': url, 'status': r.status,
                         'bytes': len(body),
                         'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
            return r.status, body
    except urllib.error.HTTPError as e:
        flog.append({'url': url, 'status': e.code, 'bytes': 0,
                     'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
        return e.code, b''
    except Exception as e:
        flog.append({'url': url, 'status': 'ERR', 'err': repr(e)[:120],
                     'ts': datetime.datetime.utcnow().isoformat() + 'Z'})
        return None, b''


out = {'run': 131, 'fetch_log': flog}

# 1. persona-bayes-blogpost (both routes)
s1, _ = get('https://api.github.com/repos/asving/persona-bayes-blogpost')
out['persona_bayes_blogpost_api'] = {'status': s1}
s2, _ = get('https://github.com/asving/persona-bayes-blogpost')
out['persona_bayes_blogpost_html'] = {'status': s2}

# 2. latent-compaction
s3, b3 = get('https://api.github.com/repos/THUNLP/latent-compaction')
if s3 == 200:
    d3 = json.loads(b3)
    out['latent_compaction'] = {
        'forks_count': d3['forks_count'],
        'pushed_at': d3['pushed_at'],
        'stars': d3['stargazers_count']}
else:
    out['latent_compaction'] = {'status': s3}
s3b, b3b = get('https://api.github.com/repos/THUNLP/latent-compaction/forks')
out['latent_compaction_forks_list'] = (
    [f['full_name'] for f in json.loads(b3b)] if s3b == 200 else [])

# 3. asving census
s4, b4 = get('https://api.github.com/users/asving/repos?per_page=100')
repos = json.loads(b4) if s4 == 200 else []
out['asving_repos'] = [{'name': r['name'], 'pushed_at': r['pushed_at'],
                        'created_at': r['created_at']}
                       for r in sorted(repos,
                                       key=lambda x: x['pushed_at'],
                                       reverse=True)]
out['asving_n_public'] = len(repos)
out['has_persona_bayes'] = any(r['name'] == 'persona-bayes-blogpost'
                               for r in repos)
out['companion_code_repo'] = next(
    ({'name': r['name'], 'pushed_at': r['pushed_at']}
     for r in repos if r['name'] == 'Learning-to-be-an-agent'), None)

# 4. the companion blog-tree sha (the r130-pinned byte watch)
s5, b5 = get('https://api.github.com/repos/asving/asving.github.io/'
             'contents/blog/format-gated-behaviors/experiments?ref=main')
out['companion_tree_watch'] = {
    'status': s5,
    'tree_sha': (json.loads(b5)[0].get('sha')
                 if s5 == 200 and json.loads(b5) else None),
    'n_entries': (len(json.loads(b5)) if s5 == 200 else 0)}

# 5. Self-models
s6, b6 = get('https://api.github.com/repos/asving/Self-models')
if s6 == 200:
    d6 = json.loads(b6)
    out['self_models'] = {'pushed_at': d6['pushed_at'],
                          'default_branch': d6['default_branch']}
else:
    out['self_models'] = {'status': s6}

# 6. Lu 2601.10387 abs-page check (the twice-gated render NOT taken;
# only the abs exists-check rides)
s7, b7 = get('https://arxiv.org/abs/2601.10387')
out['lu_2601_10387_abs'] = {'status': s7,
                            'note': ('render DECLINED this run '
                                     '(content-read out of the declared '
                                     'fence; the watch leg only)')}

out['fetches'] = len(flog)
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'fetch_log'},
                 indent=1))
print('fetches:', out['fetches'])