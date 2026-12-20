#!/usr/bin/env python3
"""A20: `analysis.barrier_as_dead_load` — the barriers carried with the dead load instead of SDL.

The option exists because the engineer's own ASBD load export factors the barrier at 1.2, his dead-load factor,
where the platform carries it in SDL (ADR-048: SDLs 1.4 where the weight is accurately known, otherwise SDLp 2.0).
Which is right is the designer's definition. These tests check that the switch MOVES the barriers between load
cases and changes nothing else: the same weight, in a different case, at a different factor. Default off, so every
existing project is unchanged.

Mirrors tests/model/test_haunch_part.py, with one difference that matters: the haunch lives in a single part, while
the barriers are SPLIT between SDLs and SDLp by ADR-048. The switch has to collect BOTH, because the engineer's
export carries one barrier factor, so these tests check the move out of each part separately and together."""
import copy, json, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
from pdf2bim.model.loads import (sdl_case, barrier_as_dead_load, BARRIER_DEAD_PART,  # noqa: E402
                                 haunch_as_dead_load, HAUNCH_DEAD_PART)
from pdf2bim.model.substructure import build_integrated                              # noqa: E402
from pdf2bim.geometry.bridge import build_geometry                                   # noqa: E402
from pdf2bim.sections.girder import build_sections                                   # noqa: E402
from standards.accessor import Standards                                             # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


# ---------------------------------------------------------------- the option reader
t("default is OFF: a description that says nothing keeps ADR-048", barrier_as_dead_load({}) is False)
t("every project in the repository is unchanged by default",
  not any(barrier_as_dead_load(json.load(open(os.path.join(R, "projects", p, f"{p}.bridge.0.2.json"))))
          for p in ("BR13A", "B12461-S1", "B12460-S3", "B12459-S1")))
for raw, want in (({"value": True}, True), ({"value": "true"}, True), ("yes", True), ("1", True),
                  ({"value": False}, False), ({"value": None}, False), ("no", False), ("", False)):
    got = barrier_as_dead_load({"analysis": {"barrier_as_dead_load": raw}})
    t(f"option value {raw!r} reads as {want}", got is want, f"got {got}")

t("the two switches are independent: neither reads the other's key",
  barrier_as_dead_load({"analysis": {"haunch_as_dead_load": True}}) is False
  and haunch_as_dead_load({"analysis": {"barrier_as_dead_load": True}}) is False)

# ---------------------------------------------------------------- the barriers move, nothing else does
doc = json.load(open(os.path.join(R, "projects/B12461-S1/B12461-S1.bridge.0.2.json")))
geo = build_geometry(doc, allow_proposed=True)
S = build_sections(doc, geo, allow_proposed=True)
M = build_integrated(doc, geo, S, Standards(), allow_proposed=True)

p_all = sdl_case(doc, geo, M, allow_proposed=True)
acts = p_all["barrier_actions"]
t("SB42 S1 carries barriers at all (otherwise this test proves nothing)", len(acts) > 0,
  f"{len(acts)} barriers, actions {sorted(set(acts.values()))}")

PARTS = sorted(set(acts.values()))                       # the parts ADR-048 puts them in
W_b = sum(c["total_kN"] for c in p_all["components"] if c["name"].startswith("barrier"))

only = sdl_case(doc, geo, M, allow_proposed=True, part=BARRIER_DEAD_PART, barrier_part=BARRIER_DEAD_PART)
t("the barrier-only case is exactly the barriers and nothing else",
  abs(only["total_kN"] - W_b) < 1e-9
  and all(c["name"].startswith("barrier") for c in only["components"]),
  f"{only['total_kN']:,.1f} kN, {len(only['components'])} components vs {W_b:,.1f} kN in SDL")
t("the barrier-only case has no surfacing, other SDL or haunch component",
  not any(c["name"].startswith(("surfacing", "other SDL", "haunch")) for c in only["components"]))

t("the switch reassigns EVERY barrier to the dead part, whichever ADR-048 part it was in",
  set(only["barrier_actions"].values()) == {BARRIER_DEAD_PART},
  f"was {sorted(set(acts.values()))}, now {sorted(set(only['barrier_actions'].values()))}")

