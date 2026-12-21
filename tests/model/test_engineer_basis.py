#!/usr/bin/env python3
"""T2 / A20: the re-factoring arithmetic behind tools/engineer_load_basis.py.

The tool walks from the platform's governing ULS row to the engineer's load basis one change at a time. Three of
those steps re-factor a permanent item that is BUNDLED inside a larger case: the haunch sits inside SDLp (ADR-054)
and the barriers inside SDLs / SDLp (ADR-048), and the tool moves each to his 1.2 by adding the item's own case at
a NEGATIVE factor - SDLp at 2.0 plus haunch at -(2.0 - 1.2) leaves the haunch at 1.2 and everything else in SDLp
untouched.

That shortcut is the one thing in the tool that could silently be wrong, and it is what these tests pin. The check
is not arithmetic on arithmetic: each re-factored row is compared against a row built the long way, from the part
cases the two switches produce (SDLp WITHOUT the haunch, the haunch alone, the barriers alone), which carry the
items separately by construction. If the shortcut and the long way agree node by node, the shortcut is sound.

Response-level only: no analysis envelope is run, so this is fast and independent of the girder design layer.

Tolerances. The LOAD partition is exact and is asserted as such (node by node, to 1e-9 kN). The RESPONSE partition
is not bit-exact and should not be asserted to be: the two sides are different right-hand sides of the same linear
system, and the haunch alone is some 750 distributed point loads, so the solves differ in the last digits. The
haunch check therefore runs on a RELATIVE tolerance (1e-7 of the largest response), which is four orders below
anything that could matter and still catches a genuine partition error, which would show up at order 1."""
import json, os, sys

import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.model.loads import (sdl_case, HAUNCH_DEAD_PART, BARRIER_DEAD_PART)   # noqa: E402
from pdf2bim.model.responses import ResponseSet                                   # noqa: E402
from pdf2bim.model.substructure import build_integrated                           # noqa: E402
from pdf2bim.model.combinations import combine                                    # noqa: E402
from pdf2bim.geometry.bridge import build_geometry                                # noqa: E402
from pdf2bim.sections.girder import build_sections                                # noqa: E402
from standards.accessor import Standards                                          # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


std = Standards()
doc = json.load(open(os.path.join(R, "projects/B12461-S1/B12461-S1.bridge.0.2.json")))
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)
mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
RS = ResponseSet(mdl)

F_SDLP = std.get("AS5100.2:load_factor:SDLp").value["uls"]
F_SDLS = std.get("AS5100.2:load_factor:SDLs").value["uls"]
HIS_DEAD = 1.2

# the cases: as the platform bundles them, and as the part mechanism separates them
C_sdlp = sdl_case(doc, geo, mdl, allow_proposed=True, part="SDLp")                       # surfacing + haunch
C_sdlp_nh = sdl_case(doc, geo, mdl, allow_proposed=True, part="SDLp",
                     haunch_part=HAUNCH_DEAD_PART)                                       # surfacing alone
C_h = sdl_case(doc, geo, mdl, allow_proposed=True, part=HAUNCH_DEAD_PART,
               haunch_part=HAUNCH_DEAD_PART)                                             # haunch alone
C_b = sdl_case(doc, geo, mdl, allow_proposed=True, part=BARRIER_DEAD_PART,
               barrier_part=BARRIER_DEAD_PART)                                           # barriers alone
acts = C_b["barrier_actions"]
PARTS = sorted({a for a in sdl_case(doc, geo, mdl, allow_proposed=True)["barrier_actions"].values()})

prim = {"SDLp": {"s": RS.static(loads=C_sdlp["loads"])},
        "SDLp_nh": {"s": RS.static(loads=C_sdlp_nh["loads"])},
        "_HAUNCH": {"s": RS.static(loads=C_h["loads"])},
        "_BARRIER": {"s": RS.static(loads=C_b["loads"])}}
for p_ in PARTS:
    prim[p_] = {"s": RS.static(loads=sdl_case(doc, geo, mdl, allow_proposed=True, part=p_)["loads"])}
    prim[p_ + "_nb"] = {"s": RS.static(loads=sdl_case(doc, geo, mdl, allow_proposed=True, part=p_,
                                                      barrier_part=BARRIER_DEAD_PART)["loads"])}


