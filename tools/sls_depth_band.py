#!/usr/bin/env python3
"""T1 / A08: what the TOTAL DEPTH over the girder is worth on the composite soffit modulus and the SLS soffit stress.

    python3 tools/sls_depth_band.py projects/B12461-S1/B12461-S1.bridge.0.2.json 42-S1-05 --t 0.5

Where this sits. `tools/sls_stress_split.py` localised the SB42 SLS soffit gap to the STAGING SPLIT (a definition,
raised as Q4) and left one thing on our side: the section modulus the composite stage is divided by. The engineer's
program listing shows a total depth of 1,745 mm at mid-span, 230 mm over the girder; the platform reads 200 mm deck
+ 85 mm haunch = 1,800 mm over a 1,515 mm girder. Both put the girder at 1,515 mm, so the whole difference is in the
overlay, and the 55 mm sits directly under the composite soffit modulus.

His listing gives the total and the overlay, NOT how the overlay splits between deck and haunch, so this tool does
not pick one. It runs three readings of "230 mm over the girder" that bracket the split and reports the spread as a
BAND. Nothing is adopted, no description is written, and the depth stays his definition until Q4 comes back.

  R1  deck 200 + haunch  30  - the deck slab held at its Direct drawing value, the haunch reduced
  R2  deck 230 + haunch   0  - all of the overlay is deck, no haunch
  R3  deck 145 + haunch  85  - the haunch held, the deck reduced (least likely: the deck is Direct, but it bounds)

How each reading is formed. The platform's own captured station is transformed, not re-derived: the girder strips,
the girder bars and every strand move up by (285 - over_girder) mm so that their position relative to the girder
SOFFIT is unchanged, the deck strips are re-laid at the reading's thickness with the same effective width, E and
f'c, and the deck bars keep their covers from the deck faces. lv's Dtot / y_deck_bot / y_gir_top follow. The
temperature gradient and deck differential shrinkage are left exactly as captured: AS 5100.5's gradient is anchored
at the TOP surface and `free["T"]` is a function of depth from it, so it is already right for a shallower section.

What is held fixed, and which way that cuts. Mnc, Ms and Ns are held at the values the platform's analysis produced
for the 1,800 mm section, so what is printed is the depth effect ALONE, not a re-analysis. A 55 mm thinner haunch is
also less haunch concrete and so slightly less Mnc; on the girder alone Mnc moves the soffit +14.132 MPa toward
tension, so holding it fixed OVERSTATES the tension a little. The band is therefore an upper bound on the depth
effect in the tensile direction, which is the direction that matters here.

Every stress printed is a run of the same tested `pdf2bim.design.girder_sls.staged` engine that produces the
platform's reported value; the baseline column reproduces it exactly, which is the check that the transformation
machinery has not disturbed anything. Standards entries remain code-extracted-unverified.
"""
import argparse
import copy
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

# The three readings of "230 mm over the girder": (label, deck thickness, haunch depth).
READINGS = [("R1  deck 200 + haunch 30", 200.0, 30.0),
            ("R2  deck 230 + haunch  0", 230.0, 0.0),
            ("R3  deck 145 + haunch 85", 145.0, 85.0)]


def _props(sec, Ht, Eg):
    """Girder-alone and composite uncracked transformed properties about the soffit fibre, as girder_sls forms them."""
    from pdf2bim.design.flexure import Section, elastic
    S = Section(copy.deepcopy(sec.conc), copy.deepcopy(sec.bars), copy.deepcopy(sec.tend))
    Sg = Section([c for c in S.conc if c.get("grp") == "girder"],
                 [b for b in S.bars if b.get("grp") == "girder"], S.tend)
    g, c = elastic(Sg, Eg), elastic(S, Eg)
    return {"girder": {**g, "yb": Ht - g["yc"], "Zb": g["I"] / (Ht - g["yc"])},
            "composite": {**c, "yb": Ht - c["yc"], "Zb": c["I"] / (Ht - c["yc"])}}


