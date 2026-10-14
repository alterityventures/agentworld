"""check-sweep19-record-r116.py — the sweep-19 post-fire record checker
(the r115 form): verifies the committed r116 record's own arithmetic
set-equal vs ALL SEVEN chains by re-reading the committed records.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

with open(os.path.join(R, 'r116-watch-sweep19.json')) as f:
    full = json.load(f)

chains = ['r106-watch-sweep12.json', 'r107-watch-sweep13.json',
          'r109-watch-sweep14.json', 'r110-watch-sweep15.json',
          'r112-watch-sweep16.json', 'r113-watch-sweep17.json',
          'r115-watch-sweep18.json']

# tokenhead: each chain's captured_ids_full for the three tokens
thd_tokens = ['unusedllama', 'unusedqwen', 'unusedllama3370b']
results = {}
for tok in thd_tokens:
    live = full['tokenhead_direct'][tok]['captured_ids_full']
    eqs = {}
    for c in chains:
        with open(os.path.join(R, c)) as f:
            prev = json.load(f)
        key = ('tokenhead_direct')
        prev_captures = prev[key][tok]['captured_ids_full']
        eqs[c] = (live == prev_captures)
    results[f'tokenhead_{tok}'] = eqs

# 2_epoch chain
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
results['2_epoch'] = {c: eqs_c for c, eqs_c in epoch_eqs.items()}
results['2_epoch_prior_counts'] = epoch_counts
results['2_epoch_live_count'] = len(live_epoch)

ok = all(all(v.values()) for k, v in results.items() if isinstance(v, dict) and k != '2_epoch_prior_counts' and k != '2_epoch_live_count')
print(json.dumps(results, indent=1))
print("\nPOST-FIRE RECORD CHECK:", "GREEN" if ok else "RED")