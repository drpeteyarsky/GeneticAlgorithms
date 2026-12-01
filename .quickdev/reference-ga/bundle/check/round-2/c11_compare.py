"""C11 / C6c(3): compare two run JSONs in every field except time_s. Usage: python3 c11_compare.py a.json b.json"""
import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
for d in (a, b):
    d.pop("time_s")
print("fields:", sorted(a))
print("IDENTICAL (except time_s)" if a == b else "DIFFERENT: " + str([k for k in a if a[k] != b.get(k)]))
