import os
for r, dirs, files in os.walk('/Users/curtisfox/shrike'):
    for d in dirs:
        if 'honey' in d.lower() or 'canary' in d.lower() or 'tarpit' in d.lower():
            print("DIR:", os.path.join(r, d))
    for fn in files:
        if 'honey' in fn.lower() or 'canary' in fn.lower() or 'tarpit' in fn.lower():
            print("FILE:", os.path.join(r, fn))
