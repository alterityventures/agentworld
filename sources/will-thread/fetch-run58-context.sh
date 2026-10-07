#!/bin/bash
# fetch-run58-context.sh — the confound-landscape context pins + Rivera v1 for the delta.
set -u
cd /Users/curtisfox/agentworld/sources/will-thread
echo "== Morris-Plunkett causal bypassing (LessWrong) =="
curl -sL --max-time 60 -o morris-plunkett-causal-bypassing.html "https://www.lesswrong.com/posts/kfgmHvxcTbav9gnxe/introspection-or-confusion" 2>/dev/null; true
curl -sL --max-time 60 -o godet-introspection-or-confusion.html "https://www.greaterwrong.com/posts/kfgmHvxcTbav9gnxe/introspection-or-confusion"
echo "godet-a bytes: $(stat -f %z godet-introspection-or-confusion.html 2>/dev/null || echo 0)"
echo "== Godet-b / Morris-Plunkett: search links from the Godet-a page + arXiv listing =="
curl -sL --max-time 60 -o abs-2602.20031.html "https://arxiv.org/abs/2602.20031"
echo "pearson-vogel abs bytes: $(stat -f %z abs-2602.20031.html 2>/dev/null || echo 0)"
curl -sL --max-time 60 -o abs-2511.21399-v1.html "https://arxiv.org/abs/2511.21399v1"
echo "rivera v1 abs bytes: $(stat -f %z abs-2511.21399-v1.html 2>/dev/null || echo 0)"
grep -o '<title>[^<]*</title>' abs-2602.20031.html abs-2511.21399-v1.html