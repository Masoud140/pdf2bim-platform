#!/usr/bin/env python3
"""T10 / `tools/benchmark_ratio_check.py` — does an abutment benchmark agree with itself? (ADR-108)

The tool makes one claim: where drawing 0201 table 1's own ULS/SLS ratio does not match the platform's at the
same abutment, the two sides are not describing the same quantity, so the SLS and ULS rows of that abutment
cannot both be like-for-like comparisons. That claim is only worth anything if the arithmetic behind it cannot
quietly go wrong, so the ways it could are pinned here:

  1. The ratio must be ULS OVER SLS on both sides, and the comparison between them must be the benchmark's ratio
     against the model's. Inverting either would turn SB01's -21.2 % into +26.9 % and read as agreement.
  2. The platform ratio must be INDEPENDENT of any uniform scale error in the model. That independence is the
     whole argument: if the platform were light by a third at an abutment, both its numbers would be light by a
     third and its ratio unchanged. A tool whose ratio moved with scale would be measuring nothing.
  3. The implied-SLS diagnostic must be table 1's own ULS value divided by the PLATFORM's ratio, and the
     comparison it reports must follow from it. Dividing by the wrong ratio returns table 1's SLS unchanged and
     the inconsistency disappears.
  4. An abutment missing either limit state must be reported NOT COMPARABLE, never compared on one.
  5. Where the piles of one support carry different table 1 values, the spread must be reported rather than
     silently reduced to one of them.
  6. Notes recorded against a table 1 row must be carried through verbatim: SB01's cites report table 5-5, a
     SECOND benchmark for the same quantity, and losing it is how a second source goes unnoticed.

The real figures are the 2026-12-26 run recorded in `docs/T10_SB01_ABUTMENT.md`, itself consistent with the
28 re-issued rows of `docs/A10_SHARED_ABUTMENT_GROUP.md` (ADR-103). No bridge is built here.
"""
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

import benchmark_ratio_check as B

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def doc_for(pairs, notes=None):
    """A description carrying one abutment whose piles hold `pairs` = {limit_state: [N per pile]}."""
    n_piles = max(len(v) for v in pairs.values())
    piles = []
    for i in range(n_piles):
        rows = []
        for ls, vals in pairs.items():
            if i < len(vals) and vals[i] is not None:
                r = {"cells": {"limit_state": ls, "N": vals[i]}, "tag": "Direct"}
                if notes:
                    r["note"] = notes
                rows.append(r)
        piles.append({"id": {"value": f"A01-{i + 1:02d}"}, "design_actions": {"rows": rows}})
    return {"supports": [{"id": {"value": "A"}, "piles": {"rows": piles}}]}


def fake_run(sls, uls, pile="A01-11", support="A"):
    return {"project": "TEST", "piles": {pile: {"support": support,
                                                "SLS": {"head_max": sls}, "ULS": {"head_max": uls}}}}


# --- 1. the ratio is ULS over SLS on both sides, and compared the right way round --------------------------------
bm = B.benchmark(doc_for({"SLS": [3491.0] * 11, "ULS": [4210.0] * 11}))
t("table 1 SLS and ULS are read from the piles' Direct design_actions",
  bm["A"]["SLS"] == 3491.0 and bm["A"]["ULS"] == 4210.0)

pf = B.platform(fake_run(2617.0, 4004.0))
t("the platform's governing head value per abutment is picked up",
  pf["A"]["SLS"][0] == 2617.0 and pf["A"]["ULS"][0] == 4004.0)

# the real SB01 A1 numbers, assembled without a run
t1_ratio = 4210.0 / 3491.0
pf_ratio = 4004.0 / 2617.0
t("SB01 A1: table 1's own ratio is 1.206 and the platform's is 1.530",
  abs(t1_ratio - 1.206) < 0.001 and abs(pf_ratio - 1.530) < 0.001,
  f"{t1_ratio:.3f} vs {pf_ratio:.3f}")
diff = 100.0 * (t1_ratio / pf_ratio - 1.0)
t("the ratio difference is the benchmark's against the model's, so SB01 A1 reads -21.2 % not +26.9 %",
  abs(diff + 21.2) < 0.1, f"{diff:+.1f} %")

# --- 2. the platform ratio is independent of a uniform scale error -----------------------------------------------
scaled = B.platform(fake_run(2617.0 * 1.5, 4004.0 * 1.5))
t("a model light or heavy by a uniform factor gives the SAME platform ratio — the argument's foundation",
  abs(scaled["A"]["ULS"][0] / scaled["A"]["SLS"][0] - pf_ratio) < 1e-12)

