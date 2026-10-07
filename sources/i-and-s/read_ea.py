# EA forum notes — print cleaned body
t = open("ea-forum-notes.txt").read()
start = t.find("I’ve started reading")
if start < 0:
    start = 0
print(t[start:])