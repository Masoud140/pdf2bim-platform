"""Hogging (top face in tension) ULS capacity at mid-span for SB01 G01-02, SB41 EB 41A-S3-04, SB42 42-S1-05, N = 0, strands at their effective prestrain.
Part 1: bars from the descriptions (girder bars + deck bars N16 @150 over beff, description deck_bars). Part 2: the engineer's whole bar table (what-if tools).
Engineer hogging phiMu: SB01 4,057, SB41 EB 5,328.8 (output RTF), SB42 5,519.7 (plot, rows 48+ of his table unseen). Uses nm.mu_at_n(face="bot"). WHAT-IF / check, not wired into girder_checks yet.
Run: python3 tools/hog_capacity_check.py"""
print('--- part 1: bars from the descriptions')
import json, sys
ROOT="/home/claude/pdf2bim-platform"; sys.path.insert(0, ROOT)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
import pdf2bim.design.girder_design as GD
from pdf2bim.design.flexure import Section, Coefficients
from pdf2bim.design.nm import mu_at_n
from standards.accessor import Standards
std=Standards(); K=Coefficients(std)
ENG={"G01-02":4057,"41A-S3-04":5328.8,"42-S1-05":5519.65}
for P,g in (("projects/B12452/B12452.bridge.0.2.json","G01-02"),("projects/B12460-S3/B12460-S3.bridge.0.2.json","41A-S3-04"),("projects/B12461-S1/B12461-S1.bridge.0.2.json","42-S1-05")):
    doc=json.load(open(ROOT+"/"+P)); geo=build_geometry(doc, allow_proposed=True); S=build_sections(doc, geo, allow_proposed=True)
    H=GD.hog_inputs(doc, geo, S, g, std, True); p=H["p"]; r=GD.hog_run(p, std)
    st=GD.station_section(doc, geo, S, g, 0.5, True); F=GD.strand_forces_at(r, st["x_m"]*1000.0, None); sec=st["section"]
    for td in sec.tend:
        Fk=F[td["k_on"]]; td["epe"]=Fk*1e3/(td["A"]*td["E"]) if Fk>0 else 0.0
        td["fpb"]=td.get("fpb") or p["mbl"]*1e3/p["Ap"]
    sec.tend=[t for t in sec.tend if t["epe"]>0]
    T=doc["superstructure"]["supert_types"][0]
    bm=doc["materials"]["reinforcement"]["rows"][0]["cells"]
    faces=[{"face":r_["cells"]["face"],"diameters_mm":[r_["cells"]["diameter"]],"spacing_mm":r_["cells"]["spacing"],"cover_mm":r_["cells"]["cover"]} for r_ in T["deck_bars"]["rows"]]
    tD=sec.conc and None
    out={}
    for label,deckb in (("girder bars only",False),("+ deck bars (description N16@150, beff)",True)):
        bars=[dict(b,e0=0.0) for b in sec.bars]
        if deckb:
            slab=[c for c in sec.conc if c["grp"]=="deck"]; tdk=max(c["y"]+c["h"]/2 for c in slab)
            eb,_=GD.deck_bars(faces,p["beff"],tdk,float(bm["Es"]),float(bm["fsy"])); bars+= [dict(b,e0=0.0) for b in eb]
        Su=Section([dict(c,e0=0.0) for c in sec.conc],bars,[dict(t) for t in sec.tend])
        rr=mu_at_n(Su,std,0.0,"bot",0.0)
        if not rr: out[label]=None; continue
        ph=K.phi(rr["kuo"]); out[label]=(rr["M"]/1e6,ph,ph*rr["M"]/1e6,rr["kuo"])
    print(g,"engineer hog phiMu",ENG[g]); 
    for k,v in out.items(): print("   ",k, None if v is None else "Mu %.0f phi %.3f phiMu %.0f kuo %.3f"%v)
print('--- part 2: the engineer bar table (his deck bars included)')
import sys
sys.path.insert(0,"/home/claude/pdf2bim-platform")
from pdf2bim.design.flexure import Section, Coefficients
from pdf2bim.design.nm import mu_at_n
ENG={"sb01":("tools/sb01_engineer_rebar_whatif.py",4057.0),"sb41":("tools/sb41eb_s3_engineer_rebar_whatif.py",5328.8),"sb42":("tools/sb42_engineer_rebar_whatif.py",5519.65)}
for k,(f,eng) in ENG.items():
    src=open("/home/claude/pdf2bim-platform/"+f).read().split("E0=[(t")[0]
    ns={"__name__":"x"}; import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): exec(src,ns)
    sec=ns["sec"]; std=ns["std"]; K=Coefficients(std)
    # SB42 tool's mk places deck bars by his deck top; others by soffit; use mk for all rows
    bars=[dict(b,e0=0.0) for b in ns["mk"](lambda y:True)]
    Su=Section([dict(c,e0=0.0) for c in sec.conc],bars,[dict(t) for t in sec.tend])
    rr=mu_at_n(Su,std,0.0,"bot",0.0); ph=K.phi(rr["kuo"])
    print(k,"engineer hog phiMu",eng,"| platform with his full bar table: Mu %.0f phiMu %.0f kuo %.3f"%(rr["M"]/1e6,ph*rr["M"]/1e6,rr["kuo"]))
