#!/usr/bin/env python3
"""A08: the two properties the SLS staging diagnostic (tools/sls_stress_split.py) rests on.

The diagnostic reports what the staging split and the effective prestress are worth at the soffit by re-running
pdf2bim.design.girder_sls.staged with one input changed. Both of its claims are closed forms in the uncracked
range, and this pins them on the example girder's mid-span station:

1. STAGING. Shifting moment from the girder-alone stage (Mnc, carried by the girder's own, smaller Zb) to the
   composite stage (Ms, carried by the larger composite Zb) lowers the soffit stress LINEARLY in the amount shifted.
   So "all on the girder alone" and "all on the composite section" really do bound the staging assumption, and the
   platform's split sits between them in proportion to Mnc. The per-kNm gradient is close to (1/Zg - 1/Zc) but not
   equal to it: the strands are bonded in the girder-alone stage, so stage 1 re-iterates each strand's prestrain to
   hold its stress at sp under prestress + Mnc, and that restraint is part of the shift. The test pins the exact
   engine behaviour (linearity and the bounds) and reports the gradient beside the section-modulus estimate rather
   than asserting they are the same.
2. PRESTRESS. Scaling every strand's effective prestress sp by a factor moves the soffit stress linearly, so the
   A09 loss band converts to MPa at the soffit by a single gradient.

All stresses are read from the uncracked strain plane (staged()'s "sv"), which is what the Cl 8.6.2.1 check uses,
so the properties hold whether or not a case exceeds f'ct.f. No axial force and no free strains.
"""
import copy, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.design.stations import station_section
from pdf2bim.design.prestress_inputs import hog_inputs
from pdf2bim.design.prestress import run, strand_forces_at, stage_moments_at
from pdf2bim.design.flexure import Section, elastic
from pdf2bim.design.girder_sls import staged, crack_limits
from standards.accessor import Standards

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


std = Standards()
doc = json.load(open(os.path.join(R, "projects/BR13A/BR13A.bridge.0.2.json")))
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)
g = "G2"
H = hog_inputs(doc, geo, S, g, std, allow_proposed=True)
p = H["p"]; r = run(p, std)
st = station_section(doc, geo, S, g, 0.5, allow_proposed=True)
sec = st["section"]
F = strand_forces_at(r, st["x_m"] * 1000.0)
fpb_tab = p["mbl"] * 1e3 / p["Ap"]
for td in sec.tend:
    td["sp"] = F[td["k_on"]] * 1e3 / td["A"]
    if td.get("fpb") is None:
        td["fpb"] = fpb_tab
sec.tend = [td for td in sec.tend if td["sp"] > 0]
mt = st["materials"]
lv = {"y_deck_bot": S["deck_thickness"], "y_gir_top": st["y_girder_top"], "Dtot": st["Dtot"],
      "Eg": mt["E_girder"], "Ed": mt["E_deck"], "fcg": mt["fc_girder"], "fcd": mt["fc_deck"],
      "fcp": mt.get("fcp_girder")}
lim = crack_limits(sec, std)
SM = stage_moments_at(r, st["x_m"] * 1000.0)
Mnc = SM["Msw"] + SM["Mwet"]
Ms = 1.5 * Mnc                     # a composite-stage moment of the same order; no axial force, no free strains
tot = Mnc + Ms


def soffit(Mnc_, Ms_, scale=None):
    s = sec
    if scale is not None:
        s = copy.deepcopy(sec)
        for td in s.tend:
            td["sp"] = td["sp"] * scale
    o = staged(s, lv, Mnc_, Ms_, 0.0, Mnc_ + Ms_, 0.0, std, lim["fscr"], lim["ftcr"], lim["fscrT"], free=None)
    return o["sv"]["girBot"], o


# the transformed moduli the two stages are divided by (the same forms girder_sls.staged builds)
Sfull = Section(copy.deepcopy(sec.conc), copy.deepcopy(sec.bars), copy.deepcopy(sec.tend))
Sg = Section([c for c in Sfull.conc if c.get("grp") == "girder"],
             [b for b in Sfull.bars if b.get("grp") == "girder"], Sfull.tend)
Eg, Ht = lv["Eg"], lv["Dtot"]
eg_, ec_ = elastic(Sg, Eg), elastic(Sfull, Eg)
Zg = eg_["I"] / (Ht - eg_["yc"])
Zc = ec_["I"] / (Ht - ec_["yc"])

s_split, o_split = soffit(Mnc, Ms)
s_allg, o_allg = soffit(tot, 0.0)
s_allc, o_allc = soffit(0.0, tot)

t("composite Zb exceeds the girder's own Zb at the soffit (why the split matters at all)", Zc > Zg,
  f"Zg {Zg / 1e6:,.3f} vs Zc {Zc / 1e6:,.3f} x10^6 mm3 ({100 * (Zc / Zg - 1):+.1f} %)")

# shift a fraction of the total moment from the composite stage to the girder-alone stage
sh = [(f, soffit(f * tot, (1 - f) * tot)[0]) for f in (0.0, 0.25, 0.5, 0.75, 1.0)]
grad = [(b[1] - a_[1]) / ((b[0] - a_[0]) * tot) for a_, b in zip(sh, sh[1:])]
t("the soffit stress is linear in how much of the total moment is carried by the girder alone",
  max(grad) - min(grad) < 1e-9,
  f"gradient {1e3 * sum(grad) / len(grad):+.6f} MPa per 1,000 kNm shifted, spread {1e3 * (max(grad) - min(grad)):.2e}")

t("that gradient is of the order of (1/Zg - 1/Zc) but not equal to it (the bonded strands restrain the shift)",
  0.5 < (sum(grad) / len(grad)) / (1e6 * (1 / Zg - 1 / Zc)) < 2.0,
  f"engine {1e3 * sum(grad) / len(grad):+.4f} vs section moduli {1e9 * (1 / Zg - 1 / Zc):+.4f} MPa per 1,000 kNm")

t("the platform's split lies between the two bounds", s_allc < s_split < s_allg,
  f"{s_allc:.3f} < {s_split:.3f} < {s_allg:.3f} MPa")

t("the platform's split sits above the composite-only bound in proportion to Mnc",
  abs((s_split - s_allc) - Mnc * sum(grad) / len(grad)) < 1e-6,
  f"{s_split - s_allc:.6f} MPa against Mnc {Mnc:,.1f} kNm x the gradient")

# prestress: linear in sp while uncracked, so one gradient converts the A09 band to MPa at the soffit
f_lo, f_hi = 0.98, 1.02
s_lo = soffit(Mnc, Ms, scale=f_lo)[0]
s_hi = soffit(Mnc, Ms, scale=f_hi)[0]
mid = (s_lo + s_hi) / 2
t("the soffit stress is linear in the effective prestress (so a loss band converts by one gradient)",
  abs(mid - s_split) < 1e-6, f"mean of +/-2 % {mid:.6f} vs baseline {s_split:.6f} MPa")

t("more effective prestress lowers the soffit tension", s_hi < s_split < s_lo,
  f"{s_hi:.3f} < {s_split:.3f} < {s_lo:.3f} MPa over -2 % to +2 % on sp")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
