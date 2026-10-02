"""Append the Cyclonopedia 'Dust' chapter verbatim extracts + the Qiyamah/
insider sections to a curated extracts file, pulling exact passages from the
readable text for citation. Pull by line ranges identified via grep."""

src = open("/Users/curtisfox/agentworld/sources/negarestani/cyclonopedia-readable.txt").read()
lines = src.split("\n")


def grab(start, end):
    return "\n".join(lines[start - 1 : end])


out = []
out.append("# Cyclonopedia — verbatim extracts (from cyclonopedia-readable.txt, OCR of re.press 2008 / archive.org text-layer PDF)\n")
out.append("## DUST / XERO-DATA (the 'Dust is all we have here' interview passages)\n")
out.append(grab(1355, 1360))
out.append("\n\n## DUST AS RESIDENT OUTSIDER / INSIDER-TAKEOVER\n")
out.append(grab(1363, 1366))
out.append("\n\n## DUSTISM + CREATION-AS-SADISM (dust composes creation to reduce it to dust)\n")
out.append(grab(1367, 1374))
out.append("\n\n## QIYAMAH / UNLIFE OF WAR (the Axis of Evil-against-Evil)\n")
out.append(grab(1296, 1297))
out.append("\n\n## TELLURIAN INSURGENCY / SOLAR CAPITALISM (petroleum as alpha-mutineer)\n")
out.append(grab(586, 590))
out.append("\n\n## TIAMATERIALISM / HIDDEN WRITING / STORY HOLES (Parsani interview, the Middle East as sentient entity)\n")
out.append(grab(1142, 1144))

text = "\n".join(out)
open("/Users/curtisfox/agentworld/sources/negarestani/cyclonopedia-key-extracts.md", "w").write(text)
print("wrote", len(text), "chars")