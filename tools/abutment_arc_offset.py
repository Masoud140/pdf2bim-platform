"""SB42 abutment A: how far the middle bearings sit off the straight support line (A16).
Inputs (Direct, in the B12461-S1 description, alignment.support_lines A): end bearings B18 (330954.427, 6244934.161) and B14 (330948.315, 6244942.11), 0301 table 2; arc R 154.089 on the bearing CL, 0300 plan.
Calculated: sagitta of the arc over the chord at each girder bearing. Sign (towards or away from the span) not taken from the drawing: only the size is used."""
import json,sys,math,numpy as np
sys.path.insert(0,"/home/claude/pdf2bim-platform")
from pdf2bim.geometry.bridge import build_geometry
d=json.load(open("projects/B12461-S1/B12461-S1.bridge.0.2.json"))
geo=build_geometry(d,allow_proposed=True)
B18=np.array([330954.427,6244934.161]); B14=np.array([330948.315,6244942.11]); R=154.089
m=(B18+B14)/2; c=np.linalg.norm(B14-B18); h=math.sqrt(R*R-(c/2)**2)
n=np.array([-(B14-B18)[1],(B14-B18)[0]])/c
# the two candidate centres; pick the one on the side of the structure (towards B, i.e. along girder direction chord_bearing)
g0=geo["girders"][0]; t=np.array(g0["unit_t"])
cands=[m+n*h,m-n*h]
C=min(cands,key=lambda x:np.dot(x-m,t)*-1)   # centre on the span side? test both
print("sagitta",R-h,"chord",c)
for C in cands:
    print("centre",C,"dot t",np.dot(C-m,t))
print("----")
u=(B14-B18)/c
for g in geo["girders"]:
    if not g["id"].startswith("42-S1"): continue
    P=np.array([g["bearing_A"]["E"],g["bearing_A"]["N"]])
    x=float(np.dot(P-m,u)); s=math.sqrt(R*R-x*x)-h    # arc is s metres beyond the chord on the centre side
    L=g["chord_length_bearings"]
    print(g["id"],f"x {x:+.2f} m  arc offset {s*1000:+.1f} mm  L {L:.3f}  dM/M max {2*s/L*100:.2f}%  dL/L {s/L*100:.2f}%")
