import json, sys, pickle, numpy as np
R="/home/claude/pdf2bim-platform"; sys.path.insert(0,R)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.model.substructure import build_integrated
from pdf2bim.design.girder_design import _element_ends
from standards.accessor import Standards
std=Standards()
P,pk,girder=sys.argv[1:4]
d=json.load(open(R+"/"+P)); geo=build_geometry(d, allow_proposed=True); S=build_sections(d, geo, allow_proposed=True)
M=build_integrated(d, geo, S, std, allow_proposed=True)
CA=pickle.load(open(pk,"rb"))["CA"]
gg=next(g for g in geo["girders"] if g["id"]==girder)
print({k:v for k,v in gg.items() if isinstance(v,(int,float,str))})
ends=_element_ends(CA,M,geo,girder); ends.sort()
L=max(e[0] for e in ends); print("node chainage range",min(e[0] for e in ends),L)
xm=0.5*(min(e[0] for e in ends)+L)
pr=CA["primitives"]["prim"]
def at(vec):
    lo=max((q for q in ends if q[0]<=xm),key=lambda q:q[0]); hi=min((q for q in ends if q[0]>=xm),key=lambda q:q[0])
    a,b=vec[lo[1]],vec[hi[1]]
    w=0 if hi[0]==lo[0] else (xm-lo[0])/(hi[0]-lo[0]); return a+(b-a)*w
out={}
for k,v in pr.items():
    for key,vec in v.items():
        if key in ("state",): continue
        try: out[f"{k}.{key}"]=float(at(np.asarray(vec,float)))
        except Exception as e: pass
for k,x in out.items():
    if abs(x)>1: print(f"{k:14s}{x:12.1f}")
json.dump(out,open(pk.replace(".pkl",".mid.json"),"w"))
