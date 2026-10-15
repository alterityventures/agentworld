"""pin-r131-facts.py — RUN 131: pin this run's OWN facts (the r129
pattern): the D91 registration text (for the NOTES entry's registration
line) + the phantom-rerun verdicts, byte-pinned at the run's own
authoring moment."""
import json
import os

OUT = '/Users/curtisfox/agentworld/sources/battery-runner/r131-pins.json'

rec = json.load(open('/Users/curtisfox/agentworld/sources/battery-runner/'
                     'results/r129-watch-sweep32.json'))
headline = json.load(open('/Users/curtisfox/agentworld/sources/'
                          'battery-runner/results/r129-headline.json'))
watch = json.load(open('/Users/curtisfox/agentworld/sources/harness-probe/'
                       'sweep-2026-10/citation-watches-r131.json'))
phantom = json.load(open('/Users/curtisfox/.hermes/cache/scratch/'
                         'r131-phantom-rederive.json'))
shas = json.load(open('/Users/curtisfox/.hermes/cache/scratch/'
                      'r131-shas.json'))

out = {
 'run': 131,
 'sweep32': {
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
   'd1': (rec['d1_closure']['search_count'], rec['d1_closure']['pred_law'])},
 'watches': {k: watch[k] for k in ('persona_bayes_blogpost_api',
                                   'persona_bayes_blogpost_html',
                                   'latent_compaction', 'asving_n_public',
                                   'companion_tree_watch', 'self_models',
                                   'fetches')},
 'phantom_rederive_verdicts': {
   k: v for k, v in phantom.items()
   if k.startswith(('v1_no', 'v2_head', 'v3_', 'v4_', 'v5_no',
                    'ALL_PHANTOM'))},
 'claims_shas': shas,
 'pb11_block_sha_note': ('the DESIGN.md append verified live: 98260 -> '
                         '102783 bytes, [P-B11] count==1, tail frozen; '
                         'append printed sha a15c76b9dd9d')}
json.dump(out, open(OUT, 'w'), indent=1)
print(json.dumps(out, indent=1)[:1200])
print('... pinned to', OUT)