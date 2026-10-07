import socket, subprocess
for host in ["tripleampersand.org", "forum.effectivealtruism.org"]:
    try:
        print(host, "->", socket.gethostbyname(host))
    except Exception as e:
        print(host, "DNS-FAIL", e)
r = subprocess.run("scutil --dns | head -12", shell=True, capture_output=True, text=True, timeout=30)
print(r.stdout)
