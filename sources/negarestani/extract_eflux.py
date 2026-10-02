"""Extract clean article text from the two saved e-flux HTML pages, v2.
Trim boilerplate: start at the first paragraph containing essay-signature
phrases; end before footer junk. Also decode the JS-embedded footnotes
(e-flux embeds them as escaped JSON in a script block).
"""
import html as htmllib
import re


def clean(s: str) -> str:
    s = htmllib.unescape(s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def extract(fname: str, out: str, start_marker: str) -> None:
    src = open(fname, encoding="utf-8", errors="replace").read()
    # Cut everything before the start marker's LAST occurrence in real HTML
    # (the JS blob also contains it; prefer the HTML copy = the later one? No —
    # the HTML body comes first, the JS blob later. Take the FIRST real <p> that
    # includes the marker.)
    paras = []
    for m in re.finditer(r"<p[^>]*>(.*?)</p>", src, re.S):
        raw = m.group(1)
        txt = re.sub(r"<[^>]+>", " ", raw)
        txt = clean(txt)
        if len(txt) > 40:
            paras.append(txt)
    # find essay start
    si = 0
    for i, p in enumerate(paras):
        if start_marker in p:
            si = i
            break
    # find essay end: cut trailing site boilerplate
    ei = len(paras)
    for i, p in enumerate(paras[si:], start=si):
        low = p.lower()
        if ("classon avenue" in low) or ("privacy policy" in low) or ("weekly invitations" in low):
            ei = i
            break
    body = paras[si:ei]
    # Footnotes from the JS blob: entries like {"index":"1","content":"..."}
    src2 = src.replace('\\"', '"')
    fns = []
    for m in re.finditer(r"\{\\?\"index\\?\":\\?\"(\d+)\\?\",\\?\"content\\?\":\\?\"(.*?)\\?\"\}", src2, re.S):
        idx, content = m.group(1), m.group(2)
        txt = re.sub(r"<[^>]+>", " ", content)
        txt = clean(txt)
        fns.append((int(idx), txt))
    fns.sort()
    out_text = "\n\n".join(body)
    if fns:
        out_text += "\n\n== FOOTNOTES ==\n" + "\n\n".join(f"{i}. {t}" for i, t in fns)
    open(out, "w").write(out_text)
    print(f"{out}: {len(out_text)} chars, {len(body)} body paras, {len(fns)} footnotes")
    print("start:", body[0][:110] if body else "NONE")
    print("end:  ", body[-1][:110] if body else "NONE")


extract(
    "eflux-part1.html",
    "labor-of-the-inhuman-part1.txt",
    "Inhumanism is the extended practical elaboration of humanism",
)
extract(
    "eflux-part2.html",
    "labor-of-the-inhuman-part2.txt",
    "Enlightened humanism as a project of commitment to humanity",
)