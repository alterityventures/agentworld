import sys, importlib.util, subprocess
print("python:", sys.version.split()[0])
for mod in ("torch", "transformers", "numpy"):
    spec = importlib.util.find_spec(mod)
    if spec is None:
        print(mod, "NOT INSTALLED")
    else:
        try:
            m = importlib.util.import_module(mod)
            v = getattr(m, "__version__", "?")
            print(mod, v)
        except Exception as ex:
            print(mod, "import-fails:", ex)