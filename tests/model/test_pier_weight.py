#!/usr/bin/env python3
"""tools/pier_weight.py — the pier stack above the modelled sill (action A12).

Checks the arithmetic against hand calculation on the real descriptions, that every input is read from the
description (not a constant in the code), and that a missing dimension REFUSES instead of being invented."""
import json, math, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from pier_weight import pier_stack, seat_levels, substructure_density, PierWeightInput, _rows, _v as _val  # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def load(pid):
    return json.load(open(os.path.join(R, "projects", pid, f"{pid}.bridge.0.2.json")))


# ---------------------------------------------------------------- blade wall, hand check
d = load("B12460-S2")
r = pier_stack(d, "P1", shape="wall")
# by hand: 1.650 x 10.700 x (8.3325 - (1.654 + 1.500)) x 25.0
seats = seat_levels(d, "P1")
seat = sum(seats) / len(seats)
W_hand = 1.650 * 10.700 * (seat - (1.654 + 1.500)) * 25.0
t("SB41 EB P1 blade wall = b x L x h x gamma, to the hand value",
  abs(r["W"] - W_hand) < 1e-6 and abs(r["W"] - 2285.66) < 0.01, f"{r['W']:.2f} kN vs hand {W_hand:.2f}")
t("SB41 EB P1 divided between its 3 piles",
  r["n_piles"] == 3 and abs(r["W_per_pile"] - r["W"] / 3) < 1e-9, f"{r['W_per_pile']:.1f} kN/pile")
t("stack height excludes the sill already in the model (soffit = pile rl_top, depth 1.500)",
  abs(r["h_stack"] - (seat - 3.154)) < 1e-9 and abs(r["sill_top_rl"] - 3.154) < 1e-9, f"h {r['h_stack']:.3f} m")

# ---------------------------------------------------------------- inputs come from the description, not the code
t("density is read from materials.concrete, not hard-coded",
  substructure_density(d)[0] == 25.0 and r["density_element"].lower().startswith("abutment"),
  f"{r['density']} kN/m3 from '{r['density_element']}'")
def _set(cell, v):
    """Write a value into a description cell, whichever shape it has (dict with 'value', or a plain value)."""
    if isinstance(cell, dict):
        cell["value"] = v
        return cell
    return v


d2 = json.loads(json.dumps(d))
for row in d2["materials"]["concrete"]["rows"]:
    el = row["cells"]["element"]
    if "abutment" in str(el.get("value") if isinstance(el, dict) else el).lower():
        row["cells"]["density"] = _set(row["cells"]["density"], 24.0)
r2 = pier_stack(d2, "P1", shape="wall")
t("a different density in the description changes the answer (no constant in the tool)",
  abs(r2["W"] / r["W"] - 24.0 / 25.0) < 1e-12, f"{r2['W']:.1f} vs {r['W']:.1f} kN")

d3 = json.loads(json.dumps(d))
for s in d3["supports"]:
    if s["id"] == "P1":
        for p in s["piles"]:
            cur = p["rl_top"]["value"] if isinstance(p["rl_top"], dict) else p["rl_top"]
            p["rl_top"] = _set(p["rl_top"], cur - 1.0)
r3 = pier_stack(d3, "P1", shape="wall")
t("lowering the pile heads 1 m raises the stack 1 m (seat levels are the other end)",
  abs(r3["h_stack"] - r["h_stack"] - 1.0) < 1e-9, f"{r3['h_stack']:.3f} vs {r['h_stack']:.3f} m")

# ---------------------------------------------------------------- seat level = top_rl - bearing_height
items = _rows(d["bearings"]["items"])
p1 = [c for c in items if str(_val(c.get("support"))) == "P1"]
hand_seats = [_val(c["top_rl"]) - _val(c["bearing_height"]) / 1000.0 for c in p1]
t("bearing seat RL = top_rl - bearing_height, both Direct (DRG-0601 / 0603)",
  sorted(round(x, 9) for x in seat_levels(d, "P1")) == sorted(round(x, 9) for x in hand_seats),
  f"{len(hand_seats)} bearings")

# ---------------------------------------------------------------- headstock on columns
d4 = load("B12460-S3")
r4 = pier_stack(d4, "P3", shape="headstock_on_columns", columns=(2, 1.2), headstock=(1.65, 1.2, 13.22),
                citation="DRG-0404 elevation")
seat3 = sum(seat_levels(d4, "P3")) / len(seat_levels(d4, "P3"))
h3 = seat3 - (-0.083 + 1.800)
V_hand = 1.65 * 1.2 * 13.22 + 2 * math.pi * 0.6 ** 2 * (h3 - 1.2)
t("SB41 EB P3 headstock + 2 columns, to the hand volume",
  abs(r4["volume"] - V_hand) < 1e-9 and abs(r4["W"] - V_hand * 25.0) < 1e-6,
  f"{r4['volume']:.2f} m3, {r4['W']:.0f} kN")
t("P3 columns run from the pile cap top to the headstock soffit",
  abs(r4["h_stack"] - h3) < 1e-9, f"stack {r4['h_stack']:.3f} m, columns {h3 - 1.2:.3f} m")

# ---------------------------------------------------------------- refusals: nothing invented
try:
    pier_stack(d4, "P3", shape="headstock_on_columns")
    ok = False
except PierWeightInput:
    ok = True
t("headstock-on-columns without the supplied dimensions REFUSES (no assumed geometry)", ok)

try:
    pier_stack(d, "A", shape="wall")        # abutment: headstock length is None in the description
    ok = False
except PierWeightInput:
    ok = True
t("a wall with no length in the description REFUSES", ok)

try:
    pier_stack(d, "P9", shape="wall")
    ok = False
except PierWeightInput:
    ok = True
t("an unknown support REFUSES", ok)

d5 = json.loads(json.dumps(d))
for c in _rows(d5["bearings"]["items"]):
    c["top_rl"] = _set(c["top_rl"], 2.0)                     # seats below the sill top
try:
    pier_stack(d5, "P1", shape="wall")
    ok = False
except PierWeightInput:
    ok = True
t("seats not above the sill top REFUSES rather than returning a negative weight", ok)

# ---------------------------------------------------------------- derivation is reported in full
t("every number in the result appears in its derivation line",
  all(s in r["derivation"] for s in ("1.650", "10.700", f"{r['h_stack']:.3f}", "25.0")) and r["tag"] == "Calculated"
  and "equally" in r["idealisation"], r["derivation"][:60] + "...")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
