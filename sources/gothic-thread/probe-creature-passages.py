# grep-style probe for the creature's key witness passages (frank-84.txt, Gutenberg #84)
# probe-creature-passages.py
import sys

raw = open('/Users/curtisfox/agentworld/sources/gothic-thread/frank-84.txt',
           encoding='utf-8', errors='replace').read().replace('\r\n', '\n')

keys = [
    "I was benevolent and good; misery made me a fiend",
    "I am malicious because I am miserable",
    "I ought to be thy Adam",
    "I felt emotions of gentleness and pleasure, that had long appeared dead, revive within me",
    "was I not alone",
    "Like Adam, I was apparently united by no link to any other being in existence",
    "increase of happiness",
    "I shall relate my events in their due order",
    "It is with considerable difficulty that I remember the original era of my being",
    "everywhere I see bliss, from which I alone am irrevocably excluded",
    "I discovered also the cause of the noise",
    "and my voice",
    "I cannot describe to you the agony",
    "Frankenstein! you belong then to my enemy",
    "and you, my creator, would tear me to pieces",
]
for k in keys:
    i = raw.find(k)
    if i == -1:
        print(f"MISS  : {k[:75]}")
    else:
        line = raw.count('\n', 0, i) + 1
        print(f"OK {line:6d} : {k[:75]}")