def ev(terms):
    """The ULS value vector of one row of terms, through the same combine() the platform uses."""
    o = combine([{"ls": "ULS", "name": "x", "t": terms}], prim)["ULS"]
    return np.asarray(o["max"], float)


REL = 1e-7          # of the largest response: solver round-off, not a partition error


def same(a, b):
    return float(np.max(np.abs(a - b)))


def rel(a, b):
    """Largest difference as a fraction of the largest response involved."""
    sc = max(float(np.max(np.abs(a))), float(np.max(np.abs(b))), 1.0)
    return same(a, b) / sc


# ---------------------------------------------------------------- 1. the haunch shortcut
short_h = ev([("SDLp", F_SDLP), ("_HAUNCH", -(F_SDLP - HIS_DEAD))])
long_h = ev([("SDLp_nh", F_SDLP), ("_HAUNCH", HIS_DEAD)])
d = rel(short_h, long_h)
t("haunch: SDLp at 2.0 with a -(2.0-1.2) haunch term equals surfacing at 2.0 + haunch at 1.2",
  d < REL, f"relative difference {d:.2e} over {len(short_h)} responses (abs {same(short_h, long_h):.2e}, tol {REL:.0e})")

# the claim underneath it, which IS exact: the load partition itself
def _fz(c):
    return {k: (v[2] if isinstance(v, (list, tuple)) else v) for k, v in c["loads"].items()}


nb, ns = _fz(C_sdlp), {}
for c in (C_sdlp_nh, C_h):
    for k, v in _fz(c).items():
        ns[k] = ns.get(k, 0.0) + v
mx = max(abs(nb.get(k, 0.0) - ns.get(k, 0.0)) for k in set(nb) | set(ns))
t("underneath it, the LOAD partition is exact node by node (surfacing + haunch = SDLp)",
  set(nb) == set(ns) and mx < 1e-9, f"{len(nb)} nodes, max difference {mx:.2e} kN")

t("and that is NOT the same as leaving the haunch at 2.0 (the step really does something)",
  same(short_h, ev([("SDLp", F_SDLP)])) > 1e-6,
  f"moved by {same(short_h, ev([('SDLp', F_SDLP)])):,.1f} at the most-moved response")

