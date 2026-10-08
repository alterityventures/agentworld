#!/usr/bin/env python3
"""Run-74: parse-check the v6 design module (RO)."""
import ast

src = open("modal_battery2_v6.py").read()
ast.parse(src)
print("v6 parses OK")
print("lines:", src.count("\n") + 1)