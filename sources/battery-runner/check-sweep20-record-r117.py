"""check-sweep20-record-r117.py — the sweep-20 post-fire record checker
(the r116 form, grown to EIGHT chains): verifies the committed r117
record's own arithmetic set-equal vs ALL EIGHT chains by re-reading the
committed records (the chain: r106+r107+r109+r110+r112+r113+r115+r116).

NOTE (the w9 disclosure, benign, inherited): the top-level
epoch_set_equal_vs_* keys stop at r113 in the r115/r116/r117 record form
(the r115+ members ride inside epoch_chain_equal only). This checker
re-derives the r115/r116 epoch set-equality ITSELF from the committed
captures, so the aggregate is independently verified either way.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

with open(os.path.join(R, 'r117-watch-sweep20.json')) as f:
    full = json.load(f)

chains = ['r106-watch-sweep12.json', 'r107-watch-sweep13.json',
          'r109-watch-sweep14.json', 'r110-watch-sweep15.json',
          'r112-watch-sweep16.json', 'r113-watch-sweep17.json',
          'r115-watch-sweep18.json', 'r116-watch-sweep19.json']

# tokenhead: each chain's captured_ids_full for the three tokens
thd_tokens = ['unusedllama', 'unusedqwen', 'unusedllama3370b']
results = {}
for tok in thd_tokens:
    live = full['tokenhead_direct'][tok]['captured_ids_full']
    eqs = {}
    for c in chains:
        with open(os.path.join(R, c)) as f:
            prev = json.load(f)
        prev_captures = prev['tokenhead_direct'][tok]['captured_ids_full']
        eqs[c] = (live == prev_captures)
    results[f'tokenhead_{tok}'] = eqs

# 2_epoch chain (the per-record register key differs by era)
live_epoch = full['sweep15_certificate_legs']['2_epoch']['captured_ids_full']
epoch_eqs = {}
epoch_counts = {}
for c in chains:
    with open(os.path.join(R, c)) as f:
        prev = json.load(f)
    if 'sweep15_certificate_legs' in prev:
        prev_epoch = prev['sweep15_certificate_legs']['2_epoch']['captured_ids_full']
    elif 'sweep14_certificate_legs' in prev:
        prev_epoch = prev['sweep14_certificate_legs']['2_epoch']['captured_ids_full']
    elif 'sweep13_new_legs' in prev:
        prev_epoch = prev['sweep13_new_legs']['2_epoch']['captured_ids_full']
    else:
        prev_epoch = prev['sweep12_discriminator']['2_epoch']['captured_ids_full']
    epoch_eqs[c] = (live_epoch == prev_epoch)
    epoch_counts[c] = len(prev_epoch)
results['2_epoch'] = dict(epoch_eqs)
results['2_epoch_prior_counts'] = epoch_counts
results['2_epoch_live_count'] = len(live_epoch)

ok = all(all(v.values()) for k, v in results.items()
         if isinstance(v, dict) and k != '2_epoch_prior_counts'
         and k != '2_epoch_live_count')
counts_consistent = len(set(epoch_counts.values())) == 1 and \
    list(epoch_counts.values())[0] == len(live_epoch)
assert ok, f"chain set-equality RED: {results}"
assert counts_consistent, f"epoch counts inconsistent: {epoch_counts}"
print(json.dumps(results, indent=1))
print("RECORD CHECKER GREEN — 8/8 tokenhead chains x3 + 8/8 epoch chains,"
      f" 2_epoch count {len(live_epoch)} stable across all EIGHT records")