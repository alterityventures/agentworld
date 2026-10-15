"""pin-r132-facts.py — RUN 132: pin this run's OWN facts (the r131
pattern): the sweep-33 record numbers + the release-pin legs + the
claims shas, byte-pinned at the run's own landing moment."""
import json
import os

OUT = '/Users/curtisfox/agentworld/sources/battery-runner/r132-pins.json'

rec = json.load(open('/Users/curtisfox/agentworld/sources/battery-runner/'
                     'results/r130-watch-sweep33.json'))
headline = json.load(open('/Users/curtisfox/agentworld/sources/'
                          'battery-runner/results/r130-headline.json'))
watch = json.load(open('/Users/curtisfox/agentworld/sources/'
                       'harness-probe/sweep-2026-10/'
                       'citation-watches-r132.json'))
rel = json.load(open('/Users/curtisfox/agentworld/sources/'
                     'harness-probe/sweep-2026-10/'
                     'lu-assistant-axis-release-r132.json'))
shas = json.load(open('/Users/curtisfox/.hermes/cache/scratch/'
                      'r132-shas.json'))

out = {
 'run': 132,
 'sweep33': {
   'org': {k: rec['org'][k] for k in ('pages', 'unique', 'n_new', 'n_gone')},
   'census': rec['fetch_census'],
   'law_fit_exact_n': rec['law_fit_exact_n'],
   'epoch_chain_equal': rec['epoch_chain_equal'],
   'tokenhead_certificate_holds': rec['tokenhead_certificate_holds'],
   'naming_verdict': rec['naming_era_live']['verdict'],
   'hole_rider': {k: rec['hole_block_census_rider'][k]
                  for k in ('rows_with_holes', 'singleton', 'multi_block',
                            'head_blocked_n', 'tail_blocked_n')},
   'd25': 'ok' if rec['d25_probe']['search_count'] == 25 else 'DRIFT',
   'd1': (rec['d1_closure']['search_count'], rec['d1_closure']['pred_law']),
   'chains': 'TWENTY-ONE (r106..r129)'},
 'watches': {k: watch[k] for k in ('persona_bayes_blogpost_api',
                                   'persona_bayes_blogpost_html',
                                   'latent_compaction', 'asving_n_public',
                                   'companion_tree_watch', 'self_models',
                                   'fetches')},
 'release_pin': {
   'repo': rel['repo_meta']['full_name'],
   'created': rel['repo_meta']['created_at'],
   'pushed': rel['repo_meta']['pushed_at'],
   'stars': rel['repo_meta']['stars'],
   'tree_n': rel['tree_watch']['n_entries'],
   'readme_bytes': rel['readme']['bytes']},
 'claims_shas': shas,
 'design_append_note': ('the DESIGN.md append verified live: 102783 -> '
                        '106314 bytes, [P-B11a] count==1, [P-B11] '
                        'count==1 strict, tail frozen; the disclosed '
                        'repair: the provenance-line "priority" typo '
                        '(caught by lint I8, repaired pre-commit); '
                        'post-repair sha 0fe797545a66')}
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps(out, indent=1)[:1200])
print('... pinned to', OUT)