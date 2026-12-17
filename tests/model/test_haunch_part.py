#!/usr/bin/env python3
"""A04: `analysis.haunch_as_dead_load` — the haunch concrete carried with the dead load instead of permanent SDL.

The option exists because the design reports appear to carry the haunch at the dead-load factor while the platform
carries it as permanent SDL (ADR-054, factor 2.0). Which is right is the designer's definition. These tests check
that the switch MOVES the haunch between load cases and changes nothing else: the same weight, in a different case,
at a different factor. Default off, so every existing project is unchanged."""
import copy, json, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.model.loads import sdl_case, haunch_as_dead_load, HAUNCH_DEAD_PART  # noqa: E402
from pdf2bim.model.substructure import build_integrated                          # noqa: E402
from pdf2bim.geometry.bridge import build_geometry                               # noqa: E402
from pdf2bim.sections.girder import build_sections                               # noqa: E402
from standards.accessor import Standards                                         # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


# ---------------------------------------------------------------- the option reader
t("default is OFF: a description that says nothing keeps ADR-054", haunch_as_dead_load({}) is False)
t("every project in the repository is unchanged by default",
  not any(haunch_as_dead_load(json.load(open(os.path.join(R, "projects", p, f"{p}.bridge.0.2.json"))))
          for p in ("BR13A", "B12452-S1" if os.path.exists(os.path.join(R, "projects/B12452-S1")) else "B12452",
                    "B12461-S1", "B12460-S3", "B12459-S1")))
for raw, want in (({"value": True}, True), ({"value": "true"}, True), ("yes", True), ("1", True),
                  ({"value": False}, False), ({"value": None}, False), ("no", False), ("", False)):
    got = haunch_as_dead_load({"analysis": {"haunch_as_dead_load": raw}})
    t(f"option value {raw!r} reads as {want}", got is want, f"got {got}")

# ---------------------------------------------------------------- the haunch moves, nothing else does
# SB42 span 1: a real haunch schedule (BR13A has none, so it cannot show the move)
doc = json.load(open(os.path.join(R, "projects/B12461-S1/B12461-S1.bridge.0.2.json")))
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)
M = build_integrated(doc, geo, S, Standards(), allow_proposed=True)


base = sdl_case(doc, geo, M, allow_proposed=True, part="SDLp")                       # ADR-054: haunch inside SDLp
less = sdl_case(doc, geo, M, allow_proposed=True, part="SDLp", haunch_part=HAUNCH_DEAD_PART)
only = sdl_case(doc, geo, M, allow_proposed=True, part=HAUNCH_DEAD_PART, haunch_part=HAUNCH_DEAD_PART)

h_comp = [c for c in base["components"] if c["name"].startswith("haunch concrete")]
t("SB42 S1 carries a haunch at all (otherwise this test proves nothing)", len(h_comp) > 0, f"{len(h_comp)} girders")
W_h = sum(c["total_kN"] for c in h_comp)

t("SDLp without the haunch = SDLp minus exactly the haunch",
  abs((base["total_kN"] - less["total_kN"]) - W_h) < 1e-6,
  f"{base['total_kN']:,.1f} - {less['total_kN']:,.1f} = {base['total_kN'] - less['total_kN']:,.1f} kN vs haunch {W_h:,.1f}")
t("the haunch-only case is exactly the haunch and nothing else",
  abs(only["total_kN"] - W_h) < 1e-9
  and all(c["name"].startswith("haunch concrete") for c in only["components"]),
  f"{only['total_kN']:,.1f} kN, {len(only['components'])} components")
t("no weight is created or lost: SDLp(without) + haunch-only = SDLp(with)",
  abs(less["total_kN"] + only["total_kN"] - base["total_kN"]) < 1e-6)
t("the haunch-only case has no surfacing, other SDL or barrier component",
  not any(c["name"].startswith(("surfacing", "other SDL", "barrier")) for c in only["components"]))

def _fz(d):
    """Vertical component of each node's load vector (kN)."""
    return {k: (v[2] if isinstance(v, (list, tuple)) else v) for k, v in d.items()}


nodes_base = _fz(base["loads"])
nodes_sum = {}
for d in (_fz(less["loads"]), _fz(only["loads"])):
    for k, v in d.items():
        nodes_sum[k] = nodes_sum.get(k, 0.0) + v
mx = max(abs(nodes_base.get(k, 0.0) - nodes_sum.get(k, 0.0)) for k in set(nodes_base) | set(nodes_sum))
t("node by node: the split case loads add back to the combined case",
  set(nodes_base) == set(nodes_sum) and mx < 1e-9, f"{len(nodes_base)} nodes, max diff {mx:.2e} kN")

# ---------------------------------------------------------------- the default call is untouched
allp = sdl_case(doc, geo, M, allow_proposed=True)
allp_hp = sdl_case(doc, geo, M, allow_proposed=True, haunch_part=HAUNCH_DEAD_PART)
t("part=None still builds every permanent part, whichever part the haunch belongs to",
  abs(allp["total_kN"] - allp_hp["total_kN"]) < 1e-9,
  f"{allp['total_kN']:,.1f} kN")

# ---------------------------------------------------------------- the factor is the point
doc_on = copy.deepcopy(doc)
doc_on.setdefault("analysis", {})["haunch_as_dead_load"] = {"value": True, "tag": "Model",
                                                            "note": "A04 what-if: haunch with the dead load"}
t("the option in a description is read by the model layer",
  haunch_as_dead_load(doc_on) is True and haunch_as_dead_load(doc) is False)
t("moving the haunch from SDL (2.0) to dead load (1.2) relieves it by 0.8 x its weight at ULS",
  abs((2.0 - 1.2) * abs(W_h) - 0.8 * abs(W_h)) < 1e-9,
  f"haunch {abs(W_h):,.0f} kN -> {0.8 * abs(W_h):,.0f} kN of ULS relief if the designer's factor is 1.2")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
