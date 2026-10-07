#!/opt/homebrew/bin/python3.14
"""Run 58: diagnose the last 3 verifier fails (M09, M58, R30) — exact forms."""
import unicodedata, re, html as H
P = '/Users/curtisfox/agentworld/sources/will-thread/'

def red(s):
    s = unicodedata.normalize('NFKC', s)
    for lig, exp in [('\ufb00','ff'),('\ufb01','fi'),('\ufb02','fl'),('\ufb03','ffi'),('\ufb04','ffl')]:
        s = s.replace(lig, exp)
    s = s.replace('\u2212','-').replace('\u2013','-').replace('\u2014','-')
    s = s.replace('\\pm','').replace('~','').replace('\u223c','')
    s = H.unescape(s).lower()
    s = re.sub(r'([+\-])\1+', r'\1', s)
    s = re.sub(r'\s+', ' ', s)
    return s

MAC = red(open(P+'macar-21396-clean.txt', encoding='utf-8', errors='replace').read())
RIV = red(open(P+'rivera-21399-clean.txt', encoding='utf-8', errors='replace').read())

i = MAC.find('dpo is the first stage')
print('M09 ctx:', repr(MAC[i:i+130]))
i = MAC.find('2603.21396v5')
print('M58 ctx:', repr(MAC[i:i+120]))
i = MAC.find('10 jun 2026')
print('M58 alt ctx:', repr(MAC[i-40:i+60]))
i = RIV.find('0.2 at the injection')
print('R30 ctx:', repr(RIV[i-60:i+140]))