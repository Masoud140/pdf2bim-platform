#!/usr/bin/env python3
"""Weight of the pier stack that sits ABOVE the modelled sill, for the pier pile comparison (action A12).

Why this exists
---------------
Each span runs as its own model (ADR-062) and the integrated model carries the sill (headstock / pile cap) as a
beam at the pile heads -- but nothing above it: the blade wall, or the columns and headstock, between the sill and
the bearing seats are not members in the model (see each support's `kind` note). Drawing 0201 table 1, which the
pier pile axial force is compared against, is a design value for the completed pier, so the two are not like for
like until that weight is added. SB42 did this inline in `projects/B12461/compare_report.py`; this module is the
same calculation written once, with its derivation, so SB41 EB and SB41 WB can use it too.

Every input is read from the bridge description and is Direct on the drawings:

    sill soffit level        supports[].piles[].rl_top                     (DRG-0201 table 1)
    sill depth               supports[].headstock.depth                    (pier section / elevation)
    wall thickness, length   supports[].headstock.width, .length           (pier section / elevation)
    bearing seat level       bearings.items[].top_rl - .bearing_height      (DRG-0601 table 1, DRG-0603)
    concrete density         materials.concrete[element=abutments].density  (drawing concrete schedule)

The stack height is therefore Calculated from Direct values:

    h_stack = mean(bearing seat RL at this support) - (pile rl_top + sill depth)

and nothing is assumed. Where a dimension needed for the shape is not in the description (the headstock length of a
headstock-on-columns pier, for instance) the caller must pass it with its drawing citation, and it is reported in
the derivation; pass nothing and the function refuses rather than inventing it.

Idealisations, reported with every result and NOT hidden:
  - the stack weight is divided equally between the piles of that support (Model: the real split follows the wall
    and pile stiffnesses). Same convention as SB42.
  - the bearing seat level is averaged along the support (the seats fall on a crossfall / grade).
  - a blade wall is taken as a plain rectangular prism b x L x h unless `end_area` is given for shaped ends.

    python3 tools/pier_weight.py projects/B12460-S3/B12460-S3.bridge.0.2.json P2
"""
import json
import math
import sys


class PierWeightInput(Exception):
    """A dimension the shape needs is not in the description and was not supplied with a citation."""


def _v(x):
    """Value of a description field (dict with 'value', or a plain value)."""
    return x.get("value") if isinstance(x, dict) else x


def _rows(table):
    if isinstance(table, dict):
        return [r.get("cells", r) for r in table.get("rows", [])]
    if isinstance(table, list):
        return [r.get("cells", r) if isinstance(r, dict) else r for r in table]
    return []


def seat_levels(doc, support_id):
    """Bearing seat RLs at a support: top_rl - bearing_height, both Direct (m)."""
    out = []
    for c in _rows((doc.get("bearings") or {}).get("items")):
        if str(_v(c.get("support"))) != str(support_id):
            continue
        top, h = _v(c.get("top_rl")), _v(c.get("bearing_height"))
        if top is None:
            continue
        out.append(top - (h or 0) / 1000.0)
    return out


def substructure_density(doc):
    """Concrete density for substructure concrete (kN/m3), Direct from the drawing concrete schedule."""
    rows = _rows((doc.get("materials") or {}).get("concrete"))
    for want in ("abutment", "pile", "deck"):
        for c in rows:
            el = str(_v(c.get("element")) or "").lower()
            if want in el and _v(c.get("density")) is not None:
                return float(_v(c.get("density"))), str(_v(c.get("element")))
    raise PierWeightInput("no concrete density in materials.concrete")


