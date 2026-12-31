"""P8.3 — forward design engine v1, Super-T girder, prestress at fixed geometry.

`docs/P8_DESIGN_ENGINE_PLAN.md` §P8.3, with its acceptance test restated by **ADR-125** (provisional):

    The platform's design must be NO LESS CONSERVATIVE than the engineers' on every check the platform can
    evaluate, on each Super-T bridge.

The test it replaces — *the engineers' own design must land inside the feasible set* — cannot be met as written,
because after ADR-110 the engineers' own girders fail a platform check on two of the five (SB41 EB 41A-S3-04
transfer compression u = 1.07; SB42 42-S1-05 SLS soffit tension 7.13 against 3.16 MPa). Membership would have
forced one of two things this project forbids: declaring the built bridges infeasible, or relaxing a check until
they are admitted (ADR-090). Conservatism keeps a falsifiable test and relaxes nothing — a candidate that fails a
check is still never feasible here.

WHAT THIS ENGINE VARIES, AND WHAT IT DOES NOT
---------------------------------------------
It varies **which of the drawing's own strand positions are active**. It does not invent a position, a row, a
spacing or a section: every coordinate in every candidate is the Direct value already in the description, and the
only thing the engine contributes is the *selection*. That is recorded on every candidate as
`provenance = "positions Direct from the drawing; selection by the engine"`, because a candidate whose numbers
look extracted and are not is this project's oldest failure mode (ADR-001).

It holds the geometry fixed — member type, depth, girder lines, spacing, deck. That is **a stated limitation of
v1, not an approximation**: changing the spacing or the line count changes the load distribution and therefore the
actions, and re-deriving the actions is a full envelope run. Two measurements decided this, taken on B12452:
`build_sections` is **63 s** and `combined_actions` is **tens of minutes**, and both are invariant to the strand
pattern. So the engine takes a frozen actions set as an input rather than rebuilding one per candidate, and a
candidate sweep costs the checks alone. Varying geometry is P8.3 v2 and needs an envelope per candidate, which the
P9.0 harness ceiling deliberately will not admit (ADR-113).

TWO TIERS, AND WHY THE SPLIT IS VISIBLE IN THE OUTPUT
-----------------------------------------------------
* **Tier 1 — transfer, debonding, development, cover.** Needs the prestress analysis only, no actions. Cheap.
  This is where ADR-110's SB41 EB failure lives, so the acceptance test bites here without an envelope.
* **Tier 2 — staged SLS stresses, decompression, cracking, minimum strength, ULS bending.** Needs the frozen
  actions set. Evaluated only when one is supplied, and every candidate says which tier reached it.

A check the engine could not evaluate is reported as `not evaluated`. It is never counted as passed. A feasible
set computed on tier 1 alone is labelled as such, so no reader can mistake it for a design that has been through
the serviceability and strength checks.

WHAT THIS MODULE DOES NOT DO, DELIBERATELY
------------------------------------------
* It evaluates nothing itself. Every utilisation comes from the existing, tested checks in `pdf2bim/design/`;
  a second opinion computed here would be a number with no benchmark behind it.
* It writes no description. A candidate is an in-memory variant and `tools/new_description.py` is not reachable
  from here — proposing is not writing, and the gap is where a person stands (ADR-005).
* It accepts nothing and clears no Query Register entry.
* It declares nothing compliant. `compliant` is None while any binding clause is unverified, which under gate 1
  is always (ADR-114). Every output keeps **preliminary — not for construction**.
"""
from __future__ import annotations

import copy
import math
from collections import OrderedDict

from ..description import MissingInput, Reader

__all__ = ["pattern_rows", "fill_order", "candidate_counts", "candidate", "as_drawn",
           "evaluate", "feasible_set", "conservatism", "SELECTION_PROVENANCE", "TIER1", "TIER2"]

#: Stamped on every candidate. The positions are the drawing's; only the on/off selection is the engine's.
SELECTION_PROVENANCE = "positions Direct from the drawing; selection by the engine"

