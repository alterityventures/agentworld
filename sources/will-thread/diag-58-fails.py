#!/opt/homebrew/bin/python3.14
"""Run 58: diagnose the verifier artifacts — how do the number-rows + specials appear?"""
import re
P = '/Users/curtisfox/agentworld/sources/will-thread/'
MAC = open(P + 'macar-21396-clean.txt', encoding='utf-8', errors='replace').read()
RIV = open(P + 'rivera-21399-clean.txt', encoding='utf-8', errors='replace').read()
RIVV1 = open(P + 'abs-2511.21399-v1.html', encoding='utf-8', errors='replace').read()
REPO = open(P + 'macar-repo-api.json', encoding='utf-8', errors='replace').read()

def show(src, needle, label, n=80):
    i = src.lower().find(needle.lower())
    print(f'--- {label} idx={i}')
    if i != -1:
        print(repr(src[max(0, i-30):i+n]))

show(MAC, 'margin + kl', 'margin+kl row')
show(MAC, 'detection +74.7', 'bias numbers')  # will miss likely; find alt:
i = MAC.find('74.7')
show(MAC[i-80:i+80] if i != -1 else '', '', '74.7 ctx (empty=miss)')
show(RIV, '95.5', '95.5 first ctx')
show(RIVV1, 'three of', 'three criteria')
show(RIVV1, 'training for introspection', 'open question')
show(REPO, 'created_at', 'repo created_at')
show(MAC, '2603.21396v5', 'v5 stamp src')