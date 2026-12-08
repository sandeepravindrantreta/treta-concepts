import sys, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
targets = {"burnt": "burnt-ridge", "pyi": "pyi", "wood": "woodcraft", "htk": "historic-timekeepers"}
for mod in (sys.argv[1:] or targets):
    m = importlib.import_module(mod)
    out = f"/home/claude/prototypes/{targets[mod]}/index.html"
    open(out, "w").write(m.build())
    print("wrote", out)
