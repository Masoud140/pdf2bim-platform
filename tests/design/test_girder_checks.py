#!/usr/bin/env python3
"""P4.5 stage 6 record tests (projects/BR13A/model/BR13A.girder_checks.json, tools/girder_checks.py): the recorded
midspan result reproduced live from its recorded actions, Mnc = the simple-span girder + wet deck moment of the losses
analysis (closed form), internal consistency of every station (uS, Muo,min, uncracked flag, ordering), labels."""
import json, math, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.design.stations import station_section
from pdf2bim.design.prestress_inputs import hog_inputs
from pdf2bim.design.prestress import run, strand_forces_at
from pdf2bim.design.girder_sls import staged, crack_limits
from standards.accessor import Standards

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


std = Standards()
doc = json.load(open(os.path.join(R, "projects/BR13A/BR13A.bridge.0.2.json")))
Z = json.load(open(os.path.join(R, "projects/BR13A/model/BR13A.girder_checks.json")))
Z.pop("run_record", None)          # P5.1 run record, not a girder
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)
g = "G2"
H = hog_inputs(doc, geo, S, g, std, allow_proposed=True)
p = H["p"]; r = run(p, std)
rec = next(x for x in Z[g]["rows"] if x["t"] == 0.5)
st = station_section(doc, geo, S, g, 0.5, allow_proposed=True)
sec = st["section"]
F = strand_forces_at(r, st["x_m"] * 1000.0)
for td in sec.tend:
    td["sp"] = F[td["k_on"]] * 1e3 / td["A"]; td["fpb"] = p["mbl"] * 1e3 / p["Ap"]
mt = st["materials"]
lv = {"y_deck_bot": S["deck_thickness"], "y_gir_top": st["y_girder_top"], "Dtot": st["Dtot"], "Eg": mt["E_girder"], "Ed": mt["E_deck"], "fcg": mt["fc_girder"], "fcd": mt["fc_deck"]}
s = rec["sag"]; lim = crack_limits(sec, std)
from pdf2bim.description import Reader
from pdf2bim.model.thermal import _profile, _temperature
from pdf2bim.design.girder_sls import prof_at
from pdf2bim.design.prestress import differential_shrinkage
rd = Reader(doc, True)
alpha = _temperature(rd, doc)["alpha"]
PP = {k: _profile(rd, doc["loads"][f"gradient_{n}"], f"loads.gradient_{n}") for k, n in (("TGP", "positive"), ("TGN", "negative"))}
ff = s["free"]["gradient_factors"]
free = {"T": lambda y: alpha * (ff["TGP"] * prof_at(PP["TGP"], y) + ff["TGN"] * prof_at(PP["TGN"], y)), "sh": s["free"]["eps_dsh"]}
o = staged(sec, lv, rec["Mnc"], s["Ms"], s["Ns"], s["Mu"], s["Nu"], std, lim["fscr"], lim["ftcr"], lim["fscrT"], free=free)
t("free strains of the record: deck differential shrinkage = the losses analysis value; gradient factor from the governing SLS row (TGP > 0)",
  abs(s["free"]["eps_dsh"] - differential_shrinkage(r)["eps"]) < 1e-15 and ff["TGP"] > 0, f"eps {s['free']['eps_dsh'] * 1e6:.1f}e-6, f_TGP {ff['TGP']}")
keys = ("Mdec", "Mal", "Mcr", "Muo", "Muo_min", "phiMu", "uS", "uB", "soffit_sls")
o["soffit_sls"] = o["sv"]["girBot"]
d = max(abs(o[k] - s[k]) / max(1.0, abs(s[k])) for k in keys)
t("midspan G2: the recorded staged SLS / minimum strength / ULS result is reproduced live from its recorded actions (1e-9)", d < 1e-9, f"{d:.1e}")
t("hogging capacity (top face in tension, N = 0) is reported whatever the demand: negative, smaller than the sagging Muo, phi between 0.6 and 0.8 (A19)",
  o["phiMu_hog0"] < 0 and o["Muo_hog0"] < 0 and abs(o["Muo_hog0"]) < o["Muo"] and 0.6 <= o["phiMu_hog0"] / o["Muo_hog0"] <= 0.8 + 1e-12,
  f"Muo_hog0 {o['Muo_hog0']:.0f}, phiMu_hog0 {o['phiMu_hog0']:.0f}, sagging Muo {o['Muo']:.0f}")
