#!/usr/bin/env python3
"""T2 / A20 (carrying A07): the girder ULS demand compared CASE BY CASE on the engineer's load basis.

    python3 tools/engineer_load_basis.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05 \
            --report-M 15089 --report-V 1923.8

Why. Up to now the platform's girder ULS M* and V* have been compared ENVELOPE against ENVELOPE, and the two
envelopes are not of the same thing. From the engineer's own ASBD load export (A20, answered 2026-12-17):

  * his girder ULS live load is HLP400 ALONE - 4,000 kN, 1.8 m bogie, DLA 0.1 - at 1.8 x 1.1 = 1.98, where the
    platform envelopes M1600 / S1600 / HLP400 / A160 / W80 over five lanes and carries HLP at 1.5;
  * his permanent factors are barrier 1.2, footpath 1.2, asphalt 2.0, and the haunch appears to ride with the dead
    load at 1.2, where the platform carries barriers in SDL (ADR-048) and the haunch in SDLp at 2.0 (ADR-054).

So this tool does not compare the two envelopes. It walks from the platform's own governing ULS row to his basis
ONE CHANGE AT A TIME, so each step's worth is read off separately and nothing is attributed by assertion:

  P   the platform as it stands - its governing ULS row from the full envelope
  S1  the same permanent factors, but HLP400 alone as the live load (his live model, platform factor 1.5)
  S2  + his HLP factor 1.98 instead of 1.5
  S3  + the haunch at the dead-load factor 1.2 instead of SDLp 2.0      (A04, analysis.haunch_as_dead_load)
  S4  + the barriers and footpath at 1.2 instead of SDLs 1.4 / SDLp 2.0 (A20, analysis.barrier_as_dead_load)
      = HIS BASIS

Every step is a real combination row evaluated by pdf2bim.model.combinations.combine on the platform's own
primitives - the same function that produces the reported envelope - so the arithmetic is the engine's. The haunch
and the barriers are taken as their own load cases through the part mechanism the two switches use, which is why
they can be re-factored without a second analysis run.

What this is NOT. It is not an adoption: no description is changed, neither switch is turned on in any project, and
no platform result moves. It is a measurement of what his stated basis is worth, so that the residual difference -
whatever is left at S4 - is the part that his basis does not explain. The report and design figures passed in are
his; they are never a target to tune to. Standards entries stay code-extracted-unverified.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

HIS = {"HLP": 1.98, "dead": 1.2, "barrier": 1.2, "surfacing": 2.0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--report-M", type=float, default=None, help="the report's girder ULS sagging M* (kNm)")
    ap.add_argument("--report-V", type=float, default=None, help="his design shear at the girder end (kN)")
    ap.add_argument("--actions-only", action="store_true",
                    help="print each barrier's carried ADR-048 action and ULS factor and stop, without the "
                         "envelope. The cheapest way to read the SELECTION this tool once got wrong (ADR-096), "
                         "and the figure P9.1's barrier route is checked against.")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions, combine
    from pdf2bim.model.loads import sdl_case, HAUNCH_DEAD_PART, BARRIER_DEAD_PART
    from pdf2bim.design.girder_design import _element_ends
    from standards.accessor import Standards

    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p_))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)

    if a.actions_only:
        # The selection only, with no envelope: which SDL part each barrier is carried in, and the ULS factor
        # that follows. This is the quantity ADR-096's bug got wrong, and it costs a model build rather than
        # tens of minutes of envelope. The case is built the DEFAULT way here, exactly as below.
        acts_only = sdl_case(doc, geo, mdl, allow_proposed=True)["barrier_actions"]
        for b in sorted(acts_only):
            part = acts_only[b]
            try:
                f = std.get(f"AS5100.2:load_factor:{part}").value["uls"]
            except Exception:
                f = None
            print(f"{b}\t{part}\t{'' if f is None else f}")
        return

    CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)

    Pr = CA["primitives"]
    prim, RS = dict(Pr["prim"]), Pr["response_set"]
    g_uls = std.get("AS5100.2:load_factor:HLP").value["uls"]
    f_sdlp = std.get("AS5100.2:load_factor:SDLp").value["uls"]
    f_sdls = std.get("AS5100.2:load_factor:SDLs").value["uls"]
    f_dlc = std.get("AS5100.2:load_factor:DLc").value["uls"]

    # The permanent parts, separated so each item can be carried at a stated factor WITHOUT negative-factor
    # bookkeeping. Every case below comes from the same part mechanism the two switches use.
    #   SDLp_nh   SDLp without the haunch            SDLp_nhb  SDLp without the haunch or barriers
    #   SDLs_nb   SDLs without the barriers          HAUNCH / BARRIER   each item alone
    # Earlier this tool re-factored a bundled item by adding its own case at a NEGATIVE factor. That is correct
    # arithmetic (tests/model/test_engineer_basis.py pins it) but it took each barrier's original factor from the
    # SWITCHED case, where every barrier already reads DLb, so the 1.4 branch never matched and the barriers were
    # relieved by 0.8 instead of their real 0.2. Building the rows from the separated parts removes the chance of
    # that class of mistake entirely: each term names the factor it is carried at.
    CH = sdl_case(doc, geo, mdl, allow_proposed=True, part=HAUNCH_DEAD_PART, haunch_part=HAUNCH_DEAD_PART)
    CB = sdl_case(doc, geo, mdl, allow_proposed=True, part=BARRIER_DEAD_PART, barrier_part=BARRIER_DEAD_PART)
    C_sdlp_nh = sdl_case(doc, geo, mdl, allow_proposed=True, part="SDLp", haunch_part=HAUNCH_DEAD_PART)
    C_sdlp_nhb = sdl_case(doc, geo, mdl, allow_proposed=True, part="SDLp", haunch_part=HAUNCH_DEAD_PART,
                          barrier_part=BARRIER_DEAD_PART)
    prim["_HAUNCH"] = {"s": RS.static(loads=CH["loads"])}
    prim["_BARRIER"] = {"s": RS.static(loads=CB["loads"])}
    prim["_SDLp_nh"] = {"s": RS.static(loads=C_sdlp_nh["loads"])}
    prim["_SDLp_nhb"] = {"s": RS.static(loads=C_sdlp_nhb["loads"])}
    if "SDLs" in prim:
        C_sdls_nb = sdl_case(doc, geo, mdl, allow_proposed=True, part="SDLs", barrier_part=BARRIER_DEAD_PART)
        prim["_SDLs_nb"] = {"s": RS.static(loads=C_sdls_nb["loads"])}
    # each barrier's ADR-048 action, read from the DEFAULT case (not the switched one, where all read DLb)
    acts = sdl_case(doc, geo, mdl, allow_proposed=True)["barrier_actions"]

    def row(name, terms):
        return {"ls": "ULS", "name": name, "t": terms}

    perm = [("DLc", f_dlc), ("SDLp", f_sdlp)] + ([("SDLs", f_sdls)] if "SDLs" in prim else [])
    # haunch at his dead-load factor: SDLp without it, plus it at 1.2
    perm_h = [("DLc", f_dlc), ("_SDLp_nh", f_sdlp), ("_HAUNCH", HIS["dead"])] \
        + ([("SDLs", f_sdls)] if "SDLs" in prim else [])
    # and the barriers likewise: every SDL part without them, plus them at 1.2
    perm_hb = [("DLc", f_dlc), ("_SDLp_nhb", f_sdlp), ("_HAUNCH", HIS["dead"]),
               ("_BARRIER", HIS["barrier"])] + ([("_SDLs_nb", f_sdls)] if "SDLs" in prim else [])
    steps = [
        ("S1  HLP400 alone, platform factors", perm + [("HLP", g_uls)]),
        ("S2  + his HLP factor 1.98", perm + [("HLP", HIS["HLP"])]),
        ("S3  + haunch at 1.2 (A04)", perm_h + [("HLP", HIS["HLP"])]),
        ("S4  + barriers at 1.2 (A20) = HIS BASIS", perm_hb + [("HLP", HIS["HLP"])]),
    ]
    out = {nm: combine([row(nm, t)], prim)["ULS"] for nm, t in steps}

    # the girder's element ends, and the response indices for M and V along it
    ends = _element_ends(CA, mdl, geo, a.girder)
    ends.sort()
    E = CA["envelopes"]["ULS"]
    names = CA["names"] if "names" in CA else Pr["names"]

    ix = {n: i for i, n in enumerate(names)}
    # chainage of each element end along the girder chord, so a shear response can be placed too
    ch_of = {(el, end): ch for ch, _i, el, end in ends}

    def pick(kind):
        """(value, index, chainage, name) of the response of this kind on this girder that governs the envelope.

        M: the largest sagging (max) moment, which is the demand the report tabulates. V: the largest |V| at any
        element end - the platform's own definition, as the comparison report records it. The two are different
        responses at different places, so each is found on its own; M{end} and V{end} are separate names."""
        best = None
        for (el, end), ch in ch_of.items():
            for q in ((f"M{end}",) if kind == "M" else (f"V{end}",)):
                i = ix.get(("G", el, q))
                if i is None:
                    continue
                v = E["max"][i] if kind == "M" else max(abs(E["max"][i]), abs(E["min"][i]))
                if best is None or v > best[0]:
                    best = (v, i, ch, ("G", el, q))
        return best

    print(f"description : {a.description}")
    print(f"girder      : {a.girder}, {len(ends)} element ends")
    print(f"platform    : HLP at {g_uls:g}, SDLp {f_sdlp:g}, SDLs {f_sdls:g}, DLc {f_dlc:g}")
    print(f"his basis   : HLP400 alone at {HIS['HLP']:g} (1.8 x 1.1), haunch and barriers at {HIS['dead']:g}, "
          f"surfacing at {HIS['surfacing']:g}")
    print(f"barriers    : {', '.join(f'{b} ({acts[b]})' for b in sorted(acts))}")
    print(f"haunch      : {abs(CH['total_kN']):,.0f} kN; barriers and footpath {abs(CB['total_kN']):,.0f} kN\n")

    for kind, label, unit, rep in (("M", "SAGGING MOMENT M*", "kNm", a.report_M),
                                   ("V", "SHEAR V*", "kN", a.report_V)):
        b = pick(kind)
        if b is None:
            continue
        v0, i, ch, nm = b
        print(f"{label} on {a.girder}  (response {nm or i}, chainage {ch:.3f})")
        print(f"   {'step':44s} {'value':>10s} {'vs platform':>12s}" + (f" {'vs his':>9s}" if rep else ""))
        base = v0

        def show(tag, val):
            s = f"   {tag:44s} {val:10,.1f} {100 * (val / base - 1):+11.1f}%"
            if rep:
                s += f" {100 * (abs(val) / abs(rep) - 1):+8.1f}%"
            print(s)

        show("P   platform, governing ULS row", v0)
        for nm_, _ in steps:
            o = out[nm_]
            val = o["max"][i] if kind == "M" else max(abs(o["max"][i]), abs(o["min"][i]))
            show(nm_, val)
        if rep:
            print(f"   {'his figure':44s} {rep:10,.1f}")
            fin = out[steps[-1][0]]
            vf = fin["max"][i] if kind == "M" else max(abs(fin["max"][i]), abs(fin["min"][i]))
            print(f"   -> his basis explains {100 * (1 - (abs(vf) - abs(rep)) / (abs(v0) - abs(rep))):.0f} % of the "
                  f"gap; the residual is {100 * (abs(vf) / abs(rep) - 1):+.1f} % ({abs(vf) - abs(rep):+,.0f} {unit})"
                  if abs(v0) != abs(rep) else "")
        print()

    print("Each step is a combination row evaluated by pdf2bim.model.combinations.combine on the platform's own "
          "primitives. Nothing is adopted: no description is changed, neither switch is on in any project, and no "
          "platform result moves. The figures compared against are the engineer's, not a target. Standards entries "
          "remain code-extracted-unverified.")


if __name__ == "__main__":
    main()
