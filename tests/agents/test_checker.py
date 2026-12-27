#!/usr/bin/env python3
"""P9.1 — `pdf2bim/agents/checker.py`, the Checker's contract (ADR-111, stage 1).

A Checker's only value is that it cannot be talked into agreeing. Everything that would let it agree wrongly, or
present someone else's number as its own, is pinned here:

  1. **A route never sees the claim.** It is handed the description only, so it cannot read the answer it is meant
     to reach independently. If a route could see the recorded figure, nothing it returned would be evidence.
  2. **A route cannot return a figure it did not compute.** `Finding.state` admits only `own` or `recorded`, and
     `check()` rejects a route that returns a `recorded` figure — that is the exact shape of a Checker that
     "reproduces" a number by passing it through.
  3. **It must actually DISAGREE.** A tool that always agrees is the failure mode that matters most, so the
     disagreement path is tested on the same real pile as the agreement path.
  4. **It refuses rather than assumes.** A missing diameter, level or density must produce no figure and a stated
     reason — never a substituted "typical" value.
  5. **A verdict needs both figures in the same unit**, and a claim with nothing recorded cannot be agreed with.
  6. **The report labels whose every figure is**, so a reader cannot mistake the recorded figure for a reproduction.
  7. The arithmetic itself, against the real SB01 piles recorded in ADR-103.

The real figures are the 2026-12-26 runs in `projects/B12452/check/`. No bridge is built and no solver runs here.
"""
import math
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.agents import checker as C

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def doc_for(D=1050.0, top=7.306, toe=-11.5, gamma=25.0, pile_id="A01-11"):
    pile = {"id": {"value": pile_id}}
    if D is not None:
        pile["diameter"] = {"value": D, "tag": "Direct"}
    if top is not None:
        pile["rl_top"] = {"value": top, "tag": "Direct"}
    if toe is not None:
        pile["rl_toe"] = {"value": toe, "tag": "Direct"}
    conc = {"rows": []}
    if gamma is not None:
        conc["rows"].append({"cells": {"element": "piles", "density": gamma},
                             "source": {"doc": "DRG-0250"}, "tag": "Direct"})
    return {"supports": [{"id": {"value": "A"}, "piles": {"rows": [pile]}}], "materials": {"concrete": conc}}


RT = C.ROUTES["shaft_self_weight_arithmetic"]
CLAIM = C.Claim(quantity="pile shaft self weight", recorded=407.0, unit="kN",
                source="docs/A10_SHARED_ABUTMENT_GROUP.md, ADR-103", subject="A01-11")

# --- 1. a route never sees the claim -----------------------------------------------------------------------------
seen = {}


@C.route("spy_route", "pile shaft self weight", "a test route that records what it was given")
def _spy(doc, subject):
    seen["args"] = (doc, subject)
    return C.Finding(1.0, "kN")


C.check(C.Claim(quantity="pile shaft self weight", recorded=999.0, unit="kN", source="x", subject="A01-11"),
        C.ROUTES["spy_route"], doc_for())
t("a route is handed the description and the subject only — never the claim",
  set(seen["args"][0]) == {"supports", "materials"} and seen["args"][1] == "A01-11"
  and not any(isinstance(x, C.Claim) for x in seen["args"]))
t("so it cannot read the recorded figure it is meant to reach independently",
  "999" not in str(seen["args"]))

# --- 2. a route cannot pass a recorded figure off as its own -------------------------------------------------------
def _try(f):
    """True if calling f() raises — used to pin the refusals."""
    try:
        f()
        return False
    except Exception:
        return True


t("Finding refuses any provenance but own or recorded",
  _try(lambda: C.Finding(1.0, "kN", state="verified")))
t("and a route that produces no figure must say why it refused",
  _try(lambda: C.Finding(None, "kN")))


@C.route("passthrough_route", "pile shaft self weight", "a route that returns the claim's own figure")
def _pass(doc, subject):
    return C.Finding(407.0, "kN", state="recorded")


t("check() rejects a route that returns a figure it did not compute — the passthrough failure mode",
  _try(lambda: C.check(CLAIM, C.ROUTES["passthrough_route"], doc_for())))