TIER1 = ("transfer_compression", "transfer_tension", "transfer_tension_bonded", "debonding", "cover",
         "development")
TIER2 = ("sls_stress", "sls_stress_thermal", "minimum_strength", "uls_bending", "shear")

#: Which key of `checks_along`'s per-station result each tier-2 check reads, so the mapping is auditable rather
#: than buried in a loop. `uS = Ms / Mal` (girder_sls §5), `uB = |M*| / phiMu`, `shear.u` the general method's.
TIER2_KEYS = (("sls_stress", "uS"), ("sls_stress_thermal", "uST"), ("uls_bending", "uB"))


# --------------------------------------------------------------------------------------------------- pattern

def pattern_rows(doc, girder, allow_proposed=False):
    """The girder's strand positions as the description holds them, in description order.

    Returns a list of dicts with `i` (the row's index in the description, so a candidate can be written back on
    to exactly the row it came from), `x`, `y`, `diameter`, `on`, `debond_left`, `debond_right`.
    """
    rd = Reader(doc, allow_proposed)
    sup = doc.get("superstructure") or {}
    mem = next((m for m in sup.get("members") or [] if m["id"] == girder), None)
    if mem is None:
        raise MissingInput(f"superstructure.members[{girder}] not found")
    tref = rd.value(mem.get("type_ref"), f"superstructure.members[{girder}].type_ref")
    for kind in ("supert_types", "plank_types"):
        T = next((x for x in sup.get(kind) or [] if x["id"] == tref), None)
        if T is not None:
            break
    if T is None:
        raise MissingInput(f"superstructure.*_types[{tref}] not found")
    rows = rd.rows(T.get("strand_pattern"), f"superstructure.{kind}[{tref}].strand_pattern")
    out = []
    for i, r in enumerate(rows):
        if r.get("x") is None or r.get("y") is None:
            raise MissingInput(
                f"strand_pattern row {i} of {tref} has no x or no y. A position that is not on the drawing "
                f"cannot be selected from, and the engine does not place a strand")
        out.append({"i": i, "x": float(r["x"]), "y": float(r["y"]),
                    "diameter": r.get("diameter"), "on": bool(r.get("on", True)),
                    "debond_left": r.get("debond_left"), "debond_right": r.get("debond_right")})
    if not out:
        raise MissingInput(f"strand_pattern of {tref} is empty")
    return out


def fill_order(rows):
    """The order strands are switched on in, stated rather than left implicit.

    Lowest row first (largest lever arm at the soffit, which is what a sagging girder is prestressed for), and
    within a row the outermost pair first, so a candidate is symmetric about the web at every even count. Ties
    broken by the description's own index, so the order is total and two runs give the same candidates.

    This is a SEARCH ORDER, not an engineering rule: it decides which candidates are generated and in what
    sequence, and never which of them passes. A candidate's verdict comes from the checks alone.
    """
    return sorted(rows, key=lambda r: (r["y"], -abs(r["x"]), r["x"], r["i"]))


def candidate_counts(rows, step=2):
    """The strand counts to try: symmetric steps up the fill order, plus the as-drawn count.

    `step` 2 because the positions come in pairs about the web; an odd count is generated only when the as-drawn
    pattern is itself odd, in which case it is included as-is rather than rounded to something the drawing does
    not show.
    """
    n = len(rows)
    drawn = sum(1 for r in rows if r["on"])
    cs = sorted({c for c in range(step, n + 1, step)} | ({drawn} if drawn else set()))
    return [c for c in cs if c > 0]


