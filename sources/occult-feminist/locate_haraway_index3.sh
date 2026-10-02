#!/bin/bash
# locate_haraway_index3.sh — scan ch.1 pages 17-46 individually, dump full OCR
# text of every page that yields >3 observations (the scan alternates
# image-quality), grep for the string-figure index-thesis line.
PDF=/Users/curtisfox/agentworld/sources/occult-feminist/haraway-staying-with-the-trouble.pdf
OCR=/Users/curtisfox/agentworld/sources/negarestani/ocr_page.swift
mkdir -p /tmp/haraway-ocr
for p in $(seq 17 46); do
  out=$(swift "$OCR" "$PDF" "$p" 2>&1)
  n=$(printf '%s\n' "$out" | grep -c '^\s*\[')
  echo "page $p: $n obs"
  if [ "$n" -gt 3 ]; then
    printf '%s\n' "$out" > /tmp/haraway-ocr/page-$p.txt
    grep -i -E 'matters what stories|which stories tell' /tmp/haraway-ocr/page-$p.txt | head -2
  fi
done