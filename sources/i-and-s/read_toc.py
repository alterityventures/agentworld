# TOC of the book: pages 6..13 of the are.na PDF.
t = open("is-full.txt").read()
m6 = t.find("<<<PAGE 6>>>")
m13 = t.find("<<<PAGE 13>>>")
print(t[m6:m13])