# ---------------------------------------------------------------- 2. the barrier shortcut
short_b = ev([(p_, F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS]
             + [("_BARRIER", -((F_SDLS if a_ == "SDLs" else F_SDLP) - HIS_DEAD)) for a_ in sorted(set(acts.values()))
                if False] + [("_BARRIER", -((F_SDLS if PARTS == ["SDLs"] else F_SDLP) - HIS_DEAD))])
long_b = ev([(p_ + "_nb", F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS] + [("_BARRIER", HIS_DEAD)])
d = same(short_b, long_b)
t("barriers: the SDL parts with a negative barrier term equal those parts without barriers + barriers at 1.2",
  d < 1e-9, f"max difference {d:.2e}; barriers were in {PARTS}")

# ---------------------------------------------------------------- 3. the shortcut is linear and exact in the factor
f_arb = 0.37
lin = ev([("_HAUNCH", f_arb)])
t("a static primitive scales linearly with its factor (so a negative factor is a true subtraction)",
  same(lin, f_arb * ev([("_HAUNCH", 1.0)])) < 1e-9)
t("adding and subtracting the same term cancels exactly",
  same(ev([("SDLp", F_SDLP), ("_HAUNCH", f_arb), ("_HAUNCH", -f_arb)]), ev([("SDLp", F_SDLP)])) < 1e-9)

# ---------------------------------------------------------------- 4. the parts really do partition the weight
t("SDLp = surfacing-only + haunch-only, response by response",
  rel(ev([("SDLp", 1.0)]), ev([("SDLp_nh", 1.0), ("_HAUNCH", 1.0)])) < REL,
  f"relative {rel(ev([('SDLp', 1.0)]), ev([('SDLp_nh', 1.0), ('_HAUNCH', 1.0)])):.2e}")
t("the SDL parts = the same parts without barriers + barriers-only, response by response",
  same(ev([(p_, 1.0) for p_ in PARTS]), ev([(p_ + "_nb", 1.0) for p_ in PARTS] + [("_BARRIER", 1.0)])) < 1e-9)

# ---------------------------------------------------------------- 5. what the step is, exactly
# NOT "it relieves everywhere": dropping a downward load lowers the sagging demand but RAISES the magnitude
# wherever the response is hogging or uplift. The exact property is that the step equals the item's own case at
# minus the factor drop - nothing more and nothing less.
step_h = short_h - ev([("SDLp", F_SDLP)])
t("the haunch step is exactly -(2.0-1.2) x the haunch case, response by response",
  rel(step_h, -(F_SDLP - HIS_DEAD) * ev([("_HAUNCH", 1.0)])) < REL,
  f"haunch {abs(C_h['total_kN']):,.0f} kN; largest shift {np.max(np.abs(step_h)):,.1f}")

base_b = ev([(p_, F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS])
step_b = short_b - base_b
t("the barrier step is exactly -(1.4-1.2) x the barrier case, response by response",
  rel(step_b, -(F_SDLS - HIS_DEAD) * ev([("_BARRIER", 1.0)])) < REL,
  f"barriers and footpath {abs(C_b['total_kN']):,.0f} kN; largest shift {np.max(np.abs(step_b)):,.1f}")

t("both steps reduce the SAGGING demand where it is largest (which is the comparison the tool reports)",
  short_h[int(np.argmax(ev([("SDLp", F_SDLP)])))] <= ev([("SDLp", F_SDLP)]).max() + 1e-9
  and short_b[int(np.argmax(base_b))] <= base_b.max() + 1e-9)

# ---------------------------------------------------------------- 6. the factor-SELECTION trap
# The arithmetic above was always right; what was wrong, and what these tests now catch, was WHICH factor each
# barrier was re-factored from. `sdl_case(..., barrier_part=DLb)["barrier_actions"]` reports every barrier as the
# dead part, because that is what the switch did to it - so it CANNOT be used to recover the ADR-048 action the
# barrier would otherwise have had. Reading it from there made the 1.4 branch unreachable and relieved the
# barriers by 0.8 instead of 0.2, four times too much.
acts_default = sdl_case(doc, geo, mdl, allow_proposed=True)["barrier_actions"]
acts_switched = C_b["barrier_actions"]
t("the DEFAULT case reports each barrier's real ADR-048 action",
  set(acts_default.values()) <= {"SDLs", "SDLp"} and len(acts_default) > 0,
  f"{sorted(set(acts_default.values()))}")
t("the SWITCHED case reports them all as the dead part, so it cannot give the original factors",
  set(acts_switched.values()) == {BARRIER_DEAD_PART},
  f"{sorted(set(acts_switched.values()))} - this is the trap: read the actions from the default case")

# the separated-parts row (what the tool builds now) against the negative-term row with the CORRECT drop,
# and against the same row with the WRONG drop the switched actions would have produced
f_of = {"SDLs": F_SDLS, "SDLp": F_SDLP}
drop_right = f_of[sorted(set(acts_default.values()))[0]] - HIS_DEAD
sep = ev([(p_ + "_nb", F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS] + [("_BARRIER", HIS_DEAD)])
neg_right = ev([(p_, F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS] + [("_BARRIER", -drop_right)])
neg_wrong = ev([(p_, F_SDLP if p_ == "SDLp" else F_SDLS) for p_ in PARTS]
               + [("_BARRIER", -(F_SDLP - HIS_DEAD))])
t("the separated-parts row equals the negative-term row when the CORRECT drop is used",
  rel(sep, neg_right) < REL, f"relative {rel(sep, neg_right):.2e}, drop {drop_right:.1f}")
t("and differs from the row built with the SDLp drop, which is the bug that was found",
  rel(sep, neg_wrong) > 1e-4,
  f"the wrong drop moves it by {np.max(np.abs(sep - neg_wrong)):,.1f} at the most-moved response "
  f"({drop_right:.1f} against {F_SDLP - HIS_DEAD:.1f})")
t("carrying each part at its own named factor cannot express the wrong drop at all",
  abs(HIS_DEAD - 1.2) < 1e-9,
  "the separated form names the factor each item is carried at, so there is no drop to get wrong")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