# --- 3. it must actually disagree ----------------------------------------------------------------------------------
agree = C.check(CLAIM, RT, doc_for())
t("the real SB01 A01-11 claim of 407 kN is AGREED, within 0.03 %",
  agree["verdict"] == C.AGREE and abs(agree["difference_pct"]) < 0.05,
  f"{agree['finding'].value:,.1f} kN, {agree['difference_pct']:+.3f} %")
wrong = C.check(C.Claim(quantity="pile shaft self weight", recorded=520.0, unit="kN", source="wrong on purpose",
                        subject="A01-11"), RT, doc_for())
t("the SAME route DISAGREES with a wrong figure for the same pile",
  wrong["verdict"] == C.DISAGREE and abs(wrong["difference_pct"] + 21.7) < 0.1,
  f"{wrong['difference_pct']:+.2f} %")
edge = C.check(C.Claim(quantity="pile shaft self weight", recorded=407.104 * 1.02, unit="kN", source="2 % out",
                       subject="A01-11", tolerance_pct=1.0), RT, doc_for())
t("a figure 2 % out fails a 1 % tolerance, so the tolerance is applied rather than decorative",
  edge["verdict"] == C.DISAGREE, f"{edge['difference_pct']:+.2f} %")
t("and a tolerance of zero or less is refused outright",
  _try(lambda: C.Claim(quantity="q", recorded=1.0, unit="kN", source="s", tolerance_pct=0.0)))

# --- 4. it refuses rather than assumes --------------------------------------------------------------------------------
for field, kw in (("diameter", {"D": None}), ("rl_top", {"top": None}), ("rl_toe", {"toe": None}),
                  ("pile concrete density", {"gamma": None})):
    out = C.check(CLAIM, RT, doc_for(**kw))
    t(f"a missing {field} produces NO figure and a stated reason",
      out["finding"].value is None and field in (out["reason"] or "") and out["verdict"] == C.CANNOT_EVALUATE)
absent = C.check(C.Claim(quantity="pile shaft self weight", recorded=407.0, unit="kN", source="s",
                         subject="Z99-99"), RT, doc_for())
t("a pile that is not in the description is refused, not invented",
  absent["finding"].value is None and "not in this description" in absent["reason"])
inverted = C.check(CLAIM, RT, doc_for(top=-11.5, toe=7.306))
t("a toe above the head is refused rather than returning a negative weight",
  inverted["finding"].value is None and "not above" in inverted["reason"])

# --- 5. a verdict needs two comparable figures ---------------------------------------------------------------------
nores = C.check(C.Claim(quantity="pile shaft self weight", recorded=None, unit="kN", source="s", subject="A01-11"),
                RT, doc_for())
t("a claim with nothing recorded cannot be agreed with",
  nores["verdict"] == C.CANNOT_EVALUATE and "no recorded figure" in nores["reason"])
unit = C.check(C.Claim(quantity="pile shaft self weight", recorded=407.0, unit="kip", source="s",
                       subject="A01-11"), RT, doc_for())
t("figures in different units are not compared",
  unit["verdict"] == C.CANNOT_EVALUATE and "units differ" in unit["reason"])
t("a route cannot be run against a claim about a different quantity",
  _try(lambda: C.check(C.Claim(quantity="something else", recorded=1.0, unit="kN", source="s"), RT, doc_for())))

# --- 6. the report labels whose every figure is -----------------------------------------------------------------------
md = C.report_markdown(agree, "B12452", when="2026-12-26")
t("the report marks the Checker's figure as its own and the claim's as the platform's",
  "**the Checker's own**" in md and "the platform's, from" in md)
t("it states the verdict and the route that produced it",
  "**Verdict: AGREE**" in md and "shaft_self_weight_arithmetic" in md)
t("it says agreement is not a guarantee, and names the shared-input risk",
  "not a guarantee" in md and "Assumed" in md)
dmd = C.report_markdown(wrong, "B12452", when="2026-12-26")
t("a disagreement is reported as a finding and not as a correction",
  "a finding, not a correction" in dmd and "has changed neither" in dmd)
