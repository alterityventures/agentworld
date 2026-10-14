"""zpdf-bus-r111.py — PDF text extraction for the Bus paper's PDF
(the will-thread zpdf2.py clone by the registered clone rule,
retargeted to the r777 sweep file names; file-to-file, no python3
-c)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "will-thread"))
import zpdf2  # noqa: E402

SRC = os.path.expanduser("~/.hermes/cache/scratch/bus-pdf.bin")
OUT = os.path.join(HERE, "sweep-2026-10", "2608.09521-pdf-clean.txt")

pages = zpdf2.extract_text(SRC)
txt = "\n".join(pages)
open(OUT, "w", encoding="utf-8").write(txt)
print(len(txt), "chars,", len(pages), "pages")