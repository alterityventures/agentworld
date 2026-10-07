#!/bin/bash
# fetch-macar-versions.sh — abs pages for the version-delta record (v1 + latest listed).
set -u
cd /Users/curtisfox/agentworld/sources/will-thread
curl -sL --max-time 60 -o abs-2603.21396-v1.html "https://arxiv.org/abs/2603.21396v1"
curl -sL --max-time 60 -o abs-2603.21396-v5.html "https://arxiv.org/abs/2603.21396v5"
for f in abs-2603.21396-v1.html abs-2603.21396-v5.html; do
  echo "== $f =="
  grep -o '<title>[^<]*</title>' "$f"
  grep -o 'arXiv:2603.21396v[0-9]* \[[^]]*\] [0-9]* [A-Za-z]* [0-9]*' "$f" | head -2
  # submission history block
  grep -A2 'Submission history' "$f" | head -3
done