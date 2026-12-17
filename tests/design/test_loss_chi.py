#!/usr/bin/env python3
"""Where the ageing coefficient chi acts in the prestress-loss analysis, and where it does not (A24).

The A09 sensitivity study found that chi — `design.prestress_losses[chi]`, Assumed 0.8 under D-1 — changed neither
the effective strand stress nor the girder hog on any example bridge. That could have been a wiring defect, so it
was traced: chi is the ageing coefficient of the age-adjusted effective modulus, which belongs to a ONE-STEP
formulation. Every example bridge runs `meth = 1`, the detailed step-by-step method, which integrates creep over
time and therefore has no AEMM to age; there chi survives only in `differential_shrinkage` (the deck free strain
for the composite SLS check). In the simplified method it does act — on the curvature, hence the hog.

These tests pin that behaviour so the next person does not re-open it, and so a change that silently makes chi
matter (or stop mattering) fails here. They assert BEHAVIOUR, not a blessed value: no number below is a design
figure, and the standards entries behind them remain code-extracted-unverified."""
import copy, json, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from loss_sensitivity import _patch                                     # noqa: E402
from pdf2bim.geometry.bridge import build_geometry                      # noqa: E402
from pdf2bim.sections.girder import build_sections                      # noqa: E402
from pdf2bim.design.prestress_inputs import hog_inputs                  # noqa: E402
from pdf2bim.design.prestress import run, effective_prestrain           # noqa: E402
from standards.accessor import Standards                                # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


std = Standards()
doc = json.load(open(os.path.join(R, "projects/B12452/B12452.bridge.0.2.json")))
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)


def at(meth, chi):
    d = _patch(_patch(doc, "meth", meth), "chi", chi)
    H = hog_inputs(d, geo, S, "G01-02", std, allow_proposed=True)
    p = dict(H["p"])
    r = run(p, std)
    _, epe = effective_prestrain(r, p)
    hog = r["res"][-1]["hog"]
    return sum(epe) / len(epe) * p["Ep"], hog[len(hog) // 2], r.get("method"), p


# ---------------------------------------------------------------- the patch itself must bite
s8, h8, m8, p8 = at(1, 0.8)
t("the sensitivity patch reaches the analysis: chi arrives as given",
  abs(p8["chi"] - 0.8) < 1e-12, f"p['chi'] = {p8['chi']}")
t("every example bridge runs the detailed method, so that is what these tests pin",
  m8 == "detailed" and abs(p8["meth"] - 1) < 1e-12, f"method {m8}, meth {p8['meth']}")

# ---------------------------------------------------------------- detailed: chi acts on neither output
s5, h5, _, p5 = at(1, 0.5)
s10, h10, _, p10 = at(1, 1.0)
t("detailed method: chi reaches the inputs but does NOT change the effective strand stress",
  abs(p5["chi"] - 0.5) < 1e-12 and abs(p10["chi"] - 1.0) < 1e-12 and abs(s5 - s8) < 1e-6 and abs(s10 - s8) < 1e-6,
  f"{s5:,.2f} / {s8:,.2f} / {s10:,.2f} MPa at chi 0.5 / 0.8 / 1.0")
t("detailed method: chi does NOT change the hog either (no AEMM to age in a step-by-step integration)",
  abs(h5 - h8) < 1e-6 and abs(h10 - h8) < 1e-6, f"{h5:.3f} / {h8:.3f} / {h10:.3f} mm")

# ---------------------------------------------------------------- simplified: chi acts on the hog, not the strand
q5, g5, mq, _ = at(0, 0.5)
q8, g8, _, _ = at(0, 0.8)
q10, g10, _, _ = at(0, 1.0)
t("the simplified method is reachable (so the contrast below is a real one)", mq == "simplified", mq)
t("simplified method: chi DOES change the hog — it is not dead input, it belongs to the one-step formulation",
  abs(g5 - g10) > 1.0 and g5 > g8 > g10,
  f"{g5:.3f} / {g8:.3f} / {g10:.3f} mm at chi 0.5 / 0.8 / 1.0 — a {100 * (g5 - g10) / g8:.0f} % spread")
t("simplified method: chi does NOT change the effective strand stress either (it ages concrete, not steel)",
  abs(q5 - q8) < 1e-6 and abs(q10 - q8) < 1e-6, f"{q5:,.2f} MPa at every chi")

# ---------------------------------------------------------------- the two methods are not interchangeable
t("the two methods give materially different losses, so the method choice is itself an input that matters",
  abs(s8 - q8) / s8 > 0.1, f"detailed {s8:,.1f} vs simplified {q8:,.1f} MPa")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
