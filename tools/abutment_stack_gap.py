#!/usr/bin/env python3
"""A10 / T8: what sits at an abutment that the model does not carry, and how much of the under-read it can hold.

    python3 tools/abutment_stack_gap.py projects/B12461-S1/B12461-S1.bridge.0.2.json A \
        --table1 4686 --platform 2868

Why this exists
---------------
After both of A10's like-for-like fixes — grouping across the models each drawing 0201 range straddles (ADR-100)
and the reading location (ADR-103) — every abutment pile group still reads 13 to 40 per cent BELOW table 1, with
no identified cause. This tool tests the one candidate the pier already taught us to look for.

`tools/pier_weight.py` exists because the integrated model carries the sill at the pile heads and **nothing above
it**: at a pier, the blade wall or the columns and headstock between the sill and the bearing seats are not
members in the model, so A12 computed that weight and added it to the pier comparison. **The same was never done
at an abutment.** This tool measures whether there is anything there to add:

    h_stack = mean(bearing seat RL) - (pile rl_top + sill depth)

all four from Direct drawing values. Where `h_stack` is positive, that much abutment structure is missing from
both the model and the comparison; where it is zero or negative the seat sits on the sill and there is nothing
unmodelled, which is a result in its own right.

What it computes, and what it refuses to
----------------------------------------
  * **Column extensions** — Direct: one Ø(pile diameter) column per pile over `h_stack` at the substructure
    concrete density. This is the part that can be computed without any missing dimension.
  * **Fill bearing on the buried sill** — where `h_stack` is positive the sill is that far below the seats and
    the road, so fill sits on it. The load is `sill width x h_stack x gamma_fill` PER METRE of sill, because
    **the abutment sill length is not dimensioned in the Sydney Gateway descriptions** (`headstock.length` is
    absent on all six). The tool therefore reports a load per metre and REFUSES to produce a total: inventing
    that length is exactly what the project forbids.
  * `gamma_fill` comes from `supports[].backfill`, which is **Missing - Flagged** on every example bridge with an
    Assumed D-1 override, so the fill figure is given as a BAND over the assumed value and the density the
    description's own note cites, and never as a single number.
  * **The diagnostic**, clearly labelled as one: the sill length at which the computable parts would account for
    the whole measured gap. That is a question to put to the designer ("is the sill this long?"), not a value to
    adopt, and the tool says so in its own output.

Nothing here is adopted, no description is written and no platform number changes. Drawing 0201 table 1 remains
a SOFT benchmark (ADR-094).
"""
import argparse
import json
import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))

import pier_weight as PW   # noqa: E402

#: The compacted-fill density each description's own backfill note cites from report table 2-4, against the
#: Assumed D-1 value the override carries. Both are reported; neither is adopted.
NOTE_GAMMA = 22.0


def pile_group_extent(sup):
    """Distance (m) between the outermost pile heads of this support, from their Direct E / N coordinates.

    This is a LOWER BOUND on the sill length and not an estimate of it: a sill that caps a line of piles is at
    least as long as the line, before any end overhang. It lets the fill load on the buried sill be bounded from
    below with no invented dimension — the real sill is longer, so the bound is conservative in the direction
    that matters (it understates the missing load, so it cannot overstate how much of the gap is explained).
    """
    pts = []
    for q in sup.get("piles") or []:
        E, N = PW._v(q.get("E")), PW._v(q.get("N"))
        if E is not None and N is not None:
            pts.append((float(E), float(N)))
    if len(pts) < 2:
        return None, len(pts)
    worst = 0.0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            worst = max(worst, math.dist(pts[i], pts[j]))
    return worst, len(pts)


def backfill_gamma(sup):
    """(assumed gamma, tag) from supports[].backfill — the value the model's earth-pressure case uses."""
    for r in PW._rows(sup.get("backfill")):
        g = PW._v(r.get("gamma"))
        if g is not None:
            return float(g)
    rows = (sup.get("backfill") or {}).get("rows") or []
    for r in rows:
        for ov in (r.get("overrides") or []):
            v = ov.get("value") or {}
            if isinstance(v, dict) and v.get("gamma") is not None:
                return float(v["gamma"])
    return None


