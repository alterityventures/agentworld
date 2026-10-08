#!/usr/bin/env python3
"""Run-71: show the full dataset card JSON (prop0) — any author/links?"""
import json

with open("/Users/curtisfox/.hermes/cache/scratch/hf-4omini-card-r71.json") as fh:
    r = json.load(fh)
print(json.dumps(r, indent=1))