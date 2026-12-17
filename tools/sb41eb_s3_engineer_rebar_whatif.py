"""SB41 EB span 3 (B12460-S3, 41A-S3-04) mid-span capacity WHAT-IF with the engineer's model reinforcement.
PROVENANCE: reinforcement rows 1-58 (complete) read from the user's screenshots of the engineer's
'Define Pre-Tensioned Beam Reinforcement' table (section 12.443 m of 24.886 m). NOT read from the drawings and
NOT adopted into the description. Bars placed by height above the soffit.
Compare engineer Mu 17,156.8 (with axial -92.73 kN) / phiMu 13,725.5 (report 13,725). Run: python3 tools/sb41eb_s3_engineer_rebar_whatif.py
"""
import json, sys, math, collections
ROOT="/home/claude/pdf2bim-platform"; sys.path.insert(0, ROOT)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
import pdf2bim.design.girder_design as GD
import pdf2bim.design.flexure as FX
from standards.accessor import Standards
std=Standards()
doc=json.load(open(ROOT+"/projects/B12460-S3/B12460-S3.bridge.0.2.json"))
geo=build_geometry(doc, allow_proposed=True); S=build_sections(doc, geo, allow_proposed=True)
g="41A-S3-04"
H=GD.hog_inputs(doc, geo, S, g, std, True); p=H["p"]; r=GD.hog_run(p, std)
st=GD.station_section(doc, geo, S, g, 0.5, True); F=GD.strand_forces_at(r, st["x_m"]*1000.0, None)
sec=st["section"]
fpb_tab=p["mbl"]*1e3/p["Ap"]
for td in sec.tend:
    Fk=F[td["k_on"]]; td["epe"]=Fk*1e3/(td["A"]*td["E"]) if Fk>0 else 0.0
    if td.get("fpb") is None: td["fpb"]=fpb_tab
sec.tend=[t for t in sec.tend if t["epe"]>0]
top=min(c["y"]-c["h"]/2 for c in sec.conc); bot=max(c["y"]+c["h"]/2 for c in sec.conc)
print("L",p["L"],"x_m",st["x_m"],"section top",top,"bottom",bot,"strands",len(sec.tend),"beff",p["beff"])
R=[(sx*x,y,24) for y,x in ((58,326),(160,336),(266,346)) for sx in (-1,1)]
R+=[(x,1462,12) for x in (-900,-750,-600,600,750,900)]
R+=[(x,1574,16) for x in range(900,-901,-150)]
R+=[(x,1669,16) for x in range(900,-901,-150)]
for i in range(7):
    R+=[(362.268+15*i,380.3732+150*i,16),(-(362.268+15*i),380.3732+150*i,16)]
R+=[(1050,1462,12),(-1050,1462,12),(1050,1574,16),(1050,1669,16),(-1050,1574,16),(-1050,1669,16)]
print("rows",len(R))
def mk(sel):
    return [{"y":bot-ys,"A":math.pi*d*d/4,"E":200000.0,"fsy":500.0,"grp":"eng_rebar"} for x,ys,d in R if sel(ys)]
print("bar area all %.0f  girder(<1515) %.0f"%(sum(b["A"] for b in mk(lambda y:True)),sum(b["A"] for b in mk(lambda y:y<1515))))
E0=[(t["E"],t["epe"]) for t in sec.tend]; oa,og=FX.Coefficients.alpha2,FX.Coefficients.gamma
def run(label,bars,E,fpb,bil,blk):
    for t,(e0,ep) in zip(sec.tend,E0): t["E"]=E;t["fpb"]=fpb;t["epe"]=ep*e0/E;t["bil"]=bil
    if blk:
        FX.Coefficients.alpha2=lambda self,fc:max(0.67,min(0.85,1.0-0.003*fc)); FX.Coefficients.gamma=lambda self,fc:max(0.67,min(0.85,1.05-0.007*fc))
    else: FX.Coefficients.alpha2,FX.Coefficients.gamma=oa,og
    sec.bars=bars; u=FX.uls_bend(sec,std)
    print(f"{label:55s} Mu {u['Mu']:.0f} phi {u['phi']:.3f} phiMu {u['phiMu']:.0f} dn {u['dn']:.1f} kuo {u['kuo']:.3f} resid {u['N_residual']:.1e}"); return u
print("engineer: Mu 17156.8  phiMu 13725.5  (platform recorded Muo 14,877 / phiMu 11,852)")
run("0 platform, no bars",[],195000,fpb_tab,False,False)
run("1 + eng girder bars only (ys<1515)",mk(lambda y:y<1515),195000,fpb_tab,False,False)
run("2 + all 58 rows",mk(lambda y:True),195000,fpb_tab,False,False)
run("3 = 2 + engineer strand 1695/205 e-p",mk(lambda y:True),205000,1695,True,False)