def analyse(doc, support_id, table1=None, platform=None):
    sup = next((s for s in doc.get("supports", []) if str(s.get("id")) == str(support_id)), None)
    if sup is None:
        raise SystemExit(f"support {support_id} not in this description")
    hs = PW._rows(sup.get("headstock"))
    if not hs:
        raise SystemExit(f"support {support_id} has no headstock row")
    b = PW._v(hs[0].get("width"))
    d_sill = PW._v(hs[0].get("depth"))
    L = PW._v(hs[0].get("length"))
    piles = sup.get("piles") or []
    rl = [PW._v(p.get("rl_top")) for p in piles if PW._v(p.get("rl_top")) is not None]
    D = PW._v((piles[0] or {}).get("diameter")) if piles else None
    seats = PW.seat_levels(doc, support_id)
    gamma, gamma_el = PW.substructure_density(doc)
    if not (rl and seats and d_sill is not None and D is not None):
        raise SystemExit(f"support {support_id}: pile rl_top / diameter, headstock depth or bearing top_rl missing")
    rl_top = sum(rl) / len(rl)
    seat = sum(seats) / len(seats)
    sill_top = rl_top + d_sill / 1000.0
    h = seat - sill_top
    out = {"support": support_id, "n_piles": len(piles), "pile_diameter_m": float(D) / 1000.0,
           "rl_top": rl_top, "sill_depth_m": d_sill / 1000.0, "sill_top_rl": sill_top, "seat_rl": seat,
           "h_stack_m": h, "sill_width_m": None if b is None else b / 1000.0, "sill_length_m": L,
           "density": gamma, "density_element": gamma_el, "gamma_fill_assumed": backfill_gamma(sup),
           "table1": table1, "platform": platform}
    if h <= 0:
        out["verdict"] = ("the bearing seat is at or below the top of the modelled sill, so NOTHING sits above it: "
                          "there is no unmodelled abutment stack here and this candidate is ruled out for this "
                          "support")
        return out
    out["column_kN_per_pile"] = math.pi / 4.0 * (float(D) / 1000.0) ** 2 * h * gamma
    if b is not None:
        gf = out["gamma_fill_assumed"]
        out["fill_kN_per_m_assumed"] = None if gf is None else (b / 1000.0) * h * gf
        out["fill_kN_per_m_note"] = (b / 1000.0) * h * NOTE_GAMMA
    ext, npts = pile_group_extent(sup)
    out["pile_group_extent_m"] = ext
    out["pile_coords_used"] = npts
    if ext and out.get("fill_kN_per_m_assumed"):
        # Lower bound on the fill carried by the buried sill: the sill is at least as long as the pile line.
        out["fill_lower_bound_kN_per_pile"] = out["fill_kN_per_m_assumed"] * ext / len(piles)
        out["fill_lower_bound_note_kN_per_pile"] = out["fill_kN_per_m_note"] * ext / len(piles)
    if table1 is not None and platform is not None:
        gap = float(table1) - float(platform)
        out["gap_kN"] = gap
        out["gap_pct"] = 100.0 * (float(platform) / float(table1) - 1.0)
        rem = gap - out["column_kN_per_pile"]
        out["remainder_after_columns_kN"] = rem
        out["columns_share_pct"] = 100.0 * out["column_kN_per_pile"] / gap if gap else None
        lb = out.get("fill_lower_bound_kN_per_pile")
        if lb is not None and gap:
            out["bounded_total_kN_per_pile"] = out["column_kN_per_pile"] + lb
            out["bounded_share_pct"] = 100.0 * out["bounded_total_kN_per_pile"] / gap
            out["remainder_after_bound_kN"] = gap - out["bounded_total_kN_per_pile"]
        per_m = out.get("fill_kN_per_m_assumed")
        if per_m and rem > 0:
            # DIAGNOSTIC ONLY: the sill length at which the fill on it, shared equally between the piles of this
            # support, would carry the remainder. A question for the designer, not a value to adopt.
            out["sill_length_that_would_close_m"] = rem * len(piles) / per_m
    return out


