"""probe-r127-linkline.py — the clone's stage-abort diagnosis: print repr()
of the r126 clone's Link-header assert line (the true bytes on disk) and
of the watch module's crawl-block region, so the r127 needle is composed
from READ BYTES, not the render layer."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')
clone = open(os.path.join(HERE, 'clone-sweep28-r125.py'),
             encoding='utf-8').read()
for line in clone.splitlines():
    if 'Link-header' in line or 'rel=' in line:
        print("R126-CLONE LINE:", repr(line))

watch = open(os.path.join(HERE, 'watch-sweep28-r125.py'),
             encoding='utf-8').read()
cs = watch.find('def _crawl')
ce = watch.find('def _fold_cs')
block = watch[cs:ce]
print("\nwatch crawl-block rel= bytes:",
      [repr(l) for l in block.splitlines() if 'rel=' in l])
needle_true = "'rel=\"next\"'"
print("needle count in crawl block:",
      block.count(needle_true), '(expect 1)')
print("needle count whole file:", watch.count(needle_true))