def candidate(doc, girder, n, rows=None, allow_proposed=False, label=None):
    """An in-memory description variant with the first `n` strands of the fill order active.

    The returned doc is a deep copy. Nothing on disk is touched, and the variant is not a description: it carries
    `_candidate` metadata so that anything trying to treat it as one can see what it is.
    """
    rows = rows if rows is not None else pattern_rows(doc, girder, allow_proposed)
    order = fill_order(rows)
    if n > len(order):
        raise ValueError(f"{n} strands asked for but the drawing's pattern has {len(order)} positions. The "
                         f"engine selects from the drawing's positions and does not add one")
    chosen = {r["i"] for r in order[:n]}
    d = copy.deepcopy(doc)
    rd = Reader(d, allow_proposed)
    sup = d.get("superstructure") or {}
    mem = next(m for m in sup.get("members") or [] if m["id"] == girder)
    tref = rd.value(mem.get("type_ref"), f"superstructure.members[{girder}].type_ref")
    for kind in ("supert_types", "plank_types"):
        T = next((x for x in sup.get(kind) or [] if x["id"] == tref), None)
        if T is not None:
            break
    raw = (T.get("strand_pattern") or {}).get("rows") or []
    for i, r in enumerate(raw):
        cells = r.get("cells")
        if cells is None:
            continue
        cells["on"] = i in chosen
        # The selection is the engine's, so the row stops claiming the drawing as the source OF THE SELECTION
        # while keeping it as the source of the position. Without this a candidate would read as extracted.
        r["selection"] = SELECTION_PROVENANCE
    d["_candidate"] = {"girder": girder, "type_ref": tref, "n_strands": n,
                       "label": label or f"n={n}", "provenance": SELECTION_PROVENANCE,
                       "positions": [{"i": r["i"], "x": r["x"], "y": r["y"]} for r in order[:n]],
                       "not_a_description": "in-memory candidate of pdf2bim.design.engine (P8.3); no description "
                                            "was written and none may be written from it (ADR-005)"}
    return d


def as_drawn(doc, girder, allow_proposed=False):
    """The engineer's own pattern, as a candidate, so the comparison is like for like.

    Returned whether or not it is a prefix of the fill order. If it is not, that is reported rather than
    corrected: a pattern the engine's search order cannot reach is a finding about the search order.
    """
    rows = pattern_rows(doc, girder, allow_proposed)
    order = fill_order(rows)
    n = sum(1 for r in rows if r["on"])
    reachable = {r["i"] for r in order[:n]} == {r["i"] for r in rows if r["on"]}
    d = copy.deepcopy(doc)
    d["_candidate"] = {"girder": girder, "n_strands": n, "label": "as-drawn",
                       "provenance": "the engineer's own pattern, unchanged",
                       "reachable_by_fill_order": reachable,
                       "not_a_description": "in-memory candidate of pdf2bim.design.engine (P8.3)"}
    return d, reachable


# ------------------------------------------------------------------------------------------------ evaluation

def _u(num, den):
    if num is None or den in (None, 0):
        return None
    return float(num) / float(den)


