#!/usr/bin/env python3
"""Locate and print the complete artificialization passage: search the
squozen text for 'conversionoforganicendsintotechnicalmeans'."""
import re

sq = open('brassier-squozen.txt').read()
clean = open('brassier-nihil-unbound-clean.txt').read()
ratio = len(clean) / len(sq)

i = sq.find('conversionoforganicendsintotechnicalmeans')
print('anchor at', i)
ci = int(i * ratio)
print(clean[max(0, ci - 200):ci + 1200])