def pier_stack(doc, support_id, shape="wall", columns=None, headstock=None, end_area=0.0, citation=""):
    """Weight (kN) of the pier between the top of the modelled sill and the bearing seats.

    shape "wall": a blade wall of the headstock's own width and length, full height to the seats.
    shape "headstock_on_columns": `columns` = (count, diameter_m) and `headstock` = (width_m, depth_m, length_m),
    both read from the drawing by the caller and cited in `citation`; the columns run from the top of the sill
    (the pile cap) to the soffit of that headstock.

    Returns a dict: W, W_per_pile, n_piles, h_stack, derivation (one line, every number in it), inputs.
    """
    sup = next((s for s in doc.get("supports", []) if str(s.get("id")) == str(support_id)), None)
    if sup is None:
        raise PierWeightInput(f"support {support_id} not in this description")

    hs = _rows(sup.get("headstock"))
    if not hs:
        raise PierWeightInput(f"support {support_id} has no headstock row")
    b = _v(hs[0].get("width"))
    d_sill = _v(hs[0].get("depth"))
    L = _v(hs[0].get("length"))
    if d_sill is None:
        raise PierWeightInput(f"support {support_id}: headstock depth not in the description")

    piles = sup.get("piles") or []
    rl_tops = [_v(p.get("rl_top")) for p in piles if _v(p.get("rl_top")) is not None]
    if not rl_tops:
        raise PierWeightInput(f"support {support_id}: no pile rl_top in the description")
    rl_top = sum(rl_tops) / len(rl_tops)

    seats = seat_levels(doc, support_id)
    if not seats:
        raise PierWeightInput(f"support {support_id}: no bearing top_rl in the description")
    seat = sum(seats) / len(seats)

    gamma, gamma_el = substructure_density(doc)
    sill_top = rl_top + d_sill / 1000.0
    h = seat - sill_top
    if h <= 0:
        raise PierWeightInput(f"support {support_id}: seat RL {seat:.3f} is not above the sill top {sill_top:.3f}")

    if shape == "wall":
        if b is None or L is None:
            raise PierWeightInput(f"support {support_id}: wall width / length not in the description")
        A = b / 1000.0 * L + end_area
        V = A * h
        deriv = (f"blade wall {b / 1000.0:.3f} x {L:.3f} m = {A:.3f} m2"
                 + (f" (incl. {end_area:.3f} m2 shaped ends)" if end_area else "")
                 + f" x h {h:.3f} m (mean bearing seat RL {seat:.3f} = top_rl - bearing_height, "
                 f"less sill top RL {sill_top:.3f} = pile rl_top {rl_top:.3f} + sill depth {d_sill / 1000.0:.3f}) "
                 f"= {V:.2f} m3 x {gamma:.1f} kN/m3")
    elif shape == "headstock_on_columns":
        if not columns or not headstock:
            raise PierWeightInput(f"support {support_id}: columns and headstock dimensions must be supplied with "
                                  "their drawing citation for a headstock-on-columns pier")
        n_col, D = columns
        hw, hd, hL = headstock
        V_hs = hw * hd * hL
        h_col = h - hd
        if h_col <= 0:
            raise PierWeightInput(f"support {support_id}: headstock depth {hd:.3f} exceeds the stack height {h:.3f}")
        V_col = n_col * math.pi * (D / 2.0) ** 2 * h_col
        V = V_hs + V_col
        deriv = (f"headstock {hw:.3f} x {hd:.3f} x {hL:.3f} = {V_hs:.2f} m3 + {n_col} x D{D:.3f} columns "
                 f"{h_col:.3f} m tall ({h:.3f} stack - {hd:.3f} headstock) = {V_col:.2f} m3, total {V:.2f} m3 "
                 f"x {gamma:.1f} kN/m3; stack h from mean bearing seat RL {seat:.3f} less sill top RL {sill_top:.3f} "
                 f"(pile rl_top {rl_top:.3f} + pile cap {d_sill / 1000.0:.3f})"
                 + (f"; {citation}" if citation else ""))
    else:
        raise PierWeightInput(f"unknown pier shape {shape!r}")

    W = V * gamma
    return {"support": str(support_id), "shape": shape, "W": W, "n_piles": len(piles),
            "W_per_pile": W / len(piles), "h_stack": h, "seat_rl": seat, "sill_top_rl": sill_top,
            "density": gamma, "density_element": gamma_el, "volume": V,
            "derivation": deriv,
            "idealisation": "divided equally between the piles of this support (Model); seat RL averaged along the support",
            "tag": "Calculated"}


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    doc = json.load(open(argv[1]))
    shape = argv[3] if len(argv) > 3 else "wall"
    r = pier_stack(doc, argv[2], shape=shape)
    print(json.dumps(r, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
