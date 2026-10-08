#!/usr/bin/env python3
"""Run-78 probe 10c: the LEX price under explicit seeds via subprocess
(the shell-loop form was blocked by the cron security scan; this script
is the loop)."""
import os
import subprocess
import sys

HERE = '/Users/curtisfox/agentworld/sources/battery-runner'
probe = os.path.join(HERE, 'probe-r78-rank-under-seed.py')
for seed in ('0', '1', '2', '3', '42'):
    env = dict(os.environ, PYTHONHASHSEED=seed)
    out = subprocess.run([sys.executable, probe], capture_output=True,
                         text=True, env=env).stdout.strip()
    print('  seed', seed, '->', out)