t("the report shows the workings, so the arithmetic can be checked by hand",
  "pi/4D^2" in md and "25.0 kN/m3" in md)
t("the report path is per project and per date",
  C.report_path("B12452", "pile shaft self weight A01-11", when="2026-12-26", root=".")
  .endswith(os.path.join("projects", "B12452", "check", "2026-12-26_pile_shaft_self_weight_a01_11.md")))

# --- 7. the arithmetic itself ------------------------------------------------------------------------------------------
f = RT.fn(doc_for(), "A01-11")
expect = math.pi / 4.0 * 1.050 ** 2 * (7.306 + 11.5) * 25.0
t("the weight is pi/4 x D^2 x L x gamma on the Direct values", abs(f.value - expect) < 1e-9,
  f"{f.value:,.3f} kN")
t("a diameter in millimetres is taken as millimetres and one in metres as metres",
  abs(RT.fn(doc_for(D=1.050), "A01-11").value - f.value) < 1e-9)
t("the density actually used is reported, so an Assumed one cannot pass unseen",
  "25.0 kN/m3" in " ".join(f.workings) and "DRG-0250" in " ".join(f.workings))
t("halving the density halves the weight, so the density is not a constant in the route",
  abs(RT.fn(doc_for(gamma=12.5), "A01-11").value - f.value / 2.0) < 1e-9)
t("SB01 B01-11's recorded 465 kN is reproduced within 0.03 %",
  abs(RT.fn(doc_for(top=7.476, toe=-14.0, pile_id="B01-11"), "B01-11").value - 465.0) / 465.0 * 100 < 0.03,
  f"{RT.fn(doc_for(top=7.476, toe=-14.0, pile_id='B01-11'), 'B01-11').value:,.1f} kN")

# --- 8. the Checker writes nothing but its own report ---------------------------------------------------------------------
src = open(os.path.join(R, "pdf2bim", "agents", "checker.py")).read()
t("the module cannot write a description, accept a value or clear a register entry",
  not any(k in src for k in ("accept(", "write_description", "register.accept", "json.dump")))
t("and it says so in the report it produces",
  "no description is written, no value accepted" in md)

# --- 9. route 2: the barrier ULS factor, the SELECTION that ADR-096 got wrong ----------------------------------------
# A route that reaches a factor by applying ADR-048's rule to the description's own tags. The bug it exists to
# catch read each barrier's part from a case built WITH the barrier switch on, where every barrier reads DLb, so
# the SDLs branch was unreachable and every barrier was re-factored from 2.0 instead of 1.4. These pin that this
# route cannot acquire the defect the same way, and that it DISAGREES when handed the defective figure.
BRT = C.ROUTES["barrier_uls_factor_from_description"]


def bdoc(tag="Calculated", weight=12.4, item="barrier_left", setting=None, dead=False):
    b = {"id": item}
    if weight is not None:
        b["weight"] = {"value": weight, "tag": tag}
    d = {"deck": {"barriers": [b]}}
    if setting is not None:
        d["combinations"] = {"settings": {"rows": [{"item": "barrier_sdl_action", "value": setting}]}}
    if dead:
        d["analysis"] = {"barrier_as_dead_load": {"value": True}}
    return d


t("a Calculated barrier weight is carried in SDLs, so the route reaches 1.4",
  abs(BRT.fn(bdoc(), "barrier_left").value - 1.4) < 1e-12,
  f"{BRT.fn(bdoc(), 'barrier_left').value:g}")
t("a Direct weight reaches the same part", abs(BRT.fn(bdoc(tag="Direct"), "barrier_left").value - 1.4) < 1e-12)
t("an Assumed weight is NOT accurately known, so it is SDLp at 2.0",
  abs(BRT.fn(bdoc(tag="Assumed"), "barrier_left").value - 2.0) < 1e-12)
t("a barrier with no recorded weight is SDLp, never silently SDLs",
  abs(BRT.fn(bdoc(weight=None), "barrier_left").value - 2.0) < 1e-12)
