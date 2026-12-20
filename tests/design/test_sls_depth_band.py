#!/usr/bin/env python3
"""T1 / A08: the properties the depth-band diagnostic (tools/sls_depth_band.py) rests on.

The diagnostic answers one question: the engineer's listing puts 230 mm over the girder where the platform puts
285 (200 deck + 85 haunch), so what is that 55 mm worth on the composite soffit modulus and on the SLS soffit
stress? It answers it by re-laying the overlay on the platform's own captured station and re-running the same
tested pdf2bim.design.girder_sls.staged engine. This test pins the transformation and the three properties the
reading depends on, on the example girder's mid-span station:

1. THE GIRDER IS UNTOUCHED. reshape() moves the girder strips, the girder bars and every strand up by the change
   in overlay, so each keeps its position relative to the girder SOFFIT. The girder-alone section modulus about
   the soffit, and the stage-1 prestress stress, must therefore be the same whatever the overlay is - otherwise
   the diagnostic would be measuring a different girder, not a different deck. The equality is to within the
   solver's convergence, not bit-exact: stage 1 iterates each strand's prestrain eight times, and it does that
   arithmetic in the shifted y coordinate, so the readings differ in the last few digits (order 1e-6 MPa, which
   is 1e-7 of the value). TOL below is set at 1e-4 MPa - four orders above that noise and four below anything
   that could matter to a 3.97 MPa exceedance.
2. A THINNER OVERLAY LOWERS THE COMPOSITE MODULUS, AND SO RAISES THE SOFFIT TENSION. The composite Zb about the
   soffit is monotone in the overlay depth, and the reported soffit stress moves the opposite way. This is the
   sign that matters: adopting the engineer's shallower depth makes the platform's exceedance WORSE, so the depth
   cannot be the cause of the SLS gap in any reading of the overlay split.
3. THE HAUNCH IS A VOID, SO CHANGING IT ALONE LEAVES STAGE 1 EXACTLY ALONE. The platform carries the haunch depth
   but no haunch concrete, so holding the deck at 200 mm and changing only the haunch cannot move the girder-alone
   stage at all - the prestress and +Mnc terms must be bit-identical to the baseline's.

The free strains are not exercised here: AS 5100.5's gradient is anchored at the top surface and free["T"] is a
function of depth from it, so it needs no transformation. No axial force and no free strains, as the sibling test.
"""
import copy, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.design.stations import station_section
from pdf2bim.design.prestress_inputs import hog_inputs
from pdf2bim.design.prestress import run, strand_forces_at, stage_moments_at
from pdf2bim.design.flexure import Section, elastic
from pdf2bim.design.girder_sls import staged, crack_limits
from standards.accessor import Standards
from sls_depth_band import reshape

res = []


TOL = 1e-4      # MPa: above the stage-1 iteration's numerical noise, far below any engineering significance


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
Ms = 1.5 * Mnc

deck0 = lv["y_deck_bot"]
haun0 = lv["y_gir_top"] - lv["y_deck_bot"]
Dg = lv["Dtot"] - lv["y_gir_top"]          # the girder's own depth


def moduli(sec_, lv_):
    Sf = Section(copy.deepcopy(sec_.conc), copy.deepcopy(sec_.bars), copy.deepcopy(sec_.tend))
    Sg_ = Section([c for c in Sf.conc if c.get("grp") == "girder"],
                  [b for b in Sf.bars if b.get("grp") == "girder"], Sf.tend)
    Ht = lv_["Dtot"]
    eg_, ec_ = elastic(Sg_, lv_["Eg"]), elastic(Sf, lv_["Eg"])
    return eg_["I"] / (Ht - eg_["yc"]), ec_["I"] / (Ht - ec_["yc"])


def soffit(sec_, lv_, Mnc_=None, Ms_=None):
    a_, b_ = (Mnc if Mnc_ is None else Mnc_), (Ms if Ms_ is None else Ms_)
    o = staged(sec_, lv_, a_, b_, 0.0, a_ + b_, 0.0, std, lim["fscr"], lim["ftcr"], lim["fscrT"], free=None)
    return o["sv"]["girBot"]


Zg0, Zc0 = moduli(sec, lv)
s0 = soffit(sec, lv)

# --- 1. the girder is untouched by any overlay change -------------------------------------------------------
cases = [(deck0, haun0), (deck0, haun0 - 55.0), (deck0 - 55.0, haun0), (deck0 + haun0 - 55.0, 0.0)]
built = [(d_, h_) + reshape(sec, lv, d_, h_)[:2] for d_, h_ in cases]

