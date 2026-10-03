#!/bin/bash
# Fetch ADH paper + verify remaining IDs: HKLL (Hamilton-Kabat-Strassler-Thorlacius)
# and the HRT JHEP DOI. Public fetches only.
cd "$(dirname "$0")"
curl -sL "https://export.arxiv.org/pdf/1411.7041" -o "1411.7041.pdf"
sleep 1
curl -sL "https://arxiv.org/abs/1411.7041" -o "abs-1411.7041.html"
sleep 1
file 1411.7041.pdf abs-1411.7041.html
grep -o '<title>[^<]*' abs-1411.7041.html