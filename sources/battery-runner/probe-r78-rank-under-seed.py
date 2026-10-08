#!/usr/bin/env python3
"""Run-78 probe 10b: the LEX price under an explicit seed (subprocess
body for probe-r78-rank-stability.py's seed sweep)."""
import importlib.util
import os

HERE = '/Users/curtisfox/agentworld/sources/battery-runner'
spec = importlib.util.spec_from_file_location(
    'cp', os.path.join(HERE, 'claims-producers.py'))
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)
r = cp.run_partition_audit(results='battery-exec-2-stage2-p6-v4-results.json')
print('rank', r['LEX']['rank'], 'perm_p', r['LEX']['perm_p'])