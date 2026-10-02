#!/bin/bash
# locate_haraway_index.sh — OCR candidate pages of the Haraway scan,
# print the observation count for each, and grep for the index-thesis line.
PDF=/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.pdf
OCR=/Users/curtisfox/agentworld/sources/negarestani/ocr_page.swift
for p in 22 23 24 25 28 29 32 33 36 37; do
  out=$(swift "$OCR" "$PDF" "$p" 2>&1)
  n=$(printf '%s\n' "$out" | grep -c '^\s*\[')
  echo "page $p: $n observations"
  printf '%s\n' "$out" | grep -i -E 'matters what stories|string figure|which stories tell' | head -2
done