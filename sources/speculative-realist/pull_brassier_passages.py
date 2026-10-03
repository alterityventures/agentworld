#!/usr/bin/env python3
"""Verify the remaining quotes for the adversary file: Ligotti epigraph,
'horror lived' family, 'already dead', 'truth of extinction', and the
death-drive passages."""
import re

clean = open('brassier-nihil-unbound-clean.txt').read()
sq = re.sub(r'\s+', '', clean)

def pull(anchor, before, after, label):
    i = sq.find(anchor)
    if i < 0:
        print(f"[no anchor] {label}")
        return
    ratio = len(clean) / len(sq)
    ci = int(i * ratio)
    print(f"\n######## {label} ########")
    print(clean[max(0, ci - before):ci + after])

pull('Thereisnothingtodo', 100, 200, 'Ligotti epigraph')
pull('Thereisnothingtobe', 100, 200, 'Ligotti epigraph 2')
pull('alreadydead', 300, 200, 'already dead (conclusion)')
pull('truthofextinction', 250, 250, 'truth of extinction')
pull('deathdrive', 200, 300, 'death drive passage')
pull('horror', 150, 250, 'horror occurrences (first)')
pull('knowsnothing', 150, 250, 'universe knows nothing?')
pull('organonofextinction', 700, 100, 'organon - wider context')
pull('unbinding', 200, 300, 'unbinding passage')
pull('extinction', 100, 100, 'first extinction occurrence')