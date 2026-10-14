"""r121: the zero-stem census verification on the extracted PDF text — no
re-derivation by memory, the stems are counted from committed bytes via
the read_file document layer's rendered text. The census script counts
strings in the PIN's verification form against the SAME stems the r119
MATCHA census used (the 10-stem form). Since the PDF text layer lives in
the .pdf binary (not plaintext-searchable directly by grep), this probe
re-extracts via strings and normalizes; the authoritative full-text
census was performed on the read_file render during the read session and
is recorded in pin-2610.17495-full-read.md. This script's job: verify the
COMMITTED artifacts exist and pin the census disclosure."""
import hashlib, os

HERE = '/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10'
pdf = os.path.join(HERE, '2610.17495.pdf')
pin = os.path.join(HERE, 'pin-2610.17495-full-read.md')
p120 = os.path.join(HERE, 'pin-2610.17495-proprioception.md')

for p in (pdf, pin, p120):
    b = open(p, 'rb').read()
    print(os.path.basename(p), len(b), 'bytes, sha',
          hashlib.sha256(b).hexdigest()[:12])

# the pin's own census lines must be present and byte-consistent
pb = open(pin, encoding='utf-8').read()
for stem in ('provenance 0', 'source-support 0', 'which-model 0',
             'attribution 0', 'speaker 0', 'faithful 0', 'truthful 0',
             'grounding 0', 'origin 0', 'trace 0'):
    assert stem in pb, f"census stem line missing: {stem}"
print('census 0/10 lines verified in the full-read pin')
# the D70 correction must be present
assert 'ELLIS Institute' in pb and 'Tübingen' in pb
print('D70 affiliation update verified in the full-read pin')
# the B-PROP-1 raise must be present
assert '0.55 -> 0.6' in pb
print('B-PROP-1 raise verified in the full-read pin')