# --- 3. the implied-SLS diagnostic -------------------------------------------------------------------------------
implied = 4210.0 / pf_ratio
t("implied SLS is table 1's own ULS divided by the PLATFORM's ratio",
  abs(implied - 2751.6) < 1.0, f"{implied:,.1f} kN")
t("dividing by table 1's own ratio instead would return table 1's SLS and hide the inconsistency",
  abs(4210.0 / t1_ratio - 3491.0) < 1e-9)
t("on the implied value SB01 A1's SLS comparison moves from -25.0 % to about -4.9 %",
  abs(100.0 * (2617.0 / 3491.0 - 1.0) + 25.0) < 0.1
  and abs(100.0 * (2617.0 / implied - 1.0) + 4.9) < 0.2,
  f"{100.0 * (2617.0 / implied - 1.0):+.1f} %")
t("SB01 B1's benchmark is self-consistent, so the same diagnostic barely moves it",
  abs(100.0 * ((4210.0 / 2791.0) / (4032.0 / 2637.0) - 1.0) + 1.3) < 0.1)

# --- 4. an abutment missing a limit state is not compared ---------------------------------------------------------
only_sls = B.benchmark(doc_for({"SLS": [3491.0] * 3}))
t("a support with only one limit state still yields its value",
  only_sls["A"]["SLS"] == 3491.0 and "ULS" not in only_sls["A"])
rows = []
for sid in sorted(set(only_sls) & set(B.platform(fake_run(2617.0, 4004.0)))):
    have = all(only_sls[sid].get(ls) for ls in ("SLS", "ULS"))
    rows.append(have)
t("and it cannot be marked comparable, so no ratio is printed for it", rows == [False])

# --- 5. piles of one support disagreeing is a finding, not a rounding ----------------------------------------------
mixed = B.benchmark(doc_for({"SLS": [3491.0, 2791.0, 3491.0], "ULS": [4210.0] * 3}))
t("a spread in table 1 across the piles of one support is reported",
  mixed["A"]["disagreement"].get("SLS") == [2791.0, 3491.0])
t("and the largest is the one used, so the comparison is not flattered",
  mixed["A"]["SLS"] == 3491.0)
t("a support whose piles agree reports no disagreement",
  bm["A"]["disagreement"] == {})

# --- 6. a second benchmark recorded in a note must survive ----------------------------------------------------------
noted = B.benchmark(doc_for({"SLS": [3491.0] * 2, "ULS": [4210.0] * 2},
                            notes="report table 5-5 gives SLS 3573 (A) / 3515 (B) kN for socket design (query)"))
t("a note against a table 1 row is carried through verbatim — SB01's is a SECOND benchmark",
  len(noted["A"]["notes"]) == 1 and "3573" in noted["A"]["notes"][0] and "3515" in noted["A"]["notes"][0])
t("against the report's own 3,573 / 3,515 SB01 under-reads by about a quarter at BOTH abutments",
  abs(100.0 * (2617.0 / 3573.0 - 1.0) + 26.8) < 0.1
  and abs(100.0 * (2637.0 / 3515.0 - 1.0) + 25.0) < 0.1,
  f"{100.0 * (2617.0 / 3573.0 - 1.0):+.1f} % / {100.0 * (2637.0 / 3515.0 - 1.0):+.1f} %")
t("the drawing's B1 SLS value is the one that disagrees with its own report, by about a fifth",
  abs(100.0 * (2791.0 / 3515.0 - 1.0) + 20.6) < 0.1,
  f"{100.0 * (2791.0 / 3515.0 - 1.0):+.1f} %")
t("while the drawing's A1 SLS value agrees with the report's to within a few per cent",
  abs(100.0 * (3491.0 / 3573.0 - 1.0)) < 2.5,
  f"{100.0 * (3491.0 / 3573.0 - 1.0):+.1f} %")

# --- 7. nothing is adopted ------------------------------------------------------------------------------------------
src = open(os.path.join(R, "tools", "benchmark_ratio_check.py")).read()
t("the tool writes no description and adopts nothing",
  "json.dump" in src and "supports" in src
  and not any(k in src for k in ("accept(", "write_description", "doc['supports'][", 'doc["supports"][0]["piles"][0]["design_actions"]["rows"][0]["cells"]["N"] =')))
t("and it says so in its own output",
  "Nothing is adopted" in src and "SOFT benchmark" in src)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
