import urllib.request, re, html
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
targets = [
    ("https://www.netflix.com/tudum/articles/frankenstein-ending-explained", "fetch-tudum-ending.txt", "tudum-ending.clean.txt"),
    ("https://sf-encyclopedia.com/entry/frankenstein_2025", "fetch-sfe-frankenstein-2025.txt", "sfe-frankenstein-2025.clean.txt"),
]
for url, raw, clean in targets:
    try:
        req = urllib.request.Request(url, headers=UA)
        body = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "replace")
        open(raw, "w").write(body)
        t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S)
        t = re.sub(r"<[^>]+>", "\n", t)
        t = html.unescape(t)
        t = re.sub(r"\n\s*\n+", "\n", t)
        open(clean, "w").write(t)
        print(f"{clean}: OK HTTP-200, {len(t)} chars cleaned")
    except Exception as e:
        print(f"{clean}: FAIL {type(e).__name__} {e}")
        continue
    low = t.lower()
    for kw in ["creature's tale", "victor's tale", "listen", "this is what you did wrong", "my maker told"]:
        hits = list(re.finditer(re.escape(kw), low))
        print(f"  [{kw}] {len(hits)}")
        if hits:
            h = hits[0]
            s, e = max(0, h.start() - 200), min(len(t), h.end() + 300)
            print("    *", re.sub(r"\s+", " ", t[s:e]))
    print()