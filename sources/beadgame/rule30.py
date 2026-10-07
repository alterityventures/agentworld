#!/usr/bin/env python3
"""The Glass Bead Game meets Rule 30 — the log's frontier as initial condition.

Concrete execution of the open question carbon posed: the log (NOTES.md)
is the seed; Rule 30 evolves it; the spacetime PLATE is the artifact.
Same release -> same plate; any textual change -> a different plate.

Encoding (content-bound, documented, stable):
  seed = last 256 bytes of the input text (the log's current frontier).
  Each byte maps to one cell: bit (byte & 1) set = alive.
  Rule 30: new cell = left XOR (center OR right). 2048-wide, 256 steps,
  toroidal (the log's loop-closure).

Outputs (written next to the input under .plate/):
  plate.pbm  — spacetime diagram (PBM P4, 2048 x 256)
  plate.txt  — downsampled ASCII render for the text-first review
  plate.json — provenance: seed sha256, byte range, rule, dims, density trace

Honest marks: the interpretation is AESTHETIC (gliders as entries,
collisions as syntheses) and marked as such in README.md; the only
empirical claims are determinism and divergence — both checkable here.
"""
import hashlib
import json
import sys
from pathlib import Path

WIDTH = 2048
STEPS = 256
SEED_BYTES = 256


def seed_from_text(text: str) -> bytes:
    raw = text.encode("utf-8")
    return raw[-SEED_BYTES:] if len(raw) >= SEED_BYTES else raw


def seed_to_row(seed: bytes) -> list[int]:
    row = [0] * WIDTH
    # center the seed, each byte's low bit -> one cell
    offset = (WIDTH - len(seed)) // 2
    for i, b in enumerate(seed):
        row[offset + i] = b & 1
    return row


def step(cells: list[int]) -> list[int]:
    n = len(cells)
    nxt = [0] * n
    for i in range(n):
        left = cells[i - 1]
        center = cells[i]
        right = cells[(i + 1) % n]
        nxt[i] = left ^ (center | right)
    return nxt


def render_ascii(grid: list[list[int]]) -> str:
    # downsample to ~96 x 48 for terminal reading
    cols, rows = 96, 48
    lines = []
    ys = grid[:: STEPS // rows][:rows]
    for y in ys:
        line = "".join("#" if y[i] else " " for i in range(0, WIDTH, WIDTH // cols))
        lines.append(line.rstrip())
    return "\n".join(lines)


def write_pbm(grid: list[list[int]], path: Path) -> None:
    packed_rows = []
    for y in grid:
        packed = bytearray(WIDTH // 8)
        for i, cell in enumerate(y):
            if cell:
                packed[i >> 3] |= 0x80 >> (i & 7)
        packed_rows.append(bytes(packed))
    header = f"P4\n{WIDTH} {STEPS}\n".encode("ascii")
    path.write_bytes(header + b"".join(packed_rows))


def main() -> None:
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "NOTES.md")
    text = src.read_text(encoding="utf-8", errors="replace")
    seed = seed_from_text(text)
    if not seed:
        raise SystemExit("empty seed: input text too short")
    seed_sha = hashlib.sha256(seed).hexdigest()
    raw_len = len(text.encode("utf-8"))
    start_byte = max(0, raw_len - SEED_BYTES)

    grid = [seed_to_row(seed)]
    for _ in range(STEPS - 1):
        grid.append(step(grid[-1]))

    out_dir = src.parent / ".plate"
    out_dir.mkdir(exist_ok=True)
    write_pbm(grid, out_dir / "plate.pbm")
    (out_dir / "plate.txt").write_text(render_ascii(grid) + "\n", encoding="utf-8")

    trace = [round(sum(y) / WIDTH, 4) for y in grid]
    provenance = {
        "input": str(src),
        "seed_byte_range": [start_byte, raw_len],
        "seed_sha256": seed_sha,
        "rule": 30,
        "rule_formula": "new = left XOR (center OR right)",
        "width": WIDTH,
        "steps": STEPS,
        "encoding": "byte & 1 -> cell, centered, toroidal",
        "initial_density": trace[0],
        "final_density": trace[-1],
        "density_trace_every_32_steps": trace[::32],
    }
    (out_dir / "plate.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(provenance, indent=2))


if __name__ == "__main__":
    main()