def evaluate(doc, geo, S, std, girder, actions=None, mdl=None, allow_proposed=False,
             client=None, aggregate=None, stations_m=None):
    """Run the EXISTING checks on one candidate and collect each one's utilisation.

    `actions` is a frozen `combined_actions` result. Supply it for tier 2; leave it None for tier 1 alone. The
    engine computes no limit and no capacity of its own: every number below is read out of the check that
    produced it.
    """
    from .prestress import run as hog_run
    from .prestress_inputs import hog_inputs
    from .prestress_checks import prestress_checks

    p = hog_inputs(doc, geo, S, girder, std, allow_proposed)["p"]
    r = hog_run(p, std)
    pc = prestress_checks(p, r, std, client=client, stations_m=stations_m, aggregate=aggregate)

    checks = OrderedDict()
    T, D, V, C = pc["transfer"], pc["debonding"], pc["development"], (pc.get("cover") or {})
    w = T["worst"]
    checks["transfer_compression"] = {"u": w.get("uC"), "tier": 1, "from": "design.prestress_checks transfer",
                                      "at_m": w.get("uC_x_m"), "limit": f"f'cp {T['fci']:g} MPa, {T['note']}"}
    checks["transfer_tension"] = {"u": w.get("uT"), "tier": 1, "from": "design.prestress_checks transfer",
                                 "at_m": w.get("uT_x_m"), "limit": f"{T['ft']:.3f} MPa (0.25 sqrt f'cp)"}
    checks["transfer_tension_bonded"] = {"u": w.get("uTa"), "tier": 1,
                                         "from": "design.prestress_checks transfer",
                                         "limit": f"{T['fta']:.3f} MPa (0.5 sqrt f'cp, bonded steel within "
                                                  f"200 mm of the tension face)"}
    if "ends" in D:
        checks["debonding"] = {"ok": all(q["ok"] for q in D["ends"].values()), "u": None, "tier": 1,
                               "from": "design.prestress_checks debonding",
                               "limit": f"<= {100 * D['max_fraction']:.0f} % per section, no adjacent pair"}
    else:
        checks["debonding"] = {"ok": None, "u": None, "tier": 1, "not_evaluated": D.get("why")}
    checks["development"] = {"ok": not V["flagged_stations"], "u": None, "tier": 1,
                             "n_flagged": len(V["flagged_stations"]),
                             "from": "design.prestress_checks development",
                             "limit": f"Lp {V['Lp_min']:.0f}-{V['Lp_max']:.0f} mm"}
    if C.get("rows"):
        checks["cover"] = {"ok": all(q["ok"] for q in C["rows"]), "u": _u(C["required"], C["min_clear"]),
                           "tier": 1, "from": "design.prestress_checks cover",
                           "limit": f"{C['required']:.0f} mm required"}
    else:
        checks["cover"] = {"ok": None, "u": None, "tier": 1, "not_evaluated": "cover rows absent"}

    tier = 1
    if actions is not None:
        tier = 2
        from .girder_design import checks_along
        ca = checks_along(doc, geo, S, actions, mdl, std, girder, allow_proposed=allow_proposed)
        checks.update(_tier2(ca))
    else:
        for k in TIER2:
            checks[k] = {"u": None, "ok": None, "tier": 2,
                         "not_evaluated": "no frozen actions set supplied; tier 2 needs the envelope"}

    evaluated = {k: v for k, v in checks.items() if not v.get("not_evaluated")}
    failed = [k for k, v in evaluated.items()
              if (v.get("u") is not None and v["u"] > 1.0) or v.get("ok") is False]
    withu = {k: v["u"] for k, v in evaluated.items() if v.get("u") is not None}
    governing = max(withu, key=withu.get) if withu else None
    return {
        "girder": girder,
        "candidate": doc.get("_candidate"),
        "tier": tier,
        "checks": checks,
        "evaluated": sorted(evaluated),
        "not_evaluated": sorted(k for k in checks if checks[k].get("not_evaluated")),
        "failed": failed,
        "feasible": not failed,
        "governing_check": governing,
        "governing_u": withu.get(governing) if governing else None,
        "compliant": None,
        "compliant_why": "no shipped standards entry is approved or checked (gate 1, ADR-114), so no candidate "
                         "here carries a compliance claim. Preliminary - not for construction.",
        "standards_status": pc.get("standards_status"),
    }


