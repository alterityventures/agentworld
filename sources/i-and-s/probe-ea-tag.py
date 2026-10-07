import json, subprocess
ip = "104.21.27.71"
# SelectorInput takes _id. Find the tag page for intelligence-and-spirit: fetch the topic page HTML directly, pinned.
r = subprocess.run(["curl","-sL","--max-time","90","--resolve",f"forum.effectivealtruism.org:443:{ip}",
  "-A","Mozilla/5.0","https://forum.effectivealtruism.org/topics/intelligence-and-spirit"],
  capture_output=True, text=True, timeout=180)
t = r.stdout
open("ea-topic-page.html","w").write(t)
print("size:", len(t))
# Tags in EA Forum have _id like "KjbvEEEqYm3YbfsuD" — look for it in payload
ids = re.findall(r'"_id":"([A-Za-z0-9]{10,})"', t) if (re := __import__("re")) else []
from collections import Counter
print(Counter(ids).most_common(8))
print("TITLE-LINE:", t[:150 if t else 0])
