"""SB42 (42-S1-05) mid-span capacity WHAT-IF with the engineer's model reinforcement.
PROVENANCE: reinforcement rows 1-47 read from a user-supplied screenshot of the engineer's
'Define Pre-Tensioned Beam Reinforcement' table (section at 15.642 m). NOT read from the drawings,
NOT adopted into B12461-S1.bridge.0.2.json. Rows 1-64 included (rows 65+ not seen).
Deck bars (y>=1515 from soffit) are placed by depth below the engineer's deck top (1745).
Purpose: like-for-like test of the idealisation vs engineer Mu 19,675.7 / phiMu 15,723.2. Run: python3 tools/sb42_engineer_rebar_whatif.py
"""
import json, sys, collections, math
ROOT="/home/claude/pdf2bim-platform"; sys.path.insert(0, ROOT)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
import pdf2bim.design.girder_design as GD
import pdf2bim.design.flexure as FX
from standards.accessor import Standards
std=Standards()
doc=json.load(open(ROOT+"/projects/B12461-S1/B12461-S1.bridge.0.2.json"))
geo=build_geometry(doc, allow_proposed=True); S=build_sections(doc, geo, allow_proposed=True)
print("girders",list(S["girders"].keys()))
g="42-S1-05"
H=GD.hog_inputs(doc, geo, S, g, std, True); p=H["p"]; r=GD.hog_run(p, std)
st=GD.station_section(doc, geo, S, g, 0.5, True); F=GD.strand_forces_at(r, st["x_m"]*1000.0, None)
sec=st["section"]
print("x_m",st["x_m"],"L",p["L"],"dth",p["dth"],"dgap",p["dgap"],"beff",p["beff"],"fc",p["fc"],"fcd",p["fcd"],"Ec",p["Ec"],"Ed",p["Ed"],"Ap",p["Ap"],"mbl",p["mbl"],"Ep",p["Ep"],"ji",p["ji"],"bars",len(sec.bars))
for td in sec.tend:
    Fk=F[td["k_on"]]; td["epe"]=Fk*1e3/(td["A"]*td["E"]) if Fk>0 else 0.0
    td["fpb"]=td.get("fpb") or p["mbl"]*1e3/p["Ap"]
n0=len(sec.tend); sec.tend=[t for t in sec.tend if t["epe"]>0]
print("tendons",n0,"on",len(sec.tend))
by=collections.defaultdict(list)
for t in sec.tend: by[round(t["y"],1)].append(t)
top=min(c["y"]-c["h"]/2 for c in sec.conc); bot=max(c["y"]+c["h"]/2 for c in sec.conc)
print("section top",top,"bottom",bot)
for y in sorted(by): print(" y",y,"from soffit",round(bot-y,1),"n",len(by[y]),"epe",round(by[y][0]["epe"],5),"fpb",by[y][0]["fpb"],"E",by[y][0]["E"])
yc=sum(t["y"] for t in sec.tend)/len(sec.tend); print("strand centroid y from top",yc,"d from top-of-deck",yc)
print("deck groups:",sorted({(c['grp'],round(c['b'],1),c['fc']) for c in sec.conc if c['grp']=='deck'}))
u=FX.uls_bend(sec,std); print("RESULT Mu %.1f phi %.3f phiMu %.1f dn %.1f kuo %.4f gamma %.2f C %.0f"%(u["Mu"],u["phi"],u["phiMu"],u["dn"],u["kuo"],u["gamma"],u["C"]/1e3))
# engineer's reinforcement table rows 1-47 (screenshot; rows 48+ cut off). (x, y_from_soffit, dia)
R=[(-326,58,32),(326,58,32),(-336,160,24),(336,160,24),(-346,266,32),(346,266,32)]
R+=[(x,1462,12) for x in (-900,-750,-600,600,750,900)]
ys=[380.3732+150*i for i in range(7)]
xs=[362.268+15*i for i in range(7)]
R+=[(x,y,16) for x,y in zip(xs,ys)]+[(-x,y,16) for x,y in zip(xs,ys)]
R+=[(-1050,1462,12),(1050,1462,12),(1200,1462,12),(1350,1462,12)]
R+=[(x,1706,16) for x in (1350,1200,1050,900,750,600,450,300,150,0,-150,-300,-450,-600,-750,-900,-1050)]
# rows 48-64 from a second screenshot (section at 14.475 m): deck bars D16 at y 1574, rows 65+ still not seen
R+=[(x,1574,16) for x in (-1050,-900,-750,-600,-450,-300,-150,0,150,300,450,600,750,900,1050,1200,1350)]
print("rows",len(R))
topd=top; DECKTOP_ENG=1745.0
def mk(sel):
    out=[]
    for x,ys_,d in R:
        if not sel(ys_): continue
        y = (bot-ys_) if ys_<1515 else (top+DECKTOP_ENG-ys_)
        out.append({"y":y,"A":math.pi*d*d/4,"E":200000.0,"fsy":500.0,"grp":"eng_rebar"})
    return out
A_all=sum(b["A"] for b in mk(lambda y:True)); print("bar area total mm2",round(A_all))
A_ten=sum(b["A"] for b in mk(lambda y:y<1515)); print("girder bar area",round(A_ten))
E0=[(t["E"],t["epe"]) for t in sec.tend]
def run(label,bars,E,fpb,bil,blk):
    for t,(e0,ep) in zip(sec.tend,E0): t["E"]=E;t["fpb"]=fpb;t["epe"]=ep*e0/E;t["bil"]=bil
    if blk:
        FX.Coefficients.alpha2=lambda self,fc:max(0.67,min(0.85,1.0-0.003*fc)); FX.Coefficients.gamma=lambda self,fc:max(0.67,min(0.85,1.05-0.007*fc))
    else: FX.Coefficients.alpha2,FX.Coefficients.gamma=oa,og
    sec.bars=bars
    u=FX.uls_bend(sec,std); print(f"{label:58s} Mu {u['Mu']:.0f} phi {u['phi']:.3f} phiMu {u['phiMu']:.0f} dn {u['dn']:.1f} kuo {u['kuo']:.3f} resid {u['N_residual']:.1e}"); return u
oa,og=FX.Coefficients.alpha2,FX.Coefficients.gamma
print("engineer: Mu 19675.7  phi 0.799116 phiMu 15723.2 (report 15726)")
run("0 platform, no bars",[],195000,1860,False,False)
run("1 + eng girder bars only (rows 1-26,27-30 y<1515)",mk(lambda y:y<1515),195000,1860,False,False)
run("2 + all 47 rows",mk(lambda y:True),195000,1860,False,False)
run("3 = 2 + block coeff 0.85/1.05-0.007fc",mk(lambda y:True),195000,1860,False,True)
run("4 = 3 + eng strand 1695/205 e-p",mk(lambda y:True),205000,1695,True,True)
run("5 = 2 + eng strand only",mk(lambda y:True),205000,1695,True,False)
print("--- sensitivities on case 2 (bars, platform strand)")
full=list(sec.tend)
sec.tend=[t for t in full if round(t["y"])!=365]
run("6 = 2 without the 2 strands at 1435 (38 strands)",mk(lambda y:True),195000,1860,False,False)
sec.tend=full
for bw in (2873.3*0.9,2400.0):
    for c in sec.conc:
        if c["grp"]=="deck": c["b"]=bw
    run(f"7 = 2 with deck width {bw:.0f}",mk(lambda y:True),195000,1860,False,False)
