# Run notebook 16's code cells in order (skip %pip and the push cell). Optional: stop after the cell containing STOP_AT.
import json, sys, os, time
import matplotlib; matplotlib.use("Agg")
nb_path, stop_at = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
os.chdir(os.path.dirname(os.path.abspath(nb_path)))
nb = json.load(open(nb_path))
ns = {"display": print}
for c in nb["cells"]:
    if c["cell_type"] != "code": continue
    src = "".join(c["source"])
    if src.startswith("%pip") or "PUSH_TO_GITHUB" in src: continue
    src = src.replace("from IPython.display import display", "display = print")
    t = time.time(); exec(compile(src, "cell", "exec"), ns); 
    if stop_at and stop_at in src:
        print(f"-- stopped after cell containing {stop_at!r}"); break
print("done")
