#!/usr/bin/env python3
"""RUN 58: strip the 2603.21396 v5 LaTeXML render to clean text.
Mirrors strip-steinyalon.py; output macar-21396-clean.txt."""
import re
import html as htmllib

SRC = '/Users/curtisfox/agentworld/sources/will-thread/macar-21396-html-v5.html'
DST = '/Users/curtisfox/agentworld/sources/will-thread/macar-21396-clean.txt'

with open(SRC, encoding='utf-8') as f:
    h = f.read()

h = re.sub(r'<script[^>]*>.*?</script>', ' ', h, flags=re.S)
h = re.sub(r'<style[^>]*>.*?</style>', ' ', h, flags=re.S)
h = re.sub(r'<noscript[^>]*>.*?</noscript>', ' ', h, flags=re.S)
h = re.sub(r'<nav[^>]*>.*?</nav>', ' ', h, flags=re.S)
h = re.sub(r'<h([2-6])[^>]*>', lambda m: f'\n\n##H{m.group(1)}## ', h)
h = re.sub(r'</h[2-6]>', '\n', h)
h = re.sub(r'<p[^>]*class="ltx_p"[^>]*>', '\n', h)
h = re.sub(r'<p[^>]*>', '\n', h)
h = re.sub(r'</p>', '\n', h)
h = re.sub(r'<li[^>]*>', '\n- ', h)
h = re.sub(r'</t[dh]>', ' | ', h)
h = re.sub(r'</tr>', '\n', h)
h = re.sub(r'<figcaption[^>]*>', '\n[FIGCAPTION] ', h)
h = re.sub(r'<br[^>]*/?>', '\n', h)
h = re.sub(r'<[^>]+>', '', h)
h = htmllib.unescape(h)
lines = [re.sub(r'[ \t]+', ' ', ln).strip() for ln in h.split('\n')]
out = '\n'.join(lines)
out = re.sub(r'\n{3,}', '\n\n', out)
with open(DST, 'w', encoding='utf-8') as f:
    f.write(out)
print(f"chars={len(out)} lines={out.count(chr(10))+1}")