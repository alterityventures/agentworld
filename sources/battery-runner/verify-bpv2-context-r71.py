#!/usr/bin/env python3
"""Run-71 B-PV-2: the org page's Shenoy context — which repo mentions
Shenoy / Introspection Adapters on the live org page? (find the card
that cites the paper) + check the meta_lora card's arxiv context."""
import re
import urllib.request

req = urllib.request.Request(
    "https://huggingface.co/introspection-auditing",
    headers={"User-Agent": "research-probe/0.1"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")

for needle in ("Shenoy", "Introspection Adapters", "introspection-adapters"):
    print(f"== {needle} ==")
    for m in re.finditer(re.escape(needle), html):
        s = max(0, m.start() - 220)
        e = min(len(html), m.end() + 220)
        snippet = html[s:e].replace("\n", " ")
        snippet = re.sub(r"<[^>]+>", " ", snippet)
        snippet = re.sub(r"\s+", " ", snippet)
        print("   ...", snippet[:360])
        break  # first context per needle

# meta_lora card: what is the arxiv.org/abs context in the on-disk card?
with open("ia-cards/qwen_2.5_3b_meta_lora_40backdoor_type3_prediction.md",
          encoding="utf-8") as fh:
    card = fh.read()
idx = card.find("arxiv.org/abs")
print("\n== meta_lora card's arxiv context (on-disk, run-69 fetch) ==")
print("  ...", card[max(0, idx-260):idx+160].replace("\n", " ")[:420])