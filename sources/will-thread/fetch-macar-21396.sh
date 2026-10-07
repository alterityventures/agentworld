#!/bin/bash
# fetch-macar-21396.sh — Run 58: Macar et al. 2603.21396 mechanisms paper.
# Target version per abs page (og:url + HTML link): v5 (10 Jun 2026, 22,204 KB eprint).
# Known-good route from previous runs: LaTeXML HTML render (full text) + PDF + raw abs.
set -u
cd /Users/curtisfox/agentworld/sources/will-thread
echo "== HTML render v5 (LaTeXML) =="
curl -sL --max-time 120 -o macar-21396-html-v5.html https://arxiv.org/html/2603.21396v5
echo "html bytes: $(stat -f %z macar-21396-html-v5.html 2>/dev/null || echo 0)"
echo "== PDF v5 =="
curl -sL --max-time 240 -o 2603.21396-v5.pdf https://arxiv.org/pdf/2603.21396v5
echo "pdf bytes: $(stat -f %z 2603.21396-v5.pdf 2>/dev/null || echo 0)"
echo "== raw abs v5 =="
curl -sL --max-time 60 -o abs-2603.21396-v5.html "https://arxiv.org/abs/2603.21396v5"
echo "abs bytes: $(stat -f %z abs-2603.21396-v5.html 2>/dev/null || echo 0)"
file 2603.21396-v5.pdf macar-21396-html-v5.html