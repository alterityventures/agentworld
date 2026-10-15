"""probe-r127-linkcmp.py — codepoint-exact comparison: the r126 clone's
Link-header assert line vs the r127 clone's own line (raw bytes, repr +
codepoint listing of the needle region). Decisive, immune to renders."""
import os

HERE = ('/Users/curtisfox/agentworld/sources/battery-runner')

def get_line(path, marker):
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        if marker in line:
            return i, line.rstrip('\n')
    return None, None

i126, l126 = get_line(os.path.join(HERE, 'clone-sweep28-r125.py'),
                      'Link-header needle missing')
i127, l127 = get_line(os.path.join(HERE, 'clone-sweep29-r126.py'),
                      'Link-header needle missing')
print("r126 line", i126, ":", repr(l126))
print("r127 line", i127, ":", repr(l127))
print("byte-identical:", l126 == l127)

# codepoint listing of the needle region of BOTH
def dump(tag, line):
    s = line.split('in crawl_block')[0]
    print(tag, [f"{c!r}=U+{ord(c):04X}" for c in s if ord(c) > 126 or c in '\\"\''])

dump("r126:", l126)
dump("r127:", l127)
# the literal value each line's Python string evaluates to:
v126 = eval(l126.split('assert ')[1].split(', "Link-header')[0])
v127 = eval(l127.split('assert ')[1].split(', "Link-header')[0])
print("r126 evaluated needle:", repr(v126))
print("r127 evaluated needle:", repr(v127))
print("values equal:", v126 == v127)