def report(r):
    print(f"\nABUTMENT {r['support']} — what sits above the modelled sill  ({r['n_piles']} piles, "
          f"Ø{r['pile_diameter_m'] * 1000:.0f})")
    print(f"   pile rl_top                {r['rl_top']:8.3f} m   (0201 table 1, Direct)")
    print(f"   + sill depth               {r['sill_depth_m']:8.3f} m   (headstock depth, Direct)")
    print(f"   = top of the modelled sill {r['sill_top_rl']:8.3f} m")
    print(f"   mean bearing seat RL       {r['seat_rl']:8.3f} m   (top_rl - bearing_height, Direct)")
    print(f"   = h_stack                  {r['h_stack_m']:8.3f} m")
    if r["h_stack_m"] <= 0:
        print(f"\n   {r['verdict']}.")
        return
    print(f"\n   {r['h_stack_m']:.3f} m of abutment structure sits between the modelled sill and the bearings, and")
    print(f"   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12")
    print(f"   (tools/pier_weight.py); the abutment equivalent never was.")
    print(f"\n   COMPUTABLE FROM DIRECT VALUES")
    print(f"      column extension, one per pile: pi/4 x {r['pile_diameter_m']:.3f}^2 x {r['h_stack_m']:.3f} x "
          f"{r['density']:.1f} = {r['column_kN_per_pile']:,.0f} kN/pile")
    if r.get("fill_kN_per_m_assumed"):
        print(f"      fill bearing on the buried sill, PER METRE of sill: {r['sill_width_m']:.3f} x "
              f"{r['h_stack_m']:.3f} x gamma")
        print(f"         = {r['fill_kN_per_m_assumed']:,.0f} kN/m at the Assumed gamma "
              f"{r['gamma_fill_assumed']:.0f} (D-1, Missing - Flagged)")
        print(f"         = {r['fill_kN_per_m_note']:,.0f} kN/m at the {NOTE_GAMMA:.0f} the description's own "
              f"backfill note cites (report table 2-4)")
    if r.get("fill_lower_bound_kN_per_pile") is not None:
        print(f"      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the "
              f"pile line it caps,")
        print(f"         {r['pile_group_extent_m']:.2f} m between the outermost of this support's "
              f"{r['pile_coords_used']} pile heads (Direct E / N, 0201 table 1),")
        print(f"         so the fill is at least {r['fill_lower_bound_kN_per_pile']:,.0f} kN/pile at the Assumed "
              f"gamma ({r['fill_lower_bound_note_kN_per_pile']:,.0f} at {NOTE_GAMMA:.0f}).")
        print(f"         The real sill is longer than the pile line, so this UNDERSTATES the missing load.")
        print(f"      CONDITIONAL, and this is not a detail: whether fill BEARS on the buried sill depends on the "
              f"construction")
        print(f"         detail. These abutments sit inside a reinforced soil wall, and such a wall may carry its "
              f"own fill on its")
        print(f"         reinforcement layers rather than on the sill below. The COLUMN EXTENSIONS are certain — "
              f"the structure")
        print(f"         exists and is unmodelled — but the fill term is a bounded CANDIDATE until the designer "
              f"says which.")
    if r["sill_length_m"] is None:
        print(f"\n   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description "
              f"(`headstock.length` absent),")
        print(f"      so the fill load cannot be totalled and the tool will not invent it. This is a data "
              f"request, not a modelling error.")
    if r.get("gap_kN") is not None:
        print(f"\n   AGAINST THE MEASURED UNDER-READ")
        print(f"      drawing 0201 table 1 {r['table1']:,.0f} kN, platform at the pile head "
              f"{r['platform']:,.0f} kN, gap {r['gap_kN']:,.0f} kN ({r['gap_pct']:+.1f} %)")
        print(f"      the column extensions account for {r['column_kN_per_pile']:,.0f} kN, "
              f"{r['columns_share_pct']:.1f} % of it — real, and NOT the explanation on its own")
        print(f"      remainder {r['remainder_after_columns_kN']:,.0f} kN/pile")
        if r.get("bounded_share_pct") is not None:
            print(f"      with the fill lower bound as well: at least "
                  f"{r['bounded_total_kN_per_pile']:,.0f} kN/pile, "
                  f"{r['bounded_share_pct']:.1f} % of the gap, leaving "
                  f"{r['remainder_after_bound_kN']:,.0f} kN/pile unexplained")
        if r.get("sill_length_that_would_close_m"):
            print(f"      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were "
                  f"{r['sill_length_that_would_close_m']:.1f} m long")
            print(f"      (at the Assumed gamma, shared equally between the {r['n_piles']} piles). Whether it is "
                  f"that long is the designer's to say — it is the missing dimension above.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("support")
    ap.add_argument("--table1", type=float, default=None, help="drawing 0201 table 1 value for this abutment (kN)")
    ap.add_argument("--platform", type=float, default=None, help="the platform's pile HEAD value (kN), ADR-103")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    p = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    r = analyse(json.load(open(p)), a.support, a.table1, a.platform)
    report(r)
    print("\nNothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT "
          "benchmark (ADR-094).")
    if a.json:
        json.dump(r, open(a.json, "w"), indent=1)
        print(f"written: {a.json}")


if __name__ == "__main__":
    main()
