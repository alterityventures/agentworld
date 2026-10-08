"""Probe the IA release's base-model repos (verify before config write)."""

import json
import urllib.request

for term in ("base", "qwen_2.5_3b_base", "qwen_2.5_7b_base", "qwen2.5"):
    try:
        url = ("https://huggingface.co/api/models"
               "?search=introspection-auditing%20" + term + "&limit=20")
        with urllib.request.urlopen(url, timeout=30) as r:
            hits = json.loads(r.read().decode("utf-8"))
        ids = [h["id"] for h in hits]
        print(f"search {term!r} -> {len(ids)}:")
        for i in ids[:12]:
            print("   ", i)
    except Exception as ex:
        print(f"search {term!r} ERR:", repr(ex))

# direct probes of the two carbon-carried class names:
for pid in ("introspection-auditing/qwen_2.5_3b_base",
            "introspection-auditing/qwen_2.5_7b_base"):
    try:
        url = f"https://huggingface.co/api/models/{pid}"
        with urllib.request.urlopen(url, timeout=30) as r:
            meta = json.loads(r.read().decode("utf-8"))
        sib = [s["rfilename"] for s in meta.get("siblings", [])][:8]
        print("EXISTS:", pid, "files:", sib)
    except Exception as ex:
        print("ABSENT-or-ERR:", pid, repr(ex)[:80])