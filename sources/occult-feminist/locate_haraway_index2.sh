#!/bin/bash
# locate_haraway_index2.sh — find which PDF pages contain ANY OCR-able text.
# The scan pattern is irregular (some pages 0 observations). Scan the whole
# ch.1 window 16-75 at 1-page granularity, report observation counts, and
# grep every page for the index-thesis key phrases.
PDF=/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.pdf
OCR=/Users/curtisfox/agentworld/sources/negarestani/ocr_page.swift
for p in $(seq 16 75); do
  out=$(swift "$OCR" "$PDF" "$p" 2>&1)
  n=$(printf '%s\n' "$out" | grep -c '^\s*\[')
  if [ "$n" -gt 3 ]; then
    echo "page $p: $n observations"
    printf '%s\n' "$out" | grep -i -E 'matters what stories|which stories tell|string figures' | head -3
  fi
done