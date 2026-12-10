"""C4e: the default seed list (CLI check and Python interface)."""
import json, os, subprocess, sys
import gatool
from gatool.settings import resolve
p = subprocess.run([sys.executable, "-m", "gatool", "check", "--variant", "ref"], capture_output=True, text=True, env=dict(os.environ, PYTHONPATH="src"))
out = p.stdout
cli = json.loads(out[out.index("{"):])["run"]["seeds"]
py = resolve(gatool.config(variant="ref"))[0]["run"]["seeds"]
print(f"check --variant ref: exit {p.returncode}, run.seeds {cli}; gatool.config(variant='ref') resolved: {py}")
print("C4e:", "PASS" if cli == list(range(10)) == py else "FAIL")
