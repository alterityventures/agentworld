# extract Le Guin carrier-bag PDF text with PyPDF2
# extract-leguin-pdf.py
from PyPDF2 import PdfReader

r = PdfReader('/Users/curtisfox/agentworld/sources/gothic-thread/leguin-carrier-bag.pdf')
t = '\n'.join(p.extract_text() or '' for p in r.pages)
open('/Users/curtisfox/agentworld/sources/gothic-thread/leguin-carrier-bag.txt', 'w').write(t)
print(len(t), 'chars,', len(r.pages), 'pages')