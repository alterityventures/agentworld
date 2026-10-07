# Print book pages 12-30 (ch1: the flat-picture block pp.14-15 area) —
# find the 'swiss cheese' passage and its context precisely, with PDF page
# markers mapped to print page numbers.
t = open("is-full.txt").read()
start = t.find("<<<PAGE 24>>>")
end = t.find("<<<PAGE 31>>>")
print(t[start:end])