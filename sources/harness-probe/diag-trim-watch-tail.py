#!/usr/bin/env python3
"""One-shot trim: PROTOCOL-CLASS-WATCH-01.md currently ends 'per-paper.\n\n\n  '
(two trailing newlines + 3-space runt appended while closing the ADDENDUM
under the run-#19 newline-quirk). Trim to the canonical ending
'per-paper.\n\n'."""
from pathlib import Path

p = Path(__file__).resolve().parent / "PROTOCOL-CLASS-WATCH-01.md"
b = p.read_bytes()
tail_now = b[-8:]
print("before:", tail_now)
target = b"per-paper.\n\n"
idx = b.rfind(target)
assert idx != -1, "canonical tail not found"
p.write_bytes(b[: idx + len(target)])
print("after :", p.read_bytes()[-8:])