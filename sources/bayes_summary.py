#!/usr/bin/env python3
"""Summarize the Phenomenai Bayes consensus: top/bottom terms by score."""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(BASE, 'antikythera-lexicon-main/docs/api/v1/bayes-scores.json')))
terms = data['terms']
print(f"total terms scored: {len(terms)}")
print(f"grand mean: {data['global_stats']['grand_mean']}")
print(f"rater biases: {data['rater_biases']}")
print()
srt = sorted(terms, key=lambda t: t['shrunk_estimate'], reverse=True)
print('TOP 12 (highest cross-model recognition):')
for t in srt[:12]:
    print(f"  {t['shrunk_estimate']:.2f}  agree={t['agreement']:.2f}  n={t['n_ratings']:3d}  {t['name']}")
print()
print('BOTTOM 12 (lowest recognition):')
for t in srt[-12:]:
    print(f"  {t['shrunk_estimate']:.2f}  agree={t['agreement']:.2f}  n={t['n_ratings']:3d}  {t['name']}")