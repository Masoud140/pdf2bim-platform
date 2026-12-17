import json, sys, pickle
R="/home/claude/pdf2bim-platform"; sys.path.insert(0,R)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.model.substructure import build_integrated
from pdf2bim.model.combinations import combined_actions
from standards.accessor import Standards
std=Standards()
P=sys.argv[1]
d=json.load(open(R+"/"+P)); geo=build_geometry(d, allow_proposed=True); S=build_sections(d, geo, allow_proposed=True)
M=build_integrated(d, geo, S, std, allow_proposed=True)
CA=combined_actions(d, geo, S, M, std, allow_proposed=True)
pickle.dump({"CA":CA},open(sys.argv[2],"wb"))
prim=CA["primitives"]
print("CA keys",list(CA.keys())); print("prim keys",list(prim.keys())[:40])
for k,v in list(prim.items())[:6]:
    print(k, type(v).__name__, (list(v.keys())[:8] if isinstance(v,dict) else None))
print("names",len(CA["names"]), CA["names"][:5])