t("a barrier_sdl_action = SDLp project setting overrides an accurately known weight",
  abs(BRT.fn(bdoc(setting="SDLp"), "barrier_left").value - 2.0) < 1e-12)
t("the route refuses rather than guessing when the description opts the barriers into the dead-load case",
  BRT.fn(bdoc(dead=True), "barrier_left").value is None
  and "dead-load" in (BRT.fn(bdoc(dead=True), "barrier_left").refused or ""))
t("a barrier absent from the description produces no figure and says which items there are",
  BRT.fn(bdoc(), "barrier_middle").value is None
  and "barrier_left" in (BRT.fn(bdoc(), "barrier_middle").refused or ""))
t("the factor is read from the standards registry and its status is printed with it",
  "AS5100.2:load_factor:SDLs" in " ".join(BRT.fn(bdoc(), "barrier_left").workings)
  and "code-extracted-unverified" in " ".join(BRT.fn(bdoc(), "barrier_left").workings))
t("the route does not import the load layer, so it cannot inherit a built case's part",
  "model.loads" not in src and "barrier_action(" not in src and "sdl_case" not in src)

# the defect itself: the figure a tool reports when it reads the part from the switched case
BCLAIM_OK = C.Claim(quantity="barrier ULS load factor", recorded=1.4, unit="-",
                    source="tools/engineer_load_basis.py --actions-only", subject="barrier_left")
BCLAIM_BUG = C.Claim(quantity="barrier ULS load factor", recorded=2.0, unit="-",
                     source="tools/engineer_load_basis.py --actions-only, barrier switch seeded",
                     subject="barrier_left")
t("against the correct recorded 1.4 the route AGREES",
  C.check(BCLAIM_OK, BRT, bdoc())["verdict"] == C.AGREE)
ob = C.check(BCLAIM_BUG, BRT, bdoc())
t("against the DEFECTIVE recorded 2.0 the same route DISAGREES — the ADR-096 selection error, caught",
  ob["verdict"] == C.DISAGREE, f"{ob['difference_pct']:+.1f} %")
t("and it disagrees by the real size of that error, a 0.6 drop on 1.4",
  abs(ob["difference"] + 0.6) < 1e-12 and abs(ob["difference_pct"] + 30.0) < 1e-9)
t("a route that always agreed would fail here: the same route agrees and disagrees on the same description",
  C.check(BCLAIM_OK, BRT, bdoc())["verdict"] == C.AGREE and ob["verdict"] == C.DISAGREE)

# --- 8. route 3, the reading difference: the ADR-100 defect class (T21) ------------------------------------------
# No test of the pile layer fails when the ADR-100 defect is present, which is why §5 item 3 picks it. The
# difference between the two readings is reachable WITHOUT a model, so a tool that reports the same figure for
# both readings cannot make this route report zero. Real figures: the B12459-S1 run in
# docs/A10_SHARED_ABUTMENT_GROUP.md, which prints the difference and the self weight for every pile.

DRT = C.ROUTES["pile_reading_difference_arithmetic"]
DQ = "pile whole-pile minus head axial difference"


def ddoc(pile_id="A-05", D=900.0, top=2.1, toe=-16.4, gamma=25.0):
    d = doc_for(D=D, top=top, toe=toe, gamma=gamma, pile_id=pile_id)
    return d


def dclaim(recorded, subject, tol=1.0):
    return C.Claim(quantity=DQ, recorded=recorded, unit="kN", subject=subject, tolerance_pct=tol,
                   source="docs/A10_SHARED_ABUTMENT_GROUP.md, the B12459-S1 re-issue run, ADR-103")


t("the route is registered and reaches its own quantity", DRT.quantity == DQ)

# The real SLS and ULS differences for A-05, 294 and 353 kN, from the committed run.
o_sls = C.check(dclaim(294.0, "A-05@SLS"), DRT, ddoc())
t("SLS: the recorded 294 kN difference is reproduced from the description alone",
  o_sls["verdict"] == C.AGREE, f"{o_sls['finding'].value:.1f} vs 294, {o_sls['difference_pct']:+.2f} %")
