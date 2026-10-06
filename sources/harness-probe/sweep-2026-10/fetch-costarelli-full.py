#!/usr/bin/env python3
"""RUN #30 fetch: Costarelli/Allen/Field 2410.02472v3 (Meta-Models) full-text fetch
at version-read. Ladder: export.arxiv.org/pdf/<id>v3 -> file-type check -> raw-byte
v-stamp scan -> HTML render fallback -> text extraction."""
import subprocess, os, re, sys

HERE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
os.chdir(HERE)
AID = "2410.02472"
ok = True

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=180)
    return r.stdout + (("\n[stderr] " + r.stderr) if r.stderr.strip() else "")

# 1. PDF v3 at version-read
pdf = f"{AID}-v3.pdf"
out = sh(f"curl -sL --max-time 120 'https://export.arxiv.org/pdf/{AID}v3' -o {pdf}")
size = os.path.getsize(pdf) if os.path.exists(pdf) else -1
print(f"PDF fetch rc-size={size}")
ft = sh(f"file '{pdf}'").strip()
print(ft)
ok &= ("PDF" in ft)

# 2. stamp scans (raw bytes)
raw = open(pdf, "rb").read()
print("raw v3 stamps:", raw.count(f"/abs/{AID}v3".encode()), "| arXiv footer refs:",
      raw.count(f"arXiv:{AID}v3".encode()))
print("body v3 markers:", sh(f"strings '{pdf}' | grep -c 'arXiv:{AID}v3'").strip())

# 3. pdftotext extraction
txt = f"costarelli-02472-clean.txt"
t = sh(f"pdftotext '{pdf}' '{txt}' 2>&1; echo rc=$?")
print("pdftotext:", t.strip()[-120:])
if os.path.exists(txt):
    n_lines = sum(1 for _ in open(txt, errors="replace"))
    n_chars = os.path.getsize(txt)
    print(f"text: {n_chars} chars, {n_lines} lines")
    # abstract + conclusion presence
    body = open(txt, errors="replace").read()
    print("has 'meta-model':", len(re.findall(r"[Mm]eta.model", body)))
    print("has 'Ministral':", "Ministral" in body, "| has 'Llama':", "Llama" in body,
          "| has 'Gemma':", "Gemma" in body, "| has 'Qwen':", "Qwen" in body)
    # cross-model arm scan (the decisive question)
    for pat in [r"[Cc]ross-model", r"[Dd]ifferent (?:target )?models",
                r"[Aa]nother model", r"[Tt]arget model[s]?\b"]:
        hits = re.findall("[^\\n]*" + pat + "[^\\n]*", body)
        print(f"\n--- pattern {pat!r}: {len(hits)} hits ---")
        for h in hits[:6]:
            print("   ", h.strip()[:200])
else:
    ok = False

print("\nVERDICT:", "GREEN" if ok else "RED")
sys.exit(0 if ok else 1)