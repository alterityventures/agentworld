# Read Vincent Le "Spirit in the Crypt: Negarestani vs Land" in full.
t = open("cosmoshistory-vincentle.txt").read()
t = t.replace("<<<PDFPAGE", "\n<<<PDFPAGE")
print(t[:38000])
print("=== TOT CHARS:", len(t))