def _tier2(ca):
    """Read the tier-2 utilisations out of `checks_along`'s result without recomputing any of them.

    The worst station governs, and the station and side it came from are carried through, so a figure here can
    be traced back to the row that produced it. Nothing is averaged and nothing is recomputed.
    """
    out = OrderedDict()
    worst, minfail = {}, []
    for st in (ca.get("rows") or []):
        x = st.get("x_m")
        for side in ("sag", "hog"):
            r = st.get(side) or {}
            for key, src in TIER2_KEYS:
                v = r.get(src)
                if v is None:
                    continue
                v = float(v)
                if worst.get(key) is None or v > worst[key][0]:
                    worst[key] = (v, x, side)
            if r.get("okMin") is False:
                minfail.append({"x_m": x, "side": side, "Muo": r.get("Muo"), "Muo_min": r.get("Muo_min")})
        sh = st.get("shear") or {}
        if sh.get("u") is not None:
            v = float(sh["u"])
            if worst.get("shear") is None or v > worst["shear"][0]:
                worst["shear"] = (v, x, "shear")

    for key in TIER2:
        if key == "minimum_strength":
            # A boolean check, not a ratio: AS 5100.5's Muo >= k Mcr. Reported as ok, never as a utilisation,
            # because inventing a ratio for it here would be a number with no check behind it.
            seen = any((st.get(s) or {}).get("okMin") is not None for st in (ca.get("rows") or [])
                       for s in ("sag", "hog"))
            out[key] = ({"ok": not minfail, "u": None, "tier": 2, "n_failed": len(minfail),
                         "stations": minfail[:5], "from": "design.girder_sls okMin"} if seen else
                        {"ok": None, "u": None, "tier": 2,
                         "not_evaluated": "okMin absent on every station (Muo not computed)"})
            continue
        if key in worst:
            u, x, side = worst[key]
            out[key] = {"u": u, "tier": 2, "at_m": x, "side": side, "from": "design.girder_design checks_along"}
        else:
            why = ((ca.get("rows") or [{}])[0].get("shear") or {}).get("why") if key == "shear" else None
            out[key] = {"u": None, "ok": None, "tier": 2,
                        "not_evaluated": why or f"checks_along reported no {key} utilisation on any station"}
    return out


def feasible_set(doc, geo, S, std, girder, actions=None, mdl=None, allow_proposed=False, step=2, **kw):
    """Every candidate, with its verdict; the feasible ones are those failing no check that was evaluated."""
    rows = pattern_rows(doc, girder, allow_proposed)
    results = []
    for n in candidate_counts(rows, step=step):
        c = candidate(doc, girder, n, rows=rows, allow_proposed=allow_proposed)
        results.append(evaluate(c, geo, S, std, girder, actions=actions, mdl=mdl,
                                allow_proposed=allow_proposed, **kw))
    drawn, reachable = as_drawn(doc, girder, allow_proposed)
    engineer = evaluate(drawn, geo, S, std, girder, actions=actions, mdl=mdl,
                        allow_proposed=allow_proposed, **kw)
    feas = [r for r in results if r["feasible"]]
    # Fewest strands among the feasible, which is the cheapest design the checks admit. At tier 1 that
    # selection rule is NOT a design (see `conservatism`): with only the transfer-side checks evaluated it
    # drives the strand count down without limit, so the result says so rather than presenting it as one.
    chosen = min(feas, key=lambda r: r["candidate"]["n_strands"]) if feas else None
    # Whether the search order is monotone in each check, measured rather than assumed. On B12452 it is NOT
    # monotone in transfer tension (u rises from 0.65 at n = 8 to 2.22 at n = 46, then FALLS to 0.94 at the
    # drawn 48), because the drawing's debonding is attached to particular positions: a prefix of the fill
    # order switches on strands whose ends the drawn scheme would have debonded. That is a property of the
    # search order, reported here, and it is why a prefix sweep is a starting point and not a design space.
    mono = {}
    for k in TIER1 + TIER2:
        seq = [(r["candidate"]["n_strands"], (r["checks"].get(k) or {}).get("u")) for r in results]
        seq = [(n, u) for n, u in seq if u is not None]
        mono[k] = all(b >= a for (_, a), (_, b) in zip(seq, seq[1:])) if len(seq) > 1 else None
    return {
        "stage": "P8.3 v1", "adr": "ADR-125", "girder": girder,
        "varied": "strand selection from the drawing's own positions",
        "held_fixed": "member type, depth, girder lines, spacing, deck - v1 limitation, not an approximation: "
                      "changing them changes the actions and needs an envelope per candidate",
        "tier": 2 if actions is not None else 1,
        "tier_note": ("tier 1 only: transfer, debonding, development and cover. The serviceability and strength "
                      "checks were NOT evaluated and are not counted as passed")
                     if actions is None else "tier 2: the frozen actions set was supplied",
        "candidates": results,
        "feasible": [r["candidate"]["n_strands"] for r in feas],
        "selected": chosen,
        "selection_rule": "fewest strands among the feasible candidates",
        "selection_is_a_design": actions is not None,
        "selection_caveat": None if actions is not None else
            "tier 1 only: this selection is NOT a design. Every check evaluated here improves as prestress is "
            "removed, so the rule drives the strand count down and the serviceability and strength checks that "
            "would stop it were not evaluated.",
        "monotone_in": mono,
        "engineer": engineer,
        "engineer_reachable_by_fill_order": reachable,
        "compliant": None,
        "note": "No value was accepted, no description written and no Query Register entry cleared. Every "
                "utilisation came from a tested check; this module computed none of them.",
    }


