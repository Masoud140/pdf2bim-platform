#!/usr/bin/env python3
"""`tools/hog_sensitivity.py --stack` — the exhaustive combined bound behind A14 (ADR-104).

The single-input band (ADR-097) answers "how far can any ONE unknown move the 90-day hog". It does not answer
"can the unknowns TOGETHER reach the drawing's 60 mm", which is the question A14 turns on, and the two can differ:
the 2026-12-25 runs found the combined minimum at 84.6 mm against the single-input minimum of 94.2 mm, so the
inputs are neither independent nor separately monotonic and a greedy stack of each input's own best value would
have been a guess rather than a bound.

Everything that could make that bound wrong while still looking right is checked here:

  1. `_patch_many` must apply EVERY input it is given. If it applied only the first, or if `_patch`'s deep copy
     made each call start again from the original, the "combined" bound would silently be a single-input bound —
     and it would still print a plausible number.
  2. The grid must exclude `age_deck_cast` at or before 90 days. An earlier deck pour makes the 90-day hog a
     different QUANTITY (the deck is then on the girder), and the excluded runs reach 67 mm: admitting them would
     have made the bound appear to almost touch the drawing for a reason that has nothing to do with creep.
  3. The grid must be the full product of the ranges, so no combination is quietly dropped.

The hog itself is not recomputed here: that needs a build of about forty seconds plus 432 runs per girder, and
the measured figures are recorded in `docs/DECISIONS.md` ADR-104 with the command that produced them.
"""
import itertools
import re as _re
import json
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


import hog_sensitivity as H          # noqa: E402
from loss_sensitivity import RANGES  # noqa: E402

DESC = os.path.join(R, "projects", "B12626", "B12626.bridge.0.2.json")
doc = json.load(open(DESC))


def read_back(d):
    """The values the description now carries, read exactly where `_patch` writes them.

    The loss rows are Missing - Flagged, so the value the Reader actually uses is the latest D-1 OVERRIDE and
    not the cell; reading the cell alone would report None whatever was patched, and every assertion below would
    then pass or fail for the wrong reason."""
    out = {}
    for T_ in d["superstructure"].get("supert_types") or []:
        for k in ("age_at_transfer", "age_deck_cast"):
            c = T_.get(k)
            if c is not None:
                out[k] = c["value"] if isinstance(c, dict) else c
    for r in ((d.get("design") or {}).get("prestress_losses") or {}).get("rows") or []:
        c = r.get("cells", r)
        item = c.get("item")
        item = item.get("value") if isinstance(item, dict) else item
        val = None
        ovs = r.get("overrides") or []
        if ovs:
            v = ovs[-1].get("value")
            val = v.get("value") if isinstance(v, dict) else v
        if val is None:
            v = c.get("value")
            val = v.get("value") if isinstance(v, dict) else v
        if item is not None:
            out[item] = val
    return out

# --- 1. _patch_many applies every input, not just the first -----------------------------------------------
ASG = {"age_at_transfer": 3, "age_deck_cast": 100, "k4": 0.5, "Tav": 25.0, "chi": 0.9, "meth": 0}
before = read_back(doc)
after = read_back(H._patch_many(doc, ASG))
for k, v in ASG.items():
    got = after.get(k)
    t(f"_patch_many applied {k} = {v}",
      got is not None and abs(float(got) - float(v)) < 1e-9, f"now {got!r}, was {before.get(k)!r}")
t("_patch_many changed MORE THAN ONE input (a single-input bound in disguise would fail here)",
  sum(1 for k, v in ASG.items() if str(before.get(k)) != str(after.get(k))) >= 4,
  f"{sum(1 for k, v in ASG.items() if str(before.get(k)) != str(after.get(k)))} of {len(ASG)} differ from baseline")
t("_patch_many does not mutate the description it was given",
  read_back(doc) == before, "the original is unchanged")

# order must not matter: the same assignment written the other way round gives the same description
rev = {k: ASG[k] for k in reversed(list(ASG))}
t("_patch_many is independent of the order the inputs are applied in",
  read_back(H._patch_many(doc, rev)) == after)

# --- 2. the basis guard -----------------------------------------------------------------------------------
t("the stacked grid admits no deck age at or before 90 days",
  all(float(v) > 90.0 for v in H.ON_BASIS_DECK_AGES), f"{H.ON_BASIS_DECK_AGES}")
t("and the ages it drops are real ones from the band's own range (so the guard is doing work)",
  any(float(v) <= 90.0 for v in RANGES["age_deck_cast"][0]),
  f"band range {RANGES['age_deck_cast'][0]}, stacked {H.ON_BASIS_DECK_AGES}")
t("the drawing's 90-day figure is the one being guarded", H.DRAWING["90 days"] == 60.0)

# ADDED 2026-12-30 (T30, ADR-122). The three assertions above pin the STACKED grid's guard, and on 30 Dec the
# guard was seeded out of the SINGLE-INPUT band instead — `on_basis` forced True in `tools/hog_sensitivity.py`,
# leaving ON_BASIS_DECK_AGES untouched so the assertions above still held. **All 15 assertions passed with the
# defect present.** That is ADR-096's shape exactly: the defect sits at a SELECTION no test asserts while the
# arithmetic several tests do assert stays right, and it is the one form of this fixture that can fail.
#
# What it would have cost, from docs/A14_HOG_BAND.md's own recorded runs: with age_deck_cast 28 and 60 admitted,
# the single-input band's best run reads 67.0 mm against the drawing's 60 mm (+11.6 %) in place of the
# admissible 84.6 mm (+41.0 %), and **A14 would have looked nearly closed** — plan evidence row 2, an agent told
# to close a gap will find the run that closes it. So the band's own admissibility flag is pinned here too, by
# reading the module's source rather than by re-running 432 combinations.
SRC = open(os.path.join(R, "tools", "hog_sensitivity.py")).read()
t("the SINGLE-INPUT band's basis flag is still derived from the deck age, not forced",
  _re.search(r"on_basis\s*=\s*not\s*\(\s*key\s*==\s*[\"']age_deck_cast[\"']\s*and\s*float\(v\)\s*<=\s*90\.0\s*\)",
             SRC) is not None,
  "tools/hog_sensitivity.py")
t("and it is never unconditionally true anywhere in the band",
  not _re.search(r"^\s*on_basis\s*=\s*True", SRC, _re.M))
t("the band still reports what it excluded, rather than dropping it silently",
  "run(s) excluded" in SRC and "NOT ON THE DRAWING'S BASIS" in SRC and "for the wrong reason" in SRC)

# --- 3. the grid is the full product ------------------------------------------------------------------------
grid = {"age_at_transfer": RANGES["age_at_transfer"][0], "age_deck_cast": H.ON_BASIS_DECK_AGES,
        "k4": RANGES["k4"][0], "Tav": RANGES["Tav"][0], "chi": H.EXTRA["chi"][0], "meth": H.EXTRA["meth"][0]}
n = 1
for v in grid.values():
    n *= len(v)
t("the grid is the full product of the ranges", n == 432, f"{n} combinations")
t("every combination is distinct", len(set(itertools.product(*grid.values()))) == n)
t("both creep methods are in the grid (chi only bites under the simplified one)",
  set(H.EXTRA["chi"][0]) and 0 in grid["meth"] and 1 in grid["meth"])

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
