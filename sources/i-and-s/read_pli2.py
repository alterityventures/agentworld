# Read the REST of the Norris essay (chars 40000-66000 of the body).
t = open("pli-norris-kanzi.txt").read()
body = t[t.find("I.\nPublished a decade"):] if "I.\nPublished a decade" in t else t
rest = body[40000:]
rest = rest.replace("<<<PDFPAGE", "\n<<<PDFPAGE")
print(rest[:34000])