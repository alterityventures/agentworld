#!/bin/bash
# fetch-rivera-21399.sh — Run 58 second read: Rivera & Africa 2511.21399 (v3 current per abs page).
# Also: abs pins for Godet 2025a/introspection-or-confusion, Morris-Plunkett causal bypassing,
# Pearson-Vogel 2026, Wang 2025 bias-vector — locate via arXiv listing search from their titles.
set -u
cd /Users/curtisfox/agentworld/sources/will-thread
echo "== Rivera v3 HTML render =="
curl -sL --max-time 120 -o rivera-21399-html-v3.html https://arxiv.org/html/2511.21399v3
echo "html bytes: $(stat -f %z rivera-21399-html-v3.html 2>/dev/null || echo 0)"
echo "== Rivera v3 PDF =="
curl -sL --max-time 120 -o 2511.21399-v3.pdf https://arxiv.org/pdf/2511.21399v3
echo "pdf bytes: $(stat -f %z 2511.21399-v3.pdf 2>/dev/null || echo 0)"
file 2511.21399-v3.pdf rivera-21399-html-v3.html