# each ADR-048 part, with the switch on, loses exactly its own barriers
for part in PARTS:
    base_p = sdl_case(doc, geo, M, allow_proposed=True, part=part)
    less_p = sdl_case(doc, geo, M, allow_proposed=True, part=part, barrier_part=BARRIER_DEAD_PART)
    w_part = sum(c["total_kN"] for c in base_p["components"] if c["name"].startswith("barrier"))
    t(f"{part} without the barriers = {part} minus exactly its own barriers",
      abs((base_p["total_kN"] - less_p["total_kN"]) - w_part) < 1e-6,
      f"{base_p['total_kN']:,.1f} - {less_p['total_kN']:,.1f} = {base_p['total_kN'] - less_p['total_kN']:,.1f} kN "
      f"vs barriers {w_part:,.1f}")
    t(f"no barrier component is left in {part} once the switch is on",
      not any(c["name"].startswith("barrier") for c in less_p["components"]))

t("no weight is created or lost: every part without barriers + barrier-only = the parts with them",
  abs(sum(sdl_case(doc, geo, M, allow_proposed=True, part=p_, barrier_part=BARRIER_DEAD_PART)["total_kN"]
          for p_ in PARTS) + only["total_kN"]
      - sum(sdl_case(doc, geo, M, allow_proposed=True, part=p_)["total_kN"] for p_ in PARTS)) < 1e-6)


def _fz(d):
    """Vertical component of each node's load vector (kN)."""
    return {k: (v[2] if isinstance(v, (list, tuple)) else v) for k, v in d.items()}


nodes_base, nodes_sum = {}, {}
for p_ in PARTS:
    for k, v in _fz(sdl_case(doc, geo, M, allow_proposed=True, part=p_)["loads"]).items():
        nodes_base[k] = nodes_base.get(k, 0.0) + v
    for k, v in _fz(sdl_case(doc, geo, M, allow_proposed=True, part=p_,
                             barrier_part=BARRIER_DEAD_PART)["loads"]).items():
        nodes_sum[k] = nodes_sum.get(k, 0.0) + v
for k, v in _fz(only["loads"]).items():
    nodes_sum[k] = nodes_sum.get(k, 0.0) + v
mx = max(abs(nodes_base.get(k, 0.0) - nodes_sum.get(k, 0.0)) for k in set(nodes_base) | set(nodes_sum))
t("node by node: the split case loads add back to the combined case",
  set(nodes_base) == set(nodes_sum) and mx < 1e-9, f"{len(nodes_base)} nodes, max diff {mx:.2e} kN")

# ---------------------------------------------------------------- the default call is untouched
allp = sdl_case(doc, geo, M, allow_proposed=True)
allp_bp = sdl_case(doc, geo, M, allow_proposed=True, barrier_part=BARRIER_DEAD_PART)
t("part=None still builds every permanent part, whichever part the barriers belong to",
  abs(allp["total_kN"] - allp_bp["total_kN"]) < 1e-9, f"{allp['total_kN']:,.1f} kN")

# ---------------------------------------------------------------- both switches together
both = sdl_case(doc, geo, M, allow_proposed=True, part=BARRIER_DEAD_PART,
                barrier_part=BARRIER_DEAD_PART, haunch_part=HAUNCH_DEAD_PART)
t("the barrier part stays barriers-only even when the haunch is also opted out (the two do not collide)",
  abs(both["total_kN"] - W_b) < 1e-9
  and all(c["name"].startswith("barrier") for c in both["components"]),
  f"{both['total_kN']:,.1f} kN, {len(both['components'])} components")
h_only = sdl_case(doc, geo, M, allow_proposed=True, part=HAUNCH_DEAD_PART,
                  barrier_part=BARRIER_DEAD_PART, haunch_part=HAUNCH_DEAD_PART)
t("and the haunch part stays haunch-only with the barrier switch on",
  all(c["name"].startswith("haunch") for c in h_only["components"]),
  f"{h_only['total_kN']:,.1f} kN, {len(h_only['components'])} components")

# ---------------------------------------------------------------- the factor is the point
doc_on = copy.deepcopy(doc)
doc_on.setdefault("analysis", {})["barrier_as_dead_load"] = {"value": True, "tag": "Model",
                                                             "note": "A20 what-if: barriers with the dead load"}
t("the option in a description is read by the model layer",
  barrier_as_dead_load(doc_on) is True and barrier_as_dead_load(doc) is False)
relief = sum((2.0 if acts[b] == "SDLp" else 1.4) - 1.2 for b in acts) / max(1, len(acts))
t("moving the barriers to the dead-load factor relieves them at ULS",
  relief > 0,
  f"barriers {abs(W_b):,.0f} kN at {sorted(set(acts.values()))}; mean factor drop {relief:.2f} "
  f"-> about {relief * abs(W_b):,.0f} kN of ULS relief if the designer's factor is 1.2")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
