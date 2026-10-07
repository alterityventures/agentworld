import urllib.request, re, html
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
targets = [
    ("https://www.criterion.com/current/posts/8911-guillermo-del-toro-and-frankenstein", "fetch-criterion-dt.txt", "criterion-dt.clean.txt"),
    ("https://www.backstage.com/magazine/article/guillermo-del-toro-frankenstein-interview-79641", "fetch-backstage-dt.txt", "backstage-dt.clean.txt"),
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
        print(f"{clean}: OK {len(t)} chars")
    except Exception as e:
        print(f"{clean}: FAIL {type(e).__name__} {e}")
        continue
    low = t.lower()
    for kw in ["emptied my soul", "misunderstood", "sympath", "monsters", "witness", "listening", "identify", "that's me"]:
        hits = list(re.finditer(re.escape(kw), low))
        if not hits:
            print(f"  [{kw}] 0")
            continue
        print(f"  [{kw}] {len(hits)}")
        h = hits[0]
        s, e = max(0, h.start() - 250), min(len(t), h.end() + 400)
        print("    *", re.sub(r"\s+", " ", t[s:e]))
    print()