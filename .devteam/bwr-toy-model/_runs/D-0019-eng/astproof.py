"""Compare two Python files' ASTs with every docstring removed; print the sha256 of each dump."""
import ast, hashlib, sys

def stripped_dump(path):
    """Return ast.dump of the file at path with module, class and function docstrings removed."""
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            b = node.body
            if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str):
                node.body = b[1:] or [ast.Pass()]
    return ast.dump(tree, include_attributes=False)

a, b = stripped_dump(sys.argv[1]), stripped_dump(sys.argv[2])
h = lambda s: hashlib.sha256(s.encode()).hexdigest()
print(f"before {h(a)}\nafter  {h(b)}\nidentical: {a == b}")
sys.exit(0 if a == b else 1)
