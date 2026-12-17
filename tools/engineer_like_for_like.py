"""Like-for-like capacity comparison: the platform run with the ENGINEER'S inputs as read from the owner's design-software snapshots
(his tendons, his whole reinforcement table incl. deck bars, his strand property fpb 1,695 / E 205 elastic-plastic) against his printed results.
Not adopted into the descriptions. SB42: his tendon table has 38 tendons (no row A at 1,435): the 2 row A strands are removed here.
Mid-span, N = 0 (his SB41 run carries N* = -92.7 kN, not modelled). Sagging: flexure.uls_bend. Hogging (top face in tension): nm.mu_at_n(face='bot').
Run: python3 tools/engineer_like_for_like.py   (about 4 minutes: three prestress-loss runs)"""
import sys, io, contextlib, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, R)
from pdf2bim.design.flexure import Section, Coefficients
from pdf2bim.design.nm import mu_at_n
CASES = [("SB01 G01-02", "tools/sb01_engineer_rebar_whatif.py", (21518.3, 17214.7, -4057.0), False),
         ("SB41 EB 41A-S3-04", "tools/sb41eb_s3_engineer_rebar_whatif.py", (17156.8, 13725.5, -5328.8), False),
         ("SB42 42-S1-05", "tools/sb42_engineer_rebar_whatif.py", (19675.7, 15723.2, -5519.65), True)]
print(f"{'bridge':20s} {'quantity':22s} {'platform':>10s} {'engineer':>10s} {'diff':>7s}")
for name, f, (mu_e, pmu_e, hog_e), drop_rowA in CASES:
    src = open(os.path.join(R, f)).read().split("E0=[(t")[0]
    ns = {"__name__": "x"}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(src, ns)
    sec, std, FX, mk = ns["sec"], ns["std"], ns["FX"], ns["mk"]
    K = Coefficients(std)
    if drop_rowA:
        sec.tend = [t for t in sec.tend if round(t["y"]) != 365]
    sig = sum(t["epe"] * t["E"] for t in sec.tend) / len(sec.tend)
    for t in sec.tend:                                   # his strand property: same force, E 205 000, fpb 1 695, elastic-plastic
        ep = t["epe"] * t["E"] / 205000.0
        t["E"], t["fpb"], t["epe"], t["bil"] = 205000.0, 1695.0, ep, True
    bars = mk(lambda y: True)
    sec.bars = bars
    u = FX.uls_bend(sec, std)
    Su = Section([dict(c, e0=0.0) for c in sec.conc], [dict(b, e0=0.0) for b in bars], [dict(t) for t in sec.tend])
    rh = mu_at_n(Su, std, 0.0, "bot", 0.0)
    hog = K.phi(rh["kuo"]) * rh["M"] / 1e6
    for q, a, b in (("sagging Mu (kNm)", u["Mu"], mu_e), ("sagging phiMu (kNm)", u["phiMu"], pmu_e), ("hogging phiMu (kNm)", hog, hog_e)):
        print(f"{name:20s} {q:22s} {a:10.0f} {b:10.0f} {100 * (abs(a) / abs(b) - 1):+6.1f}%")
    print(f"{name:20s} strands {len(sec.tend)}, bars {len(bars)} ({sum(b['A'] for b in bars):.0f} mm2), platform mean effective strand stress {sig:.0f} MPa")