# ----------------------------------------------------------------------------------- the acceptance test

def conservatism(result, tol=0.0):
    """ADR-125's acceptance test, as a verdict object.

    The platform's selected design must be **no less conservative than the engineer's on every check the platform
    can evaluate**: for each check evaluated on BOTH, u_platform <= u_engineer + tol.

    Three things this deliberately does NOT do:
      * it does not require the engineer's design to be feasible. On SB41 EB and SB42 it is not, and a test that
        required it could only be met by relaxing a check (ADR-090);
      * it does not compare a check that was evaluated on only one side. A missing comparison is reported as
        `not_compared`, never as a pass;
      * it does not pass when the engine selected nothing. No feasible candidate is a finding about the checks or
        the constraints, which is what the original test was for, and it is reported as `no_selection`.
    """
    eng = result["engineer"]["checks"]
    sel = result["selected"]
    # MEASURED DEFECT, found on B12452 before this test was ever quoted (ADR-125 finding 1). On tier 1 the only
    # checks evaluated are transfer, debonding, development and cover, and ALL of them get BETTER as prestress is
    # removed: the engine's "most conservative" design is then the least prestressed one it can detail, which at
    # n = 8 of the drawing's 48 strands passed every tier-1 check and would fail serviceability and strength by a
    # wide margin. A conservatism test on that check set is gameable by under-designing, and passing it would be
    # the ADR-090 defect wearing the opposite sign - a design that looks better because a check was not
    # evaluated. So the test does not run without the strength and serviceability side.
    if result.get("tier", 1) < 2:
        return {"pass": False, "why": "tier1_only",
                "detail": "the acceptance test needs tier 2. On tier 1 every evaluated check improves as "
                          "prestress is removed, so the least-prestressed detailable candidate wins on "
                          "conservatism while failing serviceability and strength unevaluated. Supply the "
                          "frozen actions set.",
                "rows": [], "not_compared": sorted(eng)}
    if sel is None:
        return {"pass": False, "why": "no_selection",
                "detail": "no candidate passed every check that was evaluated. Either a check is wrong or a "
                          "constraint is missing - both are findings, and neither is fixed by moving a number",
                "rows": [], "not_compared": sorted(eng)}
    rows, not_compared = [], []
    for k, v in sel["checks"].items():
        a, b = v.get("u"), (eng.get(k) or {}).get("u")
        if a is None or b is None:
            not_compared.append(k)
            continue
        rows.append({"check": k, "platform": a, "engineer": b, "margin": b - a,
                     "no_less_conservative": a <= b + tol})
    worse = [r for r in rows if not r["no_less_conservative"]]
    return {
        "pass": bool(rows) and not worse,
        "why": "no_check_compared" if not rows else ("less_conservative" if worse else "ok"),
        "tol": tol,
        "rows": rows,
        "worse_on": [r["check"] for r in worse],
        "not_compared": sorted(not_compared),
        "engineer_feasible": result["engineer"]["feasible"],
        "engineer_failed": result["engineer"]["failed"],
        "note": "The engineer's design is NOT required to be feasible. On two of the five bridges it is not "
                "(ADR-110), and that is the reason this test replaced membership (ADR-125).",
    }
