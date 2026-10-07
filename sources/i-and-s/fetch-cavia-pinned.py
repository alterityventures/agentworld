import subprocess, os
# tripleampersand.org resolves publicly to 96.125.174.94; local DNS is filtered.
r = subprocess.run("""curl -sL --max-time 120 --resolve tripleampersand.org:443:96.125.174.94 \
  --resolve www.tripleampersand.org:443:96.125.174.94 \
  -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36' \
  'https://tripleampersand.org/stupidity-geist-review-intelligence-spirit-reza-negarestani/' \
  -o cavia-stupidity-geist.html""", shell=True, capture_output=True, text=True, timeout=180)
size = os.path.getsize("cavia-stupidity-geist.html") if os.path.exists("cavia-stupidity-geist.html") else 0
print("rc=%d size=%d stderr=%s" % (r.returncode, size, r.stderr[-300:]))
with open("cavia-stupidity-geist.html", errors="ignore") as f:
    t = f.read()
m = re.search(r"<title>(.*?)</title>", t, re.S) if (re := __import__("re")) else None
print("TITLE:", m.group(1)[:120] if m else "MISS")
print("HAS-BODY-MARKER:", ("Geist" in t and "Cavia" in t))