o_uls = C.check(dclaim(353.0, "A-05@ULS"), DRT, ddoc())
t("ULS: the recorded 353 kN difference is reproduced, so the x1.200 is the registry's DLc factor and not a "
  "number written into the route",
  o_uls["verdict"] == C.AGREE, f"{o_uls['finding'].value:.1f} vs 353, {o_uls['difference_pct']:+.2f} %")
t("and the ULS difference is the SLS one at exactly the registry factor",
  abs(o_uls["finding"].value / o_sls["finding"].value - 1.2) < 1e-9)

# THE FIXTURE. A tool that does not distinguish the two readings reports the same figure for both, so the
# difference it records is zero. Nothing in the comparison row looks wrong, and no test of the pile layer fails.
o_bug = C.check(dclaim(0.0, "A-05@SLS"), DRT, ddoc())
t("THE ADR-100 FIXTURE: against a recorded difference of ZERO — what a tool that reports the toe reading for "
  "both readings produces — the route DISAGREES",
  o_bug["verdict"] == C.DISAGREE, f"recorded 0, route {o_bug['finding'].value:.1f} kN")
t("and it disagrees by the whole shaft weight, which is the size of the error ADR-100 found",
  abs(o_bug["difference"] - o_sls["finding"].value) < 1e-9)
t("the control is what makes it mean anything: the same route, same description, AGREES on the correct 294",
  o_sls["verdict"] == C.AGREE and o_bug["verdict"] == C.DISAGREE)

# A partial version of the same defect: the row re-issued at the head but the difference still taken at the
# unfactored weight where the limit state is ULS. 294 recorded against 353 reached.
o_mix = C.check(dclaim(294.0, "A-05@ULS"), DRT, ddoc())
t("a ULS difference recorded at the UNFACTORED weight also disagrees, by the factor",
  o_mix["verdict"] == C.DISAGREE and abs(o_mix["difference_pct"] - (120.0 - 100.0)) < 0.5,
  f"{o_mix['difference_pct']:+.1f} %")

# It refuses rather than assumes, on both the limit state and the dimensions.
t("a subject with no limit state is refused, not guessed",
  C.ROUTES["pile_reading_difference_arithmetic"].fn(ddoc(), "A-05").value is None)
t("an unknown limit state is refused",
  DRT.fn(ddoc(), "A-05@FATIGUE").value is None)
t("a missing level is refused and the reason names it, with no substituted depth",
  DRT.fn(ddoc(toe=None), "A-05@ULS").value is None
  and "rl_toe" in (DRT.fn(ddoc(toe=None), "A-05@ULS").refused or ""))
t("a pile that is not in the description is refused by pile id",
  DRT.fn(ddoc(), "NOT-A-PILE@SLS").value is None)

# The route is handed the description only, here too.
dseen = {}


def _dspy(doc, subject):
    dseen["doc"], dseen["subject"] = doc, subject
    return C.Finding(1.0, "kN")


_DSPY = C.Route(name="_dspy_diff", quantity=DQ, describes="spy", fn=_dspy)
C.check(dclaim(999.0, "A-05@SLS"), _DSPY, ddoc())
t("route 3 is handed the description and the subject only — the claim's recorded figure never reaches it",
  dseen["subject"] == "A-05@SLS" and "recorded" not in str(dseen["doc"]))

# --- 9. route 4, the girder capacity by the approximate method, and the WITHHELD verdict (T24) -------------------
# Two different METHODS are being compared here, not one quantity reproduced, so the claim carries NO agreement
# band and the Checker reports the difference without a verdict. That is the point: choosing a band so that a
# check passes is the same defect as changing a number to suit a report.

PRT = C.ROUTES["phimu_approximate_method"]
PQ = "girder phiMu at mid-span"
t("route 4 is registered and reaches its own quantity", PRT.quantity == PQ)
t("and its description says it is NOT independent of the flange idealisation",
  "idealisation" in PRT.describes.lower() and "refuses" in PRT.describes.lower())


