#!/usr/bin/env python3
"""Sanity check the hand-rolled figure: parses as XML + marker positions sane."""
import xml.dom.minidom
from pathlib import Path
import math
p = Path(__file__).with_name("chain-hump.svg")
doc = xml.dom.minidom.parse(str(p))
polys = doc.getElementsByTagName("polyline")
circles = doc.getElementsByTagName("circle")
print(f"parsing OK: {len(polys)} polylines, {len(circles)} circles")
# expected: 4 series polylines + 1 zero-axis line drawn as <line> (not polyline)
assert len(polys) == 4, "expected 4 series"
assert len(circles) == 8, "expected 4 corner markers x2 (axis dot + curve dot)"
# polyline points must be within canvas
for pl in polys:
    for pt in pl.getAttribute("points").split():
        x, y = (float(v) for v in pt.split(","))
        assert 0 <= x <= 900 and 0 <= y <= 560, f"point out of canvas: {x},{y}"
print("all polyline points inside canvas")
print("figure verification OK")