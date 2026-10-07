# Primary-text reads batch 2: Ch2 superintelligence critique region
# (pdf pages ~98-122 hard/soft parochialism area) and Kanzi ch5 region.
t = open("is-full.txt").read()
def pg(a, b):
    s = t.find(f"<<<PAGE {a}>>>")
    e = t.find(f"<<<PAGE {b}>>>")
    return t[s:e]
# Chapter 2 begins pdf page 98 (print 87). Print the superintelligence
# and parochialism passages.
print("===CH2 OPEN===")
print(pg(98, 104))