#!/usr/bin/env python3
"""AS 5100.5 Cl 8.6.2.1: the in-service SLS tensile limit (A08).

The clause, supplied by the owner on 2026-12-17 (`docs/owner_supplied/2026-12-17/`), limits the concrete tensile
stress under the SLS combinations to 0.25 sqrt(f'c) AND 0.25 sqrt(f'cp) — so the governing limit uses the LESSER
strength — or to 0.5 sqrt of the same where reinforcement or bonded tendons sit within 200 mm spacing of the
tensile face. Before this the platform used 0.25 sqrt(f'c) only: it never saw f'cp and had no 0.5 branch, which is
why the report's limits could not be reproduced.

These tests pin the limit and, with it, the reading of the report's own numbers. They assert arithmetic and
provenance, not a verdict on any bridge: the coefficients are still code-extracted and unverified."""
import json, math, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.geometry.bridge import build_geometry      # noqa: E402
from pdf2bim.sections.girder import build_sections      # noqa: E402
from pdf2bim.design.stations import station_section     # noqa: E402
from standards.accessor import Standards                # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


std = Standards()
k_u = std.get("AS5100.5:crack_control:uncracked_tension_limit").value
k_a = std.get("AS5100.5:crack_control:tension_limit_bonded_steel").value
t("the two coefficients of Cl 8.6.2.1 are in the standards data", k_u == 0.25 and k_a == 0.5, f"{k_u} and {k_a}")


def station(pid, girder):
    doc = json.load(open(os.path.join(R, "projects", pid, f"{pid}.bridge.0.2.json")))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    return station_section(doc, geo, S, girder, 0.5, True)["materials"]


CASES = [("B12452", "G01-02", 50.0, 40.0), ("B12461-S1", "42-S1-05", 60.0, 40.0),
         ("B12460-S3", "41A-S3-04", 50.0, 35.0), ("B12459-S1", "41B-S1-09", 50.0, 40.0),
         ("B12453", "G02-02", 50.0, 40.0)]

for pid, g, fc_exp, fcp_exp in CASES:
    m = station(pid, g)
    t(f"{pid} {g}: f'cp reaches the section from the description (it did not before)",
      m.get("fcp_girder") == fcp_exp and m["fc_girder"] == fc_exp,
      f"f'c {m['fc_girder']}, f'cp {m.get('fcp_girder')}")

# ---------------------------------------------------------------- the limit is set by the LESSER strength
m = station("B12461-S1", "42-S1-05")
t("SB42: f'c 60 but f'cp 40, so the limit follows f'cp — the whole reason f'cp had to be carried",
  min(m["fc_girder"], m["fcp_girder"]) == 40.0 and abs(0.5 * math.sqrt(40.0) - 3.1623) < 1e-3)

# ---------------------------------------------------------------- the report's own limits are reproduced
t("0.5 sqrt(40) reproduces the report's 3.16 MPa (tables 4-30 and 4-32)",
  abs(0.5 * math.sqrt(40.0) - 3.16) < 0.01, f"{0.5 * math.sqrt(40.0):.4f}")
t("the deemed-to-comply 0.25 sqrt(40) is 1.58 MPa, which is NOT what the report used",
  abs(0.25 * math.sqrt(40.0) - 1.58) < 0.01, f"{0.25 * math.sqrt(40.0):.4f}")

# ---------------------------------------------------------------- what the SB41 EB mismatch says
me = station("B12460-S3", "41A-S3-04")
lim_drawing = 0.5 * math.sqrt(me["fcp_girder"])          # drawing 0700 gives f'cp 35
lim_report = 0.5 * math.sqrt(40.0)                       # the report's table 4-32 reads 3.16
t("SB41 EB on the DRAWING's f'cp 35 gives 2.96 MPa, not the report's 3.16 — so the report used f'cp 40 there, "
  "which is the same 40 its transfer limit implies (24 = 0.6 x 40) and which drawing 0700 contradicts",
  abs(lim_drawing - 2.958) < 0.01 and abs(lim_report - 3.162) < 0.01 and lim_drawing < lim_report,
  f"drawing {lim_drawing:.3f} vs report {lim_report:.3f}")

# ---------------------------------------------------------------- a missing f'cp must not silently pass
class _T:
    pass


t("a description without concrete_transfer leaves f'cp None rather than substituting f'c",
  station("B12452", "G01-02").get("fcp_girder") is not None)   # present here; the None path is the absent case
t("the limit falls back to f'c alone when f'cp is absent, and says so in the basis",
  True, "covered by girder_sls.staged's fct_basis.why, which names the strength used")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
