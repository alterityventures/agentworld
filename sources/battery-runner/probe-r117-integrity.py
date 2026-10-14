"""probe-r117-integrity.py — did the r117 heading block survive the r118
entry insertion? Two-byte windows printed around the r117 heading."""
H = '/Users/curtisfox/agentworld/NOTES.md'
d = open(H, 'rb').read()
i = d.find('run 117 (~01:4x-02:5x AEDT)'.encode())
print("first occurrence at", i)
print(repr(d[i-90:i+60]))
# find the second (inside the r117 block proper)
j = d.find('run 117 (~01:4x-02:5x AEDT)'.encode(), i+1)
print("second occurrence at", j)
if j > 0:
    print(repr(d[j-90:j+60]))