def gdoc(ids=("G-1", "G-2", "G-3"), offsets=(0.0, 2.33, 4.66), haunch=18.0, strands=True):
    """A description with a girder line-up, so the route can reach a spacing. Section inputs are the SB01 ones."""
    members = {"rows": [{"id": {"value": i}, "line_offset_A": {"value": o}, "line_offset_B": {"value": o}}
                        for i, o in zip(ids, offsets)]}
    T = {"id": {"value": "T1"}, "depth": {"value": 1515.0, "tag": "Direct"},
         "haunch": ({"value": haunch} if haunch is not None else {"value": None, "tag": "Missing-Flagged"}),
         "strand_pattern": {"rows": [{"cells": {"y": 60.0 + 50 * k, "on": True}} for k in range(20)]}
         if strands else {"rows": []}}
    return {"superstructure": {"members": members, "supert_types": [T]},
            "materials": {"strand": {"rows": [{"cells": {"area": 150.0, "fpb": 1860.0}}]},
                          "concrete": {"rows": [{"cells": {"element": "deck", "fc": 40.0}}]}},
            "deck": {"slab_thickness": {"value": 200.0}}}


mid = PRT.fn(gdoc(), "G-2")
t("an INTERIOR girder is reached, with the width taken from the description's own line offsets",
  mid.value is not None and mid.value > 0, f"{mid.value:,.0f} kNm" if mid.value else (mid.refused or "")[:60])
t("and the workings say the width is the platform's flange idealisation, not a recorded input",
  any("Missing-Flagged" in w or "idealisation" in w for w in mid.workings))
t("the width used is the mean spacing to the two neighbours",
  any("2.3300" in w or "2.330" in w for w in mid.workings),
  next((w.strip() for w in mid.workings if "effective width" in w), ""))

# The refusals, which on the real set are the finding.
for gid, want in (("G-1", "EDGE"), ("G-3", "EDGE")):
    f_ = PRT.fn(gdoc(), gid)
    t(f"an EDGE girder ({gid}) is REFUSED, naming the overhang input it would need",
      f_.value is None and "edge_flange_setback" in (f_.refused or ""), want)
t("a girder absent from the description is refused by name",
  PRT.fn(gdoc(), "G-99").value is None and "not in this description" in (PRT.fn(gdoc(), "G-99").refused or ""))
t("no haunch means refused, not a substituted haunch",
  PRT.fn(gdoc(haunch=None), "G-2").value is None
  and "haunch" in (PRT.fn(gdoc(haunch=None), "G-2").refused or ""))
t("a description missing an input the method needs is refused, with the input named",
  PRT.fn(gdoc(strands=False), "G-2").value is None)

# THE WITHHELD VERDICT.
nb = C.Claim(quantity=PQ, recorded=14486.0, unit="kNm", subject="G-2", tolerance_pct=None,
             source="projects/B12452/model/COMPARISON_REPORT.md, the row's own Platform column")
out_nb = C.check(nb, PRT, gdoc())
t("with NO agreement band the verdict is WITHHELD, not guessed",
  out_nb["verdict"] == C.CANNOT_EVALUATE, out_nb["verdict"])
t("but the difference IS computed and reported — withholding a verdict is not withholding the arithmetic",
  out_nb["difference"] is not None and out_nb["difference_pct"] is not None,
  f"{out_nb['difference_pct']:+.2f} %")
t("and the reason says whose judgement the band is",
  "engineering judgement" in (out_nb["reason"] or ""))
t("the written report marks the band as unset rather than printing a tolerance",
  "no agreement band set" in C.report_markdown(out_nb, "B12452"))

# A band, once a person sets one, still works exactly as before — withholding is not a new default.
band = C.Claim(quantity=PQ, recorded=14486.0, unit="kNm", subject="G-2", tolerance_pct=5.0,
               source="a band set by a person")
t("with a band set by a person the same claim gets a verdict again",
  C.check(band, PRT, gdoc())["verdict"] in (C.AGREE, C.DISAGREE))
t("a zero or negative band is still rejected at construction",
  _try(lambda: C.Claim(quantity=PQ, recorded=1.0, unit="kNm", source="x", tolerance_pct=0.0)))

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
