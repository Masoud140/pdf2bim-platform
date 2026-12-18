#!/usr/bin/env python3
"""A08: what is left of the SLS soffit-stress gap — the STAGING SPLIT and the SOFFIT SECTION MODULUS.

    python3 tools/sls_stress_split.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05 --t 0.5

Where this sits. The SLS limit is settled (Cl 8.6.2.1, 0.5 sqrt of the lesser of f'c and f'cp -> 3.15 MPa on SB42).
The SLS COMBINATION is settled and ruled out (tools/sls_combination_split.py: the designer's PE + Transient +
0.7 Thermal gives 98.9 % of the platform's envelope and HLP-only traffic 96.6 %). The A09 loss band is now measured
on this girder too (tools/loss_sensitivity.py on 42-S1-05: 1,083.8 to 1,125.7 MPa, 3.8 % of the baseline). So the
remaining difference between the platform's soffit tension and the report's limit must be in how that demand and
that prestress are turned into a stress: the split of moment between the girder-alone and the composite stage, and
the section modulus each stage is divided by.

This tool does not re-derive any of that by hand. It runs the real station through
`pdf2bim.design.girder_design.checks_along` (one station, keep_inputs=True) and then re-runs the SAME tested
`pdf2bim.design.girder_sls.staged` with one input changed at a time, so every number printed comes out of the
engine that produces the platform's reported value:

  1. the staged inputs as the platform forms them: Mnc (girder alone: self weight + wet deck x the DLc SLS factor)
     and Ms (the SLS envelope without DLc, on the composite section), with Ns and the free strains;
  2. the uncracked transformed section moduli the two stages are divided by: Zb of the girder alone about its own
     centroid, and Zb of the composite section about the composite centroid;
  3. the soffit stress built up term by term - prestress alone, + Mnc, + Ms, + free strains - each a staged() run,
     not an arithmetic decomposition, so the sum is exact by construction;
  4. two staging what-ifs that BOUND the split: all of (Mnc + Ms) carried by the composite section, and all of it
     carried by the girder alone. The platform's answer sits between them, and the width of that span is the most
     the staging assumption can be worth;
  5. the A09 band in SLS currency: the soffit stress with every strand's effective prestress scaled to the band's
     ends, which says how many MPa of the gap the unknown loss inputs could account for.

Nothing is adopted and no description is written. The staging split itself is a DEFINITION (when the deck is taken
to act compositely, and what the girder carries alone) - if it turns out to matter, it is the designer's to settle,
not the platform's to change. Standards entries stay code-extracted-unverified.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def _sections(sec, lv):
    """Girder-alone and composite uncracked transformed properties, as girder_sls.staged forms them."""
    from pdf2bim.design.flexure import Section, elastic
    S = Section(copy.deepcopy(sec.conc), copy.deepcopy(sec.bars), copy.deepcopy(sec.tend))
    Sg = Section([c for c in S.conc if c.get("grp") == "girder"],
                 [b for b in S.bars if b.get("grp") == "girder"], S.tend)
    Eg, Ht = lv["Eg"], lv["Dtot"]
    g, c = elastic(Sg, Eg), elastic(S, Eg)
    # Zb about the soffit fibre (depth Dtot from the deck top). The girder-alone fibre is the same soffit.
    return {"girder": {**g, "yb": Ht - g["yc"], "Zb": g["I"] / (Ht - g["yc"])},
            "composite": {**c, "yb": Ht - c["yc"], "Zb": c["I"] / (Ht - c["yc"])}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--t", type=float, default=0.5, help="station as a fraction of the girder (default mid-span)")
    ap.add_argument("--band", type=float, nargs=2, default=None,
                    help="the A09 band ends in MPa (mean effective strand stress), e.g. --band 1083.8 1125.7")
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.combinations import combined_actions
    from pdf2bim.design.girder_design import checks_along
    from pdf2bim.design.girder_sls import staged
    from standards.accessor import Standards

    std = Standards()
    p_ = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p_))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    CA = combined_actions(doc, geo, S, mdl, std, allow_proposed=True)

    out = checks_along(doc, geo, S, CA, mdl, std, a.girder, allow_proposed=True,
                       stations=[a.t], keep_inputs=True)
    st = next((q for q in out["rows"] if abs(q["t"] - a.t) < 1e-9), None)
    if st is None:
        raise SystemExit(f"station t = {a.t} is not an open station of {a.girder}")
    sag = st["sag"]
    I = sag["_in"]
    sec, lv, lim = I["sec"], I["lv"], I["lim"]
    Mnc, Ms, Ns, Mu, Nu, free = I["Mnc"], I["Ms"], I["Ns"], I["Mu"], I["Nu"], I["free"]

    def soffit(Mnc_, Ms_, free_=free, scale=None):
        s = sec
        if scale is not None:
            s = copy.deepcopy(sec)
            for t in s.tend:
                t["sp"] = t["sp"] * scale
        o = staged(s, lv, Mnc_, Ms_, Ns, Mu, Nu, std, lim["fscr"], lim["ftcr"], lim["fscrT"],
                   free=free_, why=lim["why"])
        return o["sv"]["girBot"], o

    full, o_full = soffit(Mnc, Ms)
    # 0. the engine reproduces the reported value exactly from the captured inputs (a check, not a new number)
    rep = sag["soffit_sls"]
    print(f"description   : {a.description}")
    print(f"girder        : {a.girder}, station t = {a.t:g} (x = {st['x_m']:.3f} m), {st['n_strands']} strands")
    print(f"reproduced    : soffit {full:+.3f} MPa from the captured inputs against the reported "
          f"{rep:+.3f} MPa (difference {full - rep:+.2e})")
    print(f"limit         : {o_full['fct_uncracked_bonded']:.3f} MPa (0.5 sqrt, {o_full['fct_basis']['why']}), "
          f"{o_full['fct_uncracked']:.3f} MPa plain — tension positive\n")

    P = _sections(sec, lv)
    print("SECTION MODULUS AT THE SOFFIT (uncracked transformed, reference Eg)")
    for k in ("girder", "composite"):
        q = P[k]
        print(f"   {k:10s}: A {q['A'] / 1e3:10,.1f} x10^3 mm2   yb {q['yb']:7.1f} mm   "
              f"I {q['I'] / 1e9:10,.3f} x10^9 mm4   Zb {q['Zb'] / 1e6:9,.3f} x10^6 mm3")
    print(f"   composite Zb is {100 * (P['composite']['Zb'] / P['girder']['Zb'] - 1):+.1f} % on the girder alone\n")

    print("STAGING SPLIT AS THE PLATFORM FORMS IT")
    print(f"   Mnc (girder alone, self weight + wet deck x DLc SLS factor) : {Mnc:12,.1f} kNm")
    print(f"   Ms  (SLS envelope without DLc, composite section)           : {Ms:12,.1f} kNm")
    print(f"   total                                                      : {Mnc + Ms:12,.1f} kNm")
    print(f"   Ns {Ns:,.1f} kN; free strains: {'none' if not free else 'temperature gradient + deck differential shrinkage'}\n")

    print("SOFFIT STRESS BUILT UP, ONE staged() RUN PER LINE (tension +)")
    steps = [("prestress alone (Mnc = 0, Ms = 0, no free strains)", soffit(0.0, 0.0, None)[0]),
             ("+ Mnc on the girder alone", soffit(Mnc, 0.0, None)[0]),
             ("+ Ms on the composite section", soffit(Mnc, Ms, None)[0]),
             ("+ free strains (gradient + differential shrinkage) = reported", full)]
    prev = None
    for title, v in steps:
        d = "" if prev is None else f"   ({v - prev:+8.3f})"
        print(f"   {title:58s}{v:+9.3f} MPa{d}")
        prev = v
    print()

    print("WHAT THE STAGING SPLIT IS WORTH (the same total moment, carried differently)")
    allc = soffit(0.0, Mnc + Ms, None)[0]
    allg = soffit(Mnc + Ms, 0.0, None)[0]
    plat = soffit(Mnc, Ms, None)[0]
    print(f"   all {Mnc + Ms:,.0f} kNm on the COMPOSITE section      : {allc:+9.3f} MPa")
    print(f"   the platform's split (Mnc girder / Ms composite) : {plat:+9.3f} MPa")
    print(f"   all {Mnc + Ms:,.0f} kNm on the GIRDER ALONE         : {allg:+9.3f} MPa")
    print(f"   -> the split can be worth at most {abs(allg - allc):.3f} MPa, and the platform sits "
          f"{abs(plat - allc):.3f} MPa from the composite-only bound\n")

    if a.band:
        lo, hi = sorted(a.band)
        base_sp = sum(t["sp"] for t in sec.tend) / len(sec.tend)
        print(f"THE A09 LOSS BAND IN SLS CURRENCY (mean effective strand stress now {base_sp:,.1f} MPa at this station)")
        for label, v in (("band low", lo), ("baseline", base_sp), ("band high", hi)):
            s_, _ = soffit(Mnc, Ms, free, scale=v / base_sp)
            print(f"   {label:10s} {v:8,.1f} MPa -> soffit {s_:+8.3f} MPa   ({s_ - full:+.3f} on the reported)")
        s_lo = soffit(Mnc, Ms, free, scale=lo / base_sp)[0]
        s_hi = soffit(Mnc, Ms, free, scale=hi / base_sp)[0]
        print(f"   -> the whole loss band moves the soffit stress by {abs(s_lo - s_hi):.3f} MPa\n")

    print("Every value above comes from pdf2bim.design.girder_sls.staged on the station's real section: the "
          "decomposition is successive runs of the engine, not hand arithmetic. Nothing is adopted, no description "
          "is written, and the staging split stays a definition for the designer. Standards entries remain "
          "code-extracted-unverified.")


if __name__ == "__main__":
    main()
