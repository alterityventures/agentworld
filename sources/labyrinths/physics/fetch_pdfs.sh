#!/bin/bash
# Fetch arXiv PDFs for the Ariadne/holography verification + 2 ID checks.
cd "$(dirname "$0")"
for id in 1409.2910 1503.06237; do
  slug=$(echo "$id" | tr '/' '-')
  curl -sL "https://arxiv.org/abs/$id" -o "abs-$slug.html"
  sleep 1
done
for id in hep-th/0603001 0705.0016 1604.00354 1306.0533 1005.3035 gr-qc/9504004 hep-th/9905177 0905.1317; do
  slug=$(echo "$id" | tr '/' '-')
  curl -sL "https://export.arxiv.org/pdf/$id" -o "$slug.pdf"
  sleep 1
done
file abs-1409.2910.html abs-1503.06237.html *.pdf