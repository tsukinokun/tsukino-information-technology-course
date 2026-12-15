# すべての図版を生成し、本文に <Fig> を入れる。`python scripts/figures/build.py`
import importlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
mods = sorted(f[:-3] for f in os.listdir(os.path.dirname(__file__)) if f.startswith("p") and f.endswith(".py"))
for m in mods:
    importlib.import_module(m)
print("figures:", len(os.listdir(os.path.join(os.path.dirname(__file__), "..", "..", "content", "figures"))))
