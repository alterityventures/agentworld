# Vincent Le review — print part 2 (chars 38000+)
t = open("cosmoshistory-vincentle.txt").read()
t = t.replace("<<<PDFPAGE", "\n<<<PDFPAGE")
print(t[38000:74000])