#!/usr/bin/env python3
"""Verify PDF fetches against their arXiv abs-page titles (the campaign's
abs-page rule: a bare-ID fetch can silently return the WRONG paper; the ID
alone proves nothing — the TITLE from the abs page must appear in the PDF).

Run-#17 of the protocol-class watch: verifies the four arm-2 PDFs fetched
this run (2602.20031, 2605.30232, 2604.17031, 2601.17060) against the
titles captured in arm2-abs-verified.txt (parsed from each paper's OWN
abs page this run).
"""
import re
import subprocess
from pathlib import Path

BASE = Path.home() / "agentworld/sources/harness-probe/sweep-2026-10"
# (arxiv_id, required_title_words) — words taken from the abs-page titles
CHECKS = [
    ("2602.20031", ["Latent", "Introspection", "Concept", "Injections"]),
    ("2605.30232", ["Reinforcement", "welfare", "axis"]),
    ("2604.17031", ["Mind", "Persona", "Vectors", "Individuation"]),
    ("2601.17060", ["Digital", "Consciousness", "Model"]),
]


def main() -> None:
    verdicts = []
    for pid, words in CHECKS:
        pdf = BASE / f"{pid}.pdf"
        # strings is the standard text-visibility sanity route (fast, no deps);
        # count-zero on compressed CID streams is NOT reliable, so also run a
        # zlib-extraction pass before declaring a word absent.
        text = ""
        try:
            text = subprocess.run(
                ["strings", str(pdf)],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            ).stdout
        except subprocess.TimeoutExpired:
            pass
        flat = " ".join(text.split())
        found = {w: (w in flat) for w in words}
        direct_hit = all(found.values())
        status = "GREEN (strings)" if direct_hit else None
        if not direct_hit:
            # second chance: read_file's extractor is not available inside a
            # subprocess here, so fall back to a raw zlib-decompressed scan of
            # the PDF streams for the rarest title word.
            raw = pdf.read_bytes()
            import zlib

            found_z = {}
            for w in words:
                hit = False
                pat = re.compile(w.encode("utf-8"))
                # scan FlateDecode-compressed streams for the literal word
                for m in re.finditer(rb"stream\r?\n", raw):
                    start = m.end()
                    end = raw.find(b"endstream", start)
                    if end == -1:
                        break
                    chunk = raw[start:end]
                    try:
                        dec = zlib.decompressobj().decompress(chunk)
                    except zlib.error:
                        try:
                            dec = zlib.decompressobj(-15).decompress(chunk, 0)
                        except zlib.error:
                            continue
                    hit = pat.search(dec) is not None
                    if hit:
                        break
                found_z[w] = hit
            missing_s = [w for w in words if not found[w] and not found_z[w]]
            if missing_s:
                # only words absent from BOTH routes count as missing
                hits_z = {w: found_z[w] for w in words}
                status = f"GREEN (zlib route for {[w for w in words if found_z[w] and not found[w]]})" if all(
                    found[w] or found_z[w] for w in words
                ) else f"RED — missing {missing_s} on strings + zlib scan"
            else:
                status = "GREEN (zlib route recovered the strings-miss)"
        else:
            pass
        verdicts.append((pid, status, {w: bool(v) for w, v in found.items()}))
    for pid, status, found in verdicts:
        print(f"== {id if False else pid}: {status}  found={found}")


if __name__ == "__main__":
    main()