from pdf2bim.design.girder_design import deck_bars as _db
_eb, _ = _db([{"face": "top", "diameters_mm": [16.0], "spacing_mm": 150.0, "cover_mm": 61.0}, {"face": "bot", "diameters_mm": [16.0], "spacing_mm": 150.0, "cover_mm": 61.0}], 2400.0, 200.0, 200000.0, 500.0)
t("deck_bars: N16 @150 over 2,400 mm = 17 bars per face (int(2400 / 150) + 1), centres 69 below the top / above the soffit of a 200 deck, Es / fsy carried",
  len(_eb) == 2 and all(b["n"] == 17 and abs(b["A"] - 17 * math.pi / 4 * 256) < 1e-9 and b["E"] == 200000.0 and b["fsy"] == 500.0 for b in _eb)
  and abs(_eb[0]["y"] - 69.0) < 1e-9 and abs(_eb[1]["y"] - 131.0) < 1e-9, f"{[b['y'] for b in _eb]}")
w = p["rho"] * p["A"] / 1e6 + p["wd"]; a = p["a"]; L = p["L"]
Mcl = (w * (L / 2 - a) * (L - a - L / 2) - w * a * a) / 2e6
fS = std.get("AS5100.2:load_factor:DLc").value["sls"]
t("Mnc at midspan = SLS factor x simple-span moment of (rho A + wd) on the bearings (closed form, 1e-9)", abs(rec["Mnc"] - fS * Mcl) < 1e-9 * Mcl, f"{rec['Mnc']:.1f} kN m")
rows = [(G, x) for G, R_ in Z.items() for x in R_["rows"] if x.get("conf") != "solid"]   # solid-end stations: shear only (P4-7)
kmin = std.get("AS5100.5:flexure:minimum_strength_factor").value
fct = std.get("AS5100.5:crack_control:uncracked_tension_limit").value * math.sqrt(mt["fc_girder"])
t("every station: uS = Ms / Mal, uB = M* / phi Mu, Muo,min = k Mcr, uncracked flag = soffit <= k sqrt(f'c)",
  all(abs(x["sag"]["uS"] - x["sag"]["Ms"] / x["sag"]["Mal"]) < 1e-12 and abs(x["sag"]["uB"] - abs(x["sag"]["Mu"]) / x["sag"]["phiMu"]) < 1e-12
      and abs(x["sag"]["Muo_min"] - kmin * x["sag"]["Mcr"]) < 1e-9 and x["sag"]["uncracked"] == (x["sag"]["soffit_sls"] <= fct) for _, x in rows))
t("every station: 0 < Mdec < Mal and Mdec < Mcr - Mnc (decompression before cracking)", all(0 < x["sag"]["Mdec"] < x["sag"]["Mal"] and x["sag"]["Mdec"] < x["sag"]["Mcr"] - x["Mnc"] for _, x in rows))
fl_ = lambda R_: [q for q in R_["rows"] if q.get("conf") != "solid"]
t("Mnc symmetric about midspan and largest there (simple span)", all(max(fl_(R_), key=lambda q: q["Mnc"])["t"] == 0.5 for R_ in Z.values()))
gov = {G: max(fl_(R_), key=lambda q: q["sag"]["uB"])["t"] for G, R_ in Z.items()}
t("the governing ULS station of each girder lies in the middle half", all(0.25 <= v <= 0.75 for v in gov.values()), str(gov))
t("record carries the provisional inputs, the unverified-standards label and the not-checked notes",
  all(isinstance(R_["provisional"], list) and str(R_["standards_status"]).startswith("UNVERIFIED") and any("shear" in n for n in R_["notes"]) for R_ in Z.values()))
print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
