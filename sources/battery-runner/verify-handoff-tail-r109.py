#!/usr/bin/env python3
"""verify-handoff-tail-r109.py — the D66-discipline leg: the legacy
tail (everything from r108's heading down, in the CURRENT state)
must byte-equal the committed HEAD version's same region (HEAD = the
pre-run commit — my stage hasn't landed yet). The prepend's prefix
region (my block) is EXPECTED to differ; only the tail is pinned."""
import hashlib
import os
import subprocess

ROOT = "/Users/curtisfox/agentworld"
head = subprocess.run(
    ["git", "show", "HEAD:HANDOFF.md"], capture_output=True,
    cwd=ROOT).stdout.decode("utf-8")
live = open(os.path.join(ROOT, "HANDOFF.md"),
            "r", encoding="utf-8").read()

HD = "# 2026-10-14, research cron run 108 (~14:4x"
i_head_live = live.find(HD)
i_head_head = head.find(HD)
assert i_head_head != -1 and i_head_live != -1
tail_live = live[i_head_live:]
tail_head = head[i_head_head:]
ok = tail_live == tail_head
print("legacy tail byte-equal vs HEAD:", ok)
print("tail sha live:", hashlib.sha256(tail_live.encode()).hexdigest()[:12],
      "| head:", hashlib.sha256(tail_head.encode()).hexdigest()[:12])
print("prefix live len:", i_head_live, "| head len:", i_head_head)
print("VERDICT:", "TAIL GREEN" if ok else "TAIL DAMAGED - STOP")