"""Merge consecutive stream outputs of the same name in an executed notebook and split their text into
lines, so that two runs give the same bytes (the kernel may cut one cell's stdout into chunks at
different places on each run). Usage: python normalize_nb.py NOTEBOOK.ipynb (rewritten in place)."""
import sys
import nbformat

p = sys.argv[1]
nb = nbformat.read(p, as_version=4)
for c in nb.cells:
    if c.cell_type != "code":
        continue
    out = []
    for o in c.outputs:
        if o.output_type == "stream" and out and out[-1].output_type == "stream" and out[-1].name == o.name:
            out[-1].text += o.text
        else:
            out.append(o)
    for o in out:
        if o.output_type == "stream":
            o.text = "".join(o.text) if isinstance(o.text, list) else o.text
    c.outputs = out
nbformat.write(nb, p)
