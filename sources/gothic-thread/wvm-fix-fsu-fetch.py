import urllib.request, re, html
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
url, out = "https://fsunews.com/story/entertainment/arts/2025/11/12/guillermo-del-toros-feminist-and-romantic-rendition-of-frankenstein/87192900007", "fetch-fsunews-del-toro.txt"
req = urllib.request.Request(url, headers=UA)
body = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "replace")
open(out, "w").write(body)
t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S)
t = re.sub(r"<[^>]+>", "\n", t)
t = html.unescape(t)
t = re.sub(r"\n\s*\n+", "\n", t)
clean = "fsunews-del-toro.clean.txt"
open(clean, "w").write(t)
low = t.lower()
for kw in ["listening", "forgiveness", "human spirit", "cautionary", "sympath", "witness", "creature"]:
    hits = list(re.finditer(re.escape(kw), low))
    print(f"=== [{kw}] {len(hits)} hits ===")
    for h in hits[:2]:
        s = max(0, h.start() - 250)
        e = min(len(t), h.end() + 400)
        print("   *", re.sub(r"\s+", " ", t[s:e]))
        print()