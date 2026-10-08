import ast
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")


def fn_src(tree, name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.unparse(node)
    return None


v9_ast = ast.parse((HERE / "modal_battery2_v9.py").read_text())
v10_ast = ast.parse((HERE / "modal_battery2_v10.py").read_text())
a = fn_src(v9_ast, "pop_key").splitlines()
b = fn_src(v10_ast, "pop_key").splitlines()
import difflib
for line in difflib.unified_diff(a, b, "v9", "v10", lineterm=""):
    print(line)
v10src = (HERE / "modal_battery2_v10.py").read_text()
print("\nF7 needle present:", "probe-quirk-configs-" in v10src)
i = v10src.find("probe-quirk-configs-")
print("context:", repr(v10src[i - 80:i + 40]))