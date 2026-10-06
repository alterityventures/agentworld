# Examine request_dump structure (read-only probe)
import json, glob, os
files = glob.glob(f"{os.path.expanduser('~')}/.hermes/sessions/request_dump_*.json")
files.sort(key=os.path.getmtime, reverse=True)
d = json.load(open(files[0]))
body = d['request'].get('body')
if isinstance(body, str):
    try:
        body = json.loads(body)
    except Exception:
        pass
print("body keys:", list(body.keys())[:15] if isinstance(body, dict) else type(body))
msgs = body.get('messages', []) if isinstance(body, dict) else []
print("n_messages:", len(msgs))
if msgs:
    for m in [msgs[0], msgs[-1]]:
        c = m.get('content')
        print("  role:", m.get('role'), "| content type:", type(c).__name__, "| len:", (len(c) if isinstance(c, str) else '?'))