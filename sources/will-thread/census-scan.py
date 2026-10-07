#!/opt/homebrew/bin/python3.14
"""census-scan.py — find the access-column census lines in NOTES.md + pins (the run-59 arithmetic check)."""
import re

targets = {
 'NOTES.md': open('/Users/curtisfox/agentworld/NOTES.md', encoding='utf-8', errors='replace').read(),
 'pin-2605.26242.md': open('/Users/curtisfox/agentworld/sources/will-thread/pin-2605.26242.md', encoding='utf-8', errors='replace').read(),
 'pin-2610.06174.md': open('/Users/curtisfox/agentworld/sources/will-thread/pin-2610.06174.md', encoding='utf-8', errors='replace').read(),
 'pin-2602.02467.md': open('/Users/curtisfox/agentworld/sources/will-thread/pin-2602.02467.md', encoding='utf-8', errors='replace').read(),
 'pin-2603.21396.md': open('/Users/curtisfox/agentworld/sources/will-thread/pin-2603.21396.md', encoding='utf-8', errors='replace').read(),
 'pin-2511.21399.md': open('/Users/curtisfox/agentworld/sources/will-thread/pin-2511.21399.md', encoding='utf-8', errors='replace').read(),
}
for name, txt in targets.items():
    print(f'== {name} ==')
    for m in re.finditer(r'[^\n]*(access.col\w*|census|program)[^\n]*', txt, re.I):
        line = m.group(0)
        if re.search(r'(EIGHT|NINE|NINTH|TEN|ELEVEN|TWELVE|THIRTEEN|program|census)', line, re.I):
            print(' ', line.strip()[:240])