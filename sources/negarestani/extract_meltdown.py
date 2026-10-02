"""Extract clean text of Land's Meltdown from the saved ccru.net HTML page."""
import html as htmllib
import re

src = open("/Users/curtisfox/agentworld/sources/negarestani/meltdown-land-ccru.html", encoding="utf-8", errors="replace").read()
# strip tags
text = re.sub(r"<script.*?</script>", " ", src, flags=re.S | re.I)
text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
text = re.sub(r"<[^>]+>", " ", text)
text = htmllib.unescape(text)
text = re.sub(r"[ \t]+", " ", text)
text = re.sub(r"\n\s*\n+", "\n\n", text)
# find the essay body: from 'The story goes like this' to 'Can what is playing you'
i = text.find("The story goes like this")
j = text.find("Can what is playing you make it to level-2")
if j > 0:
    j += len("Can what is playing you make it to level-2")
body = text[i:j] if i >= 0 and j > i else text
# normalize the [[ ]] blocks to paragraphs
body = body.replace("[[", "\n\n[[ ").replace("]]", " ]]\n")
body = re.sub(r"\n{3,}", "\n\n", body)
open("/Users/curtisfox/agentworld/sources/negarestani/meltdown-land.txt", "w").write(body)
print("wrote", len(body), "chars; starts:", body[:120].replace("\n", " "))