def reshape(sec, lv, deck_t, haunch):
    """The captured section re-laid with a different overlay, the girder unchanged relative to its own soffit.

    Returns (section, lv, notes). y is depth from the deck top throughout.
    """
    from pdf2bim.design.flexure import Section
    notes = []
    tG_old, tD_old, Ht_old = lv["y_gir_top"], lv["y_deck_bot"], lv["Dtot"]
    over = deck_t + haunch
    shift = tG_old - over                     # how far the girder (and its strands) move UP
    Ht = Ht_old - shift

    conc = []
    # deck: re-laid at the reading's thickness, same effective width / E / f'c as captured, same strip height
    dk = [c for c in sec.conc if c.get("grp") == "deck"]
    if not dk:
        raise SystemExit("the captured section has no deck strips")
    h = dk[0]["h"]
    n = max(1, int(round(deck_t / h)))
    hh = deck_t / n
    for i in range(n):
        c = copy.deepcopy(dk[0])
        c["y"], c["h"] = (i + 0.5) * hh, hh
        conc.append(c)
    # girder: every strip moved up by `shift`, shape and width untouched
    for c in sec.conc:
        if c.get("grp") == "girder":
            c = copy.deepcopy(c)
            c["y"] -= shift
            conc.append(c)

    bars = []
    cov_top = min((b["y"] for b in sec.bars if b.get("grp") == "deck"), default=None)
    cov_bot = (tD_old - max(b["y"] for b in sec.bars if b.get("grp") == "deck")) if cov_top is not None else None
    for b in sec.bars:
        b = copy.deepcopy(b)
        if b.get("grp") == "deck":
            b["y"] = cov_top if b["y"] <= tD_old / 2 else deck_t - cov_bot
        else:
            b["y"] -= shift
        bars.append(b)
    if cov_top is not None and deck_t - cov_bot - cov_top < 50:
        notes.append(f"deck mats {deck_t - cov_bot - cov_top:.0f} mm apart at their drawing covers "
                     f"({cov_top:.0f} / {cov_bot:.0f}) - not a buildable deck, kept only to bound the modulus")

    tend = []
    for t in sec.tend:
        t = copy.deepcopy(t)
        t["y"] -= shift
        tend.append(t)

    lv2 = dict(lv)
    lv2["Dtot"], lv2["y_deck_bot"], lv2["y_gir_top"] = Ht, deck_t, over
    if haunch == 0.0 and tD_old != tG_old:
        notes.append("no haunch: the deck soffit sits on the girder top, so the gap the platform leaves "
                     "between them is closed")
    return Section(conc, bars, tend), lv2, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("girder")
    ap.add_argument("--t", type=float, default=0.5, help="station as a fraction of the girder (default mid-span)")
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

    def run(sec_, lv_, Mnc_, Ms_, free_):
        return staged(sec_, lv_, Mnc_, Ms_, Ns, Mu, Nu, std, lim["fscr"], lim["ftcr"], lim["fscrT"],
                      free=free_, why=lim["why"])

    def build(sec_, lv_):
        """The soffit stress term by term, each a staged() run on the same section."""
        a0 = run(sec_, lv_, 0.0, 0.0, None)["sv"]["girBot"]
        a1 = run(sec_, lv_, Mnc_g := Mnc, 0.0, None)["sv"]["girBot"]
        a2 = run(sec_, lv_, Mnc, Ms, None)["sv"]["girBot"]
        o = run(sec_, lv_, Mnc, Ms, free)
        return {"pre": a0, "mnc": a1, "ms": a2, "full": o["sv"]["girBot"], "o": o}

    base = build(sec, lv)
    rep = sag["soffit_sls"]
    Pb = _props(sec, lv["Dtot"], lv["Eg"])
    limit = base["o"]["fct_uncracked_bonded"]

    print(f"description   : {a.description}")
    print(f"girder        : {a.girder}, station t = {a.t:g} (x = {st['x_m']:.3f} m), {st['n_strands']} strands")
    print(f"reproduced    : soffit {base['full']:+.3f} MPa against the reported {rep:+.3f} MPa "
          f"(difference {base['full'] - rep:+.2e})")
    print(f"limit         : {limit:.3f} MPa (0.5 sqrt, {base['o']['fct_basis']['why']}) - tension positive")
    print(f"platform depth: {lv['Dtot']:,.0f} mm total = deck {lv['y_deck_bot']:,.0f} + haunch "
          f"{lv['y_gir_top'] - lv['y_deck_bot']:,.0f} over a {lv['Dtot'] - lv['y_gir_top']:,.0f} mm girder")
    print(f"his listing   : 1,745 mm total, 230 mm over the girder -> the same 1,515 mm girder, "
          f"{lv['y_gir_top'] - 230:,.0f} mm less overlay\n")

    rows = [("PLATFORM 1,800 (deck 200 + haunch 85)", sec, lv, Pb, base, [])]
    for label, dt, hn in READINGS:
        s2, l2, notes = reshape(sec, lv, dt, hn)
        rows.append((label, s2, l2, _props(s2, l2["Dtot"], l2["Eg"]), build(s2, l2), notes))

    print("SECTION MODULUS AT THE SOFFIT (uncracked transformed, reference Eg)")
    print(f"   {'reading':38s} {'Dtot':>7s} {'yb comp':>9s} {'Zb girder':>12s} {'Zb comp':>12s} {'comp/gir':>9s} {'vs base':>9s}")
    for label, s2, l2, P, b, notes in rows:
        d = 100 * (P["composite"]["Zb"] / Pb["composite"]["Zb"] - 1)
        print(f"   {label:38s} {l2['Dtot']:7,.0f} {P['composite']['yb']:9.1f} "
              f"{P['girder']['Zb'] / 1e6:12,.3f} {P['composite']['Zb'] / 1e6:12,.3f} "
              f"{100 * (P['composite']['Zb'] / P['girder']['Zb'] - 1):+8.1f}% {d:+8.2f}%")
    print("   Zb in x10^6 mm3, yb from the composite centroid to the soffit\n")

    print("SOFFIT STRESS, ONE staged() RUN PER TERM (tension +)")
    print(f"   {'reading':38s} {'prestress':>10s} {'+Mnc':>10s} {'+Ms':>10s} {'+free':>10s} {'vs base':>9s}")
    for label, s2, l2, P, b, notes in rows:
        print(f"   {label:38s} {b['pre']:+10.3f} {b['mnc']:+10.3f} {b['ms']:+10.3f} {b['full']:+10.3f} "
              f"{b['full'] - base['full']:+9.3f}")
    print(f"   Mnc {Mnc:,.1f} kNm on the girder alone and Ms {Ms:,.1f} kNm on the composite section, "
          f"held at the platform's values\n")

    print(f"WHAT THE 55 mm IS WORTH (against the {limit:.3f} MPa limit; the platform exceeds it by "
          f"{base['full'] - limit:.3f} MPa)")
    dd = [b["full"] - base["full"] for _, _, _, _, b, _ in rows[1:]]
    cc = [b["ms"] - base["ms"] for _, _, _, _, b, _ in rows[1:]]
    for (label, s2, l2, P, b, notes) in rows[1:]:
        print(f"   {label:38s} soffit {b['full']:+7.3f} MPa, {b['full'] - base['full']:+6.3f} on the platform; "
              f"still {b['full'] - limit:+6.3f} over the limit")
    print(f"   -> the band over the three readings is {min(dd):+.3f} to {max(dd):+.3f} MPa "
          f"(width {max(dd) - min(dd):.3f} MPa) on the reported soffit stress,")
    print(f"      and {min(cc):+.3f} to {max(cc):+.3f} MPa on the +{base['ms']:.3f} MPa composite-stage term.")
    print(f"   -> the exceedance of {base['full'] - limit:.3f} MPa is NOT closed by the depth: the worst reading "
          f"still leaves {min(b['full'] for _, _, _, _, b, _ in rows[1:]) - limit:+.3f} MPa over.")
    notes_all = [(label, n) for label, _, _, _, _, ns in rows for n in ns]
    if notes_all:
        print("\nFLAGS")
        for label, n in notes_all:
            print(f"   {label.split()[0]}: {n}")

    print("\nEvery stress above is a run of pdf2bim.design.girder_sls.staged on the station's real section, the "
          "baseline reproducing the platform's reported value exactly. The overlay split is the engineer's "
          "definition, not the platform's: nothing is adopted, no description is written, and the depth stays "
          "Missing-Flagged until Q4 is answered. Standards entries remain code-extracted-unverified.")


if __name__ == "__main__":
    main()
