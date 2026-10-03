#!/usr/bin/env python3
"""Search archive.org's fulltext search API for The Accursed Share items
with djvu.txt, per the ia_list pattern from the negarestani run."""
import urllib.request, json

url = 'https://archive.org/advancedsearch.php?q=' + urllib.parse.quote('title:("The Accursed Share") AND mediatype:texts') + '&fl%5B%5D=identifier&fl%5B%5D=title&rows=20&output=json'
with urllib.request.urlopen(url, timeout=60) as r:
    data = json.loads(r.read())
docs = data.get('response', {}).get('docs', [])
for d in docs:
    print(d.get('identifier'), '|', d.get('title'))

import urllib.parse