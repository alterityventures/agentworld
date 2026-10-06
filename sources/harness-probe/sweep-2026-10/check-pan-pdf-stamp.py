"""Version-stamp check for the on-disk 2412.08686-v2.pdf (run #28)."""
import re, pathlib

raw = pathlib.Path("2412.08686-v2.pdf").read_bytes()
print("size", len(raw))
stamps = re.findall(rb"arxiv\.org/abs/2412\.08686v?\d*", raw, re.I)
print("abs-stamps", stamps[:5])
footer = re.findall(rb"arXiv:2412\.08686v?\d?", raw, re.I)
print("stream-footer", footer[:5])
# PDF creation date + page estimate (count /Type /Page non-recursively rough)
pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))
print("page-objects (rough)", pages)