#!/usr/bin/env python3
"""RUN 57: strip the 2602.02467 LaTeXML render to clean text.
Keeps section structure markers; drops scripts/styles/nav junk."""
import re
import html as htmllib

SRC = '/Users/curtisfox/agentworld/sources/will-thread/2602.02467-html.html'
DST = '/Users/curtisfox/agentworld/sources/will-thread/steinyalon-02467-clean.txt'

with open(SRC, encoding='utf-8') as f:
    h = f.read()

# drop script/style/noscript
h = re.sub(r'<script[^>]*>.*?</script>', ' ', h, flags=re.S)
h = re.sub(r'<style[^>]*>.*?</style>', ' ', h, flags=re.S)
h = re.sub(r'<noscript[^>]*>.*?</noscript>', ' ', h, flags=re.S)
# drop the ltx_page_nav/pagination scaffolding
h = re.sub(r'<nav[^>]*>.*?</nav>', ' ', h, flags=re.S)
# keep section headers readable: mark h2-h6
h = re.sub(r'<h([2-6])[^>]*>', lambda m: f'\n\n##H{m.group(1)}## ', h)
h = re.sub(r'</h[2-6]>', '\n', h)
# paragraph breaks
h = re.sub(r'<p[^>]*class="ltx_p"[^>]*>', '\n', h)
h = re.sub(r'<p[^>]*>', '\n', h)
h = re.sub(r'</p>', '\n', h)
# list items
h = re.sub(r'<li[^>]*>', '\n- ', h)
# table cells -> pipes
h = re.sub(r'</t[dh]>', ' | ', h)
h = re.sub(r'</tr>', '\n', h)
# figure captions
h = re.sub(r'<figcaption[^>]*>', '\n[FIGCAPTION] ', h)
# line breaks
h = re.sub(r'<br[^>]*/?>', '\n', h)
# strip all remaining tags
h = re.sub(r'<[^>]+>', '', h)
h = htmllib.unescape(h)
# collapse whitespace within lines, keep line structure
lines = [re.sub(r'[ \t]+', ' ', ln).strip() for ln in h.split('\n')]
out = '\n'.join(ln for ln in lines)
out = re.sub(r'\n{3,}', '\n\n', out)
with open(DST, 'w', encoding='utf-8') as f:
    f.write(out)
print(f"chars={len(out)} lines={out.count(chr(10))+1}")