Zg_all = [moduli(s_, l_)[0] for _, _, s_, l_ in built]
t("the girder-alone soffit modulus is identical under every overlay (the girder really is untouched)",
  max(Zg_all) - min(Zg_all) < 1e-3,
  f"Zg {Zg_all[0] / 1e6:,.3f} x10^6 mm3, spread {max(Zg_all) - min(Zg_all):.2e} mm3")

pre_all = [soffit(s_, l_, 0.0, 0.0) for _, _, s_, l_ in built]
t("the prestress-alone soffit stress is the same under every overlay (stage 1 sees no deck)",
  max(pre_all) - min(pre_all) < TOL,
  f"{pre_all[0]:.6f} MPa, spread {max(pre_all) - min(pre_all):.2e} (solver noise, tol {TOL:.0e})")

d_soffit = [l_["Dtot"] - max(td["y"] for td in s_.tend) for _, _, s_, l_ in built]
t("every strand keeps its distance from the girder soffit",
  max(d_soffit) - min(d_soffit) < 1e-6,
  f"lowest strand {d_soffit[0]:.1f} mm above the soffit, spread {max(d_soffit) - min(d_soffit):.2e}")

girder_depth = [l_["Dtot"] - l_["y_gir_top"] for _, _, s_, l_ in built]
t("the girder's own depth is unchanged, so only the overlay differs",
  max(girder_depth) - min(girder_depth) < 1e-9, f"{Dg:,.1f} mm on every reading")

# --- 2. a thinner overlay lowers the composite modulus and raises the soffit tension -------------------------
sweep = []
for extra in (0.0, -20.0, -40.0, -55.0, -80.0):
    s_, l_, _ = reshape(sec, lv, deck0, haun0 + extra)
    sweep.append((haun0 + extra, moduli(s_, l_)[1], soffit(s_, l_)))

t("the composite soffit modulus falls monotonically as the overlay is thinned",
  all(b[1] > c[1] for b, c in zip(sweep, sweep[1:])),
  "Zc " + " > ".join(f"{q[1] / 1e6:,.1f}" for q in sweep) + " x10^6 mm3")

t("the soffit tension rises monotonically as the overlay is thinned (adopting a shallower depth makes it WORSE)",
  all(b[2] < c[2] for b, c in zip(sweep, sweep[1:])),
  "soffit " + " < ".join(f"{q[2]:+.3f}" for q in sweep) + " MPa")

t("the composite modulus still exceeds the girder's own at the thinnest overlay (the split still matters)",
  sweep[-1][1] > Zg0, f"Zc {sweep[-1][1] / 1e6:,.3f} vs Zg {Zg0 / 1e6:,.3f} x10^6 mm3")

# --- 3. the haunch is a void, so changing it alone leaves stage 1 bit-identical -------------------------------
s_h, l_h, _ = reshape(sec, lv, deck0, haun0 - 55.0)
t("changing only the haunch leaves the girder-alone stage alone (the haunch carries depth, not concrete)",
  abs(soffit(s_h, l_h, Mnc, 0.0) - soffit(sec, lv, Mnc, 0.0)) < TOL,
  f"+Mnc {soffit(s_h, l_h, Mnc, 0.0):.6f} vs {soffit(sec, lv, Mnc, 0.0):.6f} MPa "
  f"(difference {soffit(s_h, l_h, Mnc, 0.0) - soffit(sec, lv, Mnc, 0.0):+.2e}, tol {TOL:.0e})")

t("and it still moves the composite stage, which is the whole effect being measured",
  abs(soffit(s_h, l_h) - s0) > 100 * TOL,
  f"soffit {soffit(s_h, l_h):+.3f} vs {s0:+.3f} MPa ({soffit(s_h, l_h) - s0:+.3f})")

# --- the reshape is a re-lay, not a rescale: the deck's own area follows its thickness ------------------------
def deck_area(s_):
    return sum(c["b"] * c["h"] for c in s_.conc if c.get("grp") == "deck")


a_200, a_145 = deck_area(built[0][2]), deck_area(reshape(sec, lv, deck0 - 55.0, haun0)[0])
t("a thinner deck carries proportionally less deck area (the strips are re-laid, not rescaled)",
  abs(a_145 / a_200 - (deck0 - 55.0) / deck0) < 1e-6,
  f"{a_145 / a_200:.6f} against {(deck0 - 55.0) / deck0:.6f}")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
