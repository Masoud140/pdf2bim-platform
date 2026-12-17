"""SB01 (B12452 G01-02) mid-span capacity WHAT-IF with the engineer's model reinforcement.
PROVENANCE: reinforcement rows 1-60 (complete) read from the user's screenshots of the engineer's
'Define Pre-Tensioned Beam Reinforcement' table (section at 16.75 m of 33.5 m). NOT read from the
drawings and NOT adopted into B12452.bridge.0.2.json. Bars placed by height above the soffit.
Compare engineer Mu 21,518.3 / phiMu 17,214.7. Run: python3 tools/sb01_engineer_rebar_whatif.py
"""
import json, sys, math, collections
ROOT="/home/claude/pdf2bim-platform"; sys.path.insert(0, ROOT)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
import pdf2bim.design.girder_design as GD
import pdf2bim.design.flexure as FX
from standards.accessor import Standards
std=Standards()
doc=json.load(open(ROOT+"/projects/B12452/B12452.bridge.0.2.json"))
geo=build_geometry(doc, allow_proposed=True); S=build_sections(doc, geo, allow_proposed=True)
g="G01-02"
H=GD.hog_inputs(doc, geo, S, g, std, True); p=H["p"]; r=GD.hog_run(p, std)
st=GD.station_section(doc, geo, S, g, 0.5, True); F=GD.strand_forces_at(r, st["x_m"]*1000.0, None)
sec=st["section"]
fpb_tab=p["mbl"]*1e3/p["Ap"]
for td in sec.tend:
    Fk=F[td["k_on"]]; td["epe"]=Fk*1e3/(td["A"]*td["E"]) if Fk>0 else 0.0
    if td.get("fpb") is None: td["fpb"]=fpb_tab
sec.tend=[t for t in sec.tend if t["epe"]>0]
top=min(c["y"]-c["h"]/2 for c in sec.conc); bot=max(c["y"]+c["h"]/2 for c in sec.conc)
print("x_m",st["x_m"],"section top",top,"bottom",bot,"strands",len(sec.tend),"beff",p["beff"])
R=[(-350,65,28),(350,65,28),(-350,165,24),(350,165,24),(-350,265,28),(350,265,28)]
R+=[(x,1475,12) for x in (-900,-750,-600,600,750,900)]
R+=[(x,1556,12) for x in range(1050,-1051,-150)]
R+=[(x,1669,12) for x in range(1050,-1051,-150)]
R+=[(-1050,1470,12),(1052,1470,12)]
for ys,x in ((415,370),(565,385),(715,395),(865,410),(1015,420),(1165,435),(1315,450)):
    R+=[(-x,ys,16),(x,ys,16)]
R+=[(-175,60,24),(175,60,24)]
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
print("engineer: Mu 21518.3  phiMu 17214.7")
run("0 platform, no bars",[],195000,fpb_tab,False,False)
run("1 + eng girder bars only (ys<1515)",mk(lambda y:y<1515),195000,fpb_tab,False,False)
run("2 + all 60 rows",mk(lambda y:True),195000,fpb_tab,False,False)
run("3 = 2 + engineer strand 1695/205 e-p",mk(lambda y:True),205000,1695,True,False)
print("--- subsets by evidence (DRG 0654 section crop supplied by the owner shows G3/G4/G5 N28/N24/N28 at 65/165/265 and G7 N16 @150 in the webs)")
run("A bottom 6 bars only (G3/G4/G5 at 65/165/265)",mk(lambda y:y in (65,165,265)),195000,fpb_tab,False,False)
run("B A + webs N16 (heights from his table)",mk(lambda y:y in (65,165,265) or 400<y<1400),195000,fpb_tab,False,False)
run("C B + his 2xD24 at 60 (not seen on the crop)",mk(lambda y:y<1400),195000,fpb_tab,False,False)
