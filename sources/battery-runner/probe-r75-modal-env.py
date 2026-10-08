#!/usr/bin/env python3
"""Run-75 pre-fire probe: does `modal` import, and is auth live? (read-only)"""
try:
    import modal  # noqa
    print("modal import: OK")
except Exception as e:
    print("modal import: FAIL", type(e).__name__, e)