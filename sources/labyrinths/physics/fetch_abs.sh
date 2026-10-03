#!/bin/bash
# Fetch arXiv abstract pages for the Ariadne/holography verification.
# Public web fetches only.
cd "$(dirname "$0")"
for id in 1306.0533 1005.3035 gr-qc/9504004 hep-th/9905177 0905.1317 1604.00354 0705.0016 hep-th/0603001; do
  slug=$(echo "$id" | tr '/' '-')
  curl -sL "https://arxiv.org/abs/$id" -o "abs-$slug.html"
  sleep 1
done
for f in abs-*.html; do
  echo "== $f: $(grep -o '<title>[^<]*' "$f" | head -1)"
done