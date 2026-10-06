#!/usr/bin/env python3
"""Where IS Table 7's value region? Print a wide zone after the T7
caption and find the caption id A?? for the table (search raw for
'Table 7:')."""
import re, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
raw = open("millicent-li-13316-html.html", errors="ignore").read()
i = raw.find("Table 7:")
print("raw idx of 'Table 7:':", i)
print(repr(raw[i:i+400]))
# also Table 6
j = raw.find("Table 6:")
print("raw idx 'Table 6:':", j)
print(repr(raw[j:j+300]))