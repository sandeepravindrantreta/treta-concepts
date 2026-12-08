import sys, importlib, os
M={"rts":"running-tree","stuart":"stuart-marine","hecks":"hecks-cider","paradis":"paradis-honey","whip":"aussie-whip-maker","walkley":"walkley-clogs"}
for k in sys.argv[1:]:
    m=importlib.import_module(k); d=f"/home/claude/prototypes/{M[k]}"; os.makedirs(d,exist_ok=True)
    h=m.build(); open(d+"/index.html","w").write(h); print(M[k], len(h)//1024, "KB")
