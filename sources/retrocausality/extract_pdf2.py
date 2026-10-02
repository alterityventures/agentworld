#!/usr/bin/env python3
"""Extract text from PDFs via pypdf if available, else pdfminer, else mutool."""
import sys


def try_pypdf(path: str, max_chars: int) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            return ""
    r = PdfReader(path)
    parts = []
    for pg in r.pages:
        try:
            parts.append(pg.extract_text() or "")
        except Exception:
            pass
    return "\n".join(parts)[:max_chars]


def try_mutool(path: str, max_chars: int) -> str:
    import subprocess

    try:
        out = subprocess.run(
            ["mutool", "draw", "-F", "txt", path],
            capture_output=True, timeout=120,
        )
        return out.stdout.decode("utf-8", "ignore")[:max_chars]
    except Exception:
        return ""


def try_pdfminer(path: str, max_chars: int) -> str:
    try:
        from pdfminer.high_level import extract_text
        return extract_text(path)[:max_chars]
    except Exception:
        return ""


if __name__ == "__main__":
    p = sys.argv[1]
    mc = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
    for fn in (try_pypdf, try_pdfminer, try_mutool):
        t = fn(p, mc)
        if t.strip():
            print(t)
            sys.exit(0)
    print("[NO EXTRACTION ROUTE WORKED]")