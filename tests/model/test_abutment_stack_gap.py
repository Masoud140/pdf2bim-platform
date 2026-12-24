#!/usr/bin/env python3
"""T8 / `tools/abutment_stack_gap.py` — the unmodelled abutment stack (ADR-107).

The tool makes one claim that matters: at the Sydney Gateway abutments the bearing seats sit about five metres
above the top of the modelled sill, so there is abutment structure in neither the model nor the comparison, and a
bounded share of A10's under-read sits there. Everything that could make that claim wrong while still printing a
confident number is pinned here:

  1. `h_stack` must be the seat level MINUS the top of the sill, and the sign must mean what it says. Where the
     seat is at or below the sill top there is nothing above it, and the tool must say so rather than returning a
     small positive number — SB01's seats are genuinely 0.53 m BELOW, so a sign slip would turn "nothing to add"
     into "half a metre to add" on a real bridge.
  2. The pile-group extent is a LOWER bound on the sill length, from the piles' own Direct coordinates. It must
     be the greatest distance between pile heads, not the first-to-last in list order, and it must go absent
     rather than guess when coordinates are missing.
  3. The fill term must be driven by the backfill density the description actually carries (Assumed, D-1), never
     a constant in the tool, and the column term must be driven by the pile's own diameter.
  4. The bounded share must never exceed what its own parts add up to, and must be reported as a lower bound.

The real figures are from the 2026-12-25 runs recorded in `docs/A10_ABUTMENT_STACK.md`. No bridge is built here.
"""
import math
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


import abutment_stack_gap as A   # noqa: E402


def doc_for(rl_top, sill_depth_mm, seat_rl, width_mm, D_mm, piles_en, gamma_fill=20.0, length=None):
    piles = [{"id": f"A-{i + 1:02d}", "rl_top": rl_top, "diameter": D_mm, "E": e, "N": n}
             for i, (e, n) in enumerate(piles_en)]
    return {"supports": [{"id": "A",
                          "headstock": {"rows": [{"cells": {"width": width_mm, "depth": sill_depth_mm,
                                                            "length": length}}]},
                          "piles": piles,
                          "backfill": {"rows": [{"cells": {}, "overrides": [
                              {"value": {"gamma": gamma_fill, "phi": 30.0, "K": "K0"}}]}]}}],
            "bearings": {"items": [{"support": "A", "top_rl": seat_rl + 0.1, "bearing_height": 100.0}]},
            "materials": {"concrete": {"rows": [{"cells": {"element": "abutments", "density": 25.0}}]}}}


EN = [(0.0, 0.0), (0.0, 3.5), (0.0, 7.0), (0.0, 10.5)]

# --- 1. h_stack and its sign ---------------------------------------------------------------------------------
r = A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 900.0, EN), "A", 4686, 2868)
t("h_stack = mean seat RL - (pile rl_top + sill depth)", abs(r["h_stack_m"] - (8.262 - 3.300)) < 1e-6,
  f"{r['h_stack_m']:.3f} m, SB42 abutment A measured 4.962")
t("and it reproduces the measured SB42 abutment A figure", abs(r["h_stack_m"] - 4.962) < 1e-3)

# SB01: the seat is BELOW the sill top. The tool must rule the candidate out, not return a small positive.
low = A.analyse(doc_for(7.752, 1750.0, 8.970, 1350.0, 1050.0, EN), "A", 3491, 2617)
t("a seat BELOW the sill top gives a negative h_stack", low["h_stack_m"] < 0, f"{low['h_stack_m']:.3f} m")
t("and the candidate is ruled out for that support, with no weight computed",
  "verdict" in low and "column_kN_per_pile" not in low and "NOTHING sits above it" in low["verdict"])
# The real run gives -0.533 m, where this synthetic support uses the mean rl_top rounded to 3 decimals, so the
# assertion is a 10 mm band around it rather than a false third decimal. Its job is the SIGN and the magnitude:
# half a metre BELOW, which a sign slip would turn into half a metre of abutment to add on a real bridge.
t("the SB01 figure is reproduced to within the synthetic input's own rounding (-0.533 m)",
  -0.543 < low["h_stack_m"] < -0.523, f"{low['h_stack_m']:.3f} m against the measured -0.533")

# --- 2. the pile-group extent is a lower bound, taken as the greatest distance ----------------------------------
t("pile group extent is the greatest distance between heads, 10.50 m for four at 3.5 m",
  abs(r["pile_group_extent_m"] - 10.5) < 1e-6, f"{r['pile_group_extent_m']:.2f} m")
shuffled = [EN[2], EN[0], EN[3], EN[1]]
t("and it does not depend on the order the piles are listed in",
  abs(A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 900.0, shuffled), "A")["pile_group_extent_m"] - 10.5) < 1e-6)
no_en = A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 900.0, [(None, None)] * 4), "A", 4686, 2868)
t("with no coordinates the extent goes ABSENT rather than being guessed",
  no_en["pile_group_extent_m"] is None and "fill_lower_bound_kN_per_pile" not in no_en)
t("and then no bounded share is claimed either", no_en.get("bounded_share_pct") is None)

# --- 3. the inputs are the description's, not the tool's --------------------------------------------------------
t("the column term uses the pile's own diameter",
  abs(r["column_kN_per_pile"] - math.pi / 4 * 0.9 ** 2 * r["h_stack_m"] * 25.0) < 1e-6,
  f"{r['column_kN_per_pile']:,.1f} kN/pile")
big = A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 1200.0, EN), "A")
t("a larger pile gives a heavier column, in proportion to the diameter squared",
  abs(big["column_kN_per_pile"] / r["column_kN_per_pile"] - (1.2 / 0.9) ** 2) < 1e-6)
hot = A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 900.0, EN, gamma_fill=22.0), "A")
t("the fill term follows the description's backfill density, not a constant in the tool",
  abs(hot["fill_kN_per_m_assumed"] / r["fill_kN_per_m_assumed"] - 22.0 / 20.0) < 1e-9,
  f"{r['fill_kN_per_m_assumed']:,.0f} at 20 vs {hot['fill_kN_per_m_assumed']:,.0f} at 22")
t("the density actually read is reported, so an Assumed value cannot pass unseen",
  r["gamma_fill_assumed"] == 20.0)

# --- 4. the bounded share is consistent and conservative ---------------------------------------------------------
t("the bounded total is exactly the column term plus the fill lower bound",
  abs(r["bounded_total_kN_per_pile"] - (r["column_kN_per_pile"] + r["fill_lower_bound_kN_per_pile"])) < 1e-9)
t("the share is that total over the measured gap",
  abs(r["bounded_share_pct"] - 100.0 * r["bounded_total_kN_per_pile"] / r["gap_kN"]) < 1e-9,
  f"{r['bounded_share_pct']:.1f} % of {r['gap_kN']:,.0f} kN")
t("the remainder closes the arithmetic",
  abs(r["gap_kN"] - r["bounded_total_kN_per_pile"] - r["remainder_after_bound_kN"]) < 1e-9)
t("the measured SB42 abutment A share is reproduced (>= 35.5 %)",
  abs(r["bounded_share_pct"] - 35.5) < 0.2, f"{r['bounded_share_pct']:.1f} %")
t("a longer sill would only raise the share, so the pile-line bound understates it",
  A.analyse(doc_for(2.1, 1200.0, 8.262, 2175.0, 900.0, EN + [(0.0, 14.0)]), "A", 4686, 2868)
  ["fill_kN_per_m_assumed"] == r["fill_kN_per_m_assumed"])
t("no total fill load is produced while the sill length is absent",
  r["sill_length_m"] is None and "fill_total_kN" not in r)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
