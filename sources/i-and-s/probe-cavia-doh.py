import json, subprocess
# DoH resolve via Cloudflare, then fetch with --resolve pinning the IP
r = subprocess.run("""curl -s --max-time 30 -H 'accept: application/dns-json' 'https://1.1.1.1/dns-query?name=tripleampersand.org&type=A'""", shell=True, capture_output=True, text=True, timeout=60)
try:
    d = json.loads(r.stdout)
    ips = [a["data"] for a in d.get("Answer", []) if a.get("type") == 1]
    print("A records:", ips)
except Exception as e:
    print("doh fail", e, r.stdout[:400])
