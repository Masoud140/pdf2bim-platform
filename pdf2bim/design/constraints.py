"""P8.2 — the constraint model: what bounds each design decision, and how far that bound can be trusted.

`docs/P8_DESIGN_ENGINE_PLAN.md` §P8.2. The platform checks a design; the goal is to produce one. P8.1
(`tools/decision_catalogue.py`) wrote down every decision the platform currently READS as an input. This module
says, for each of those decisions, what BOUNDS it — and refuses to pretend a bound is sound when it is not.

Three kinds of bound, and the distinction is the whole point:

  * `clause`   — a code rule, referenced by the id of an existing entry in `standards/data`. A clause constraint
                 NEVER carries a number of its own: it carries the entry id, and the value and the status come
                 from the accessor at resolve time. Gate 1 is therefore visible rather than assumed — while every
                 entry is `code-extracted-unverified` or `transcribed-unverified`, every clause bound resolves
                 unverified, and `feasible()` refuses to call anything compliant.
  * `library`  — what products exist. The platform has no product catalogue, so a library bound is built by
                 OBSERVING the example descriptions (`observed_library`): which Super-T sections, strand
                 diameters and bar sizes actually appear. That is a record of what this project used, NOT the
                 manufacturers' range, and it is labelled `observed-not-a-catalogue` so it can never be read as
                 "these are the available sizes".
  * `geometry` — a project constraint read from the description itself (deck width, skew, levels, span). Read,
                 never invented: a field that is absent makes the bound `absent`, which is a finding for the
                 design engine, not a default to fill in.

What this module does NOT do, deliberately:

  * it does not evaluate a candidate design against the codes — the existing checks in `pdf2bim/design/` do that,
    and duplicating them here would create a second opinion with no test behind it;
  * it does not invent a clause number, a limit or a product size, under any circumstance;
  * it does not declare anything feasible. `feasible()` returns a verdict object whose `compliant` is None while
    any binding clause is unverified, because an unverified bound cannot support a compliance claim (ADR-009).

Nothing here is design-approved. Standards entries remain unverified until the licensed codes are located and a
person reviews them (gate 1).
"""
import os
from collections import OrderedDict, namedtuple

CLAUSE, LIBRARY, GEOMETRY = "clause", "library", "geometry"

Bound = namedtuple("Bound", "kind ref bounds note")
Resolved = namedtuple("Resolved", "kind ref bounds note status value")

#: What bounds each decision of the P8.1 catalogue. Keyed exactly as the catalogue names them, "<group>/<name>",
#: so a decision that is renamed there shows up here as an orphan rather than quietly losing its bounds
#: (`tests/design/test_constraints.py` pins that both ways round).
#:
#: Every `clause` ref is the id of an entry that exists in standards/data — the test asserts it, so a typo or a
#: hopeful clause reference fails rather than resolving to nothing.
BOUNDS = OrderedDict([
    ("Deck/Slab thickness", [
        Bound(CLAUSE, "AS5100.5:cover:placement_tendons", "minimum thickness to place the steel with its cover",
              "the entry bounds cover and placement, not the slab directly: it is the slab's lower bound only "
              "through the bar arrangement, so the design engine must resolve it against the deck bars"),
        Bound(GEOMETRY, "deck.slab_thickness", "the value the engineer chose, for comparison", ""),
    ]),
    ("Deck/Surfacing thickness", [
        Bound(GEOMETRY, "deck.surfacing_thickness", "read from the drawings; a load, not a design choice here",
              "it bounds nothing in the engine but changes every load case, so it is listed rather than omitted"),
    ]),
    ("Girder/Member type", [
        Bound(LIBRARY, "supert_types[].section", "the sections that exist", ""),
        Bound(GEOMETRY, "superstructure.type", "what the bridge is", ""),
    ]),
    ("Girder/Girder depth", [
        Bound(LIBRARY, "supert_types[].depth", "depths that exist in the observed set", ""),
        Bound(CLAUSE, "AS5100.5:capacity_factor:phi_bending", "capacity in bending at the chosen depth", ""),
        Bound(CLAUSE, "AS5100.5:flexure:minimum_strength_factor", "minimum strength, which can govern a deep "
                                                                  "lightly stressed section", ""),
    ]),
    ("Girder/Girder lines", [
        Bound(GEOMETRY, "deck.edge_left / edge_right", "how many lines fit the deck width", ""),
        Bound(CLAUSE, "AS5100.5:capacity_factor:phi_bending", "each line's share of the load", ""),
    ]),
    ("Girder/Haunch", [
        Bound(GEOMETRY, "supert_types[].haunch", "set by the deck soffit against the girder top", ""),
    ]),
    ("Prestress/Strands in the pattern", [
        Bound(LIBRARY, "materials.strand[].diameter", "the strand sizes in use", ""),
        Bound(CLAUSE, "AS5100.5:crack_control:uncracked_tension_limit", "service tension at the soffit", ""),
        Bound(CLAUSE, "AS5100.5:crack_control:tension_limit_bonded_steel", "the higher limit where bonded steel "
                                                                          "is present", ""),
        Bound(CLAUSE, "AS5100.5:transfer:compression_limit", "compression at transfer, the upper bound on how "
                                                             "much prestress may be applied", ""),
        Bound(CLAUSE, "AS5100.5:capacity_factor:phi_bending", "ultimate capacity, the lower bound", ""),
    ]),
    ("Prestress/Strands debonded", [
        Bound(CLAUSE, "AS5100.5:transfer:compression_limit", "end-region stress at transfer", ""),
        Bound(CLAUSE, "AS5100.5:prestress:transmission_length", "over what length the debonded strand develops",
              ""),
    ]),
    ("Prestress/Jacking ratio", [
        Bound(CLAUSE, "AS5100.5:relaxation:k6", "relaxation at the jacking stress", ""),
        Bound(GEOMETRY, "supert_types[].jacking_ratio", "the ratio the drawings give", ""),
    ]),
    ("Prestress/f'cp at transfer", [
        Bound(CLAUSE, "AS5100.5:transfer:compression_limit", "the transfer compression limit is a factor on "
                                                             "f'cp, so this decision moves its own limit", ""),
        Bound(CLAUSE, "AS5100.5:concrete:table_3_1_2", "the properties that follow from the strength", ""),
    ]),
    ("Prestress/Age at transfer", [
        Bound(CLAUSE, "AS5100.5:creep:basic_coefficient", "creep from the age at first loading", ""),
        Bound(CLAUSE, "AS5100.5:losses:simplified", "the loss model that uses it", ""),
    ]),
    ("Reinforcement/Girder bar rows", [
        Bound(LIBRARY, "supert_types[].bars[].diameter", "the bar sizes in use", ""),
        Bound(CLAUSE, "AS5100.5:cover:placement_tendons", "cover and placement", ""),
        Bound(CLAUSE, "AS5100.5:crack_control:table_8_6_2_1", "crack control, which sets bar spacing", ""),
    ]),
    ("Reinforcement/Deck bar rows", [
        Bound(LIBRARY, "supert_types[].deck_bars[].diameter", "the bar sizes in use", ""),
        Bound(CLAUSE, "AS5100.5:crack_control:table_8_6_2_1", "crack control in the deck", ""),
    ]),
    ("Reinforcement/Fitment zones", [
        Bound(LIBRARY, "supert_types[].fitments[].diameter", "the fitment bar sizes in use", ""),
        Bound(CLAUSE, "AS5100.5:shear:general_method", "shear and torsion demand sets the fitment spacing", ""),
        Bound(CLAUSE, "AS5100.5:capacity_factor:phi_shear_torsion", "the capacity factor on it", ""),
    ]),
    ("Bearings/Bearings", [
        Bound(LIBRARY, "bearings.items[].type", "the bearing types in use", ""),
        Bound(GEOMETRY, "bearings.items[].plan_a / plan_b", "the seat the substructure provides", ""),
    ]),
])

#: Decisions the catalogue records for which this module declares NO bound yet, with the reason. Listed
#: explicitly so the gap is visible in the report instead of looking like an oversight; the test asserts that
#: every catalogue decision is either bounded above or named here, so a new decision cannot slip through
#: unnoticed in either direction.
UNBOUNDED = OrderedDict([
    ("substructure", "pile diameter and length, headstock size and pier form are bounded by the geotechnical "
                     "report (pile capacity and soil springs) and by AS 5100.3, neither of which is in the "
                     "platform: the geotechnical appendix has not been supplied (A13) and there is no AS 5100.3 "
                     "standards data at all. Declaring a bound here would be inventing one."),
    ("materials", "concrete grades and strand grade are the engineer's choice from what a supplier offers; the "
                  "platform has no product catalogue, and the observed library is a record of this project's "
                  "choices, not a range to choose from."),
    ("deck geometry", "carriageway widths, edges, end gaps and barrier counts come from the road design and the "
                      "project brief, which are outside the bridge set entirely."),
    ("durability", "exposure classification and the cover that follows from it need AS 5100.5 section 4 data "
                   "that is not extracted; k4 (the environment coefficient) is Missing - Flagged on every "
                   "example bridge for the same reason."),
])


def observed_library(docs):
    """What products the example descriptions actually use: {field: sorted distinct values}.

    This is an OBSERVATION of eight bridges from one design office, not a product catalogue, and it is labelled
    as such wherever it is reported. A design engine may use it to stay inside what has demonstrably been built;
    it may not use it to conclude that something else is unavailable.
    """
    out = {k: set() for k in ("supert_types[].section", "supert_types[].depth", "materials.strand[].diameter",
                              "supert_types[].bars[].diameter", "supert_types[].deck_bars[].diameter",
                              "supert_types[].fitments[].diameter", "bearings.items[].type")}

    def val(x):
        if isinstance(x, dict):
            ovs = x.get("overrides") or []
            if ovs:
                v = ovs[-1].get("value")
                return v.get("value") if isinstance(v, dict) and "value" in v else v
            return x.get("value")
        return x

    def rows(t):
        if isinstance(t, dict):
            return [r.get("cells", r) for r in t.get("rows", [])]
        if isinstance(t, list):
            return [r.get("cells", r) if isinstance(r, dict) else r for r in t]
        return []

    for doc in docs:
        for T in ((doc.get("superstructure") or {}).get("supert_types") or []):
            for f, key in (("section", "supert_types[].section"), ("depth", "supert_types[].depth")):
                v = val(T.get(f))
                if v is not None:
                    out[key].add(v)
            for f, key in (("bars", "supert_types[].bars[].diameter"),
                           ("deck_bars", "supert_types[].deck_bars[].diameter"),
                           ("fitments", "supert_types[].fitments[].diameter")):
                for r in rows(T.get(f)):
                    v = val(r.get("diameter")) if isinstance(r, dict) else None
                    if v is not None:
                        out[key].add(v)
        for r in rows((doc.get("materials") or {}).get("strand")):
            v = val(r.get("diameter")) if isinstance(r, dict) else None
            if v is not None:
                out["materials.strand[].diameter"].add(v)
        for r in rows((doc.get("bearings") or {}).get("items")):
            v = val(r.get("type")) if isinstance(r, dict) else None
            if v is not None:
                out["bearings.items[].type"].add(v)
    # A diameter recorded as 20 on one bridge and 20.0 on another is the same bar, so numeric values are
    # compared as floats; this is a representation fix only and changes no value. Non-numeric values (a section
    # mark, a bearing type) are left exactly as the description spells them.
    def norm(v):
        if isinstance(v, bool):
            return v
        if isinstance(v, (int, float)):
            return float(v)
        return v

    cleaned = {}
    for k, v in out.items():
        vs = {norm(x) for x in v}
        nums = all(isinstance(x, float) for x in vs)
        cleaned[k] = sorted(vs) if (nums or all(isinstance(x, str) for x in vs)) else sorted(vs, key=str)
    return cleaned


def resolve(decision, std, library=None):
    """[Resolved] for one decision: every bound with the status it actually has right now.

    A clause bound takes its status and value from the accessor, so gate 1 shows through instead of being
    assumed. A standards id that is not in the data resolves `absent` rather than raising, because the report
    must be able to show a missing bound; the test is what forbids one from being committed.
    """
    out = []
    for b in BOUNDS.get(decision, []):
        status, value = "n/a", None
        if b.kind == CLAUSE:
            e = std.entries.get(b.ref)
            if e is None:
                status = "absent"
            else:
                status = e.get("status") or "absent"
                value = e.get("value")
        elif b.kind == LIBRARY:
            vals = (library or {}).get(b.ref)
            status = "observed-not-a-catalogue" if vals else "absent"
            value = vals
        elif b.kind == GEOMETRY:
            status = "from-the-description"
        out.append(Resolved(b.kind, b.ref, b.bounds, b.note, status, value))
    return out


def unverified(resolved):
    """The clause bounds among `resolved` that cannot support a compliance claim: every status below 'checked'."""
    from standards.accessor import STATUS_ORDER
    bad = []
    for r in resolved:
        if r.kind != CLAUSE:
            continue
        if r.status not in STATUS_ORDER or STATUS_ORDER.index(r.status) < STATUS_ORDER.index("checked"):
            bad.append(r)
    return bad


class Verdict(namedtuple("Verdict", "decision bounds unverified compliant reason")):
    """`compliant` is True / False only when every binding clause is verified; otherwise None."""
    __slots__ = ()


def feasible(decision, std, library=None):
    """Whether `decision` can be called compliant on the standards data as it stands — which, at gate 1, it
    cannot. Returns a Verdict with `compliant=None` and the reason, never a bare boolean: a caller that treats
    "no failure found" as "compliant" is the failure mode this guards against (ADR-009).
    """
    rs = resolve(decision, std, library)
    if not rs:
        return Verdict(decision, rs, [], None, f"no bound is declared for {decision!r}: see constraints.UNBOUNDED")
    n_clause = sum(1 for r in rs if r.kind == CLAUSE)
    bad = unverified(rs)
    if bad:
        return Verdict(decision, rs, bad, None,
                       f"{len(bad)} of {n_clause} binding clause(s) are unverified "
                       f"({', '.join(sorted({r.status for r in bad}))}); no compliance claim can rest on them "
                       f"until the licensed codes are located and a person reviews them (gate 1, ADR-009)")
    if n_clause == 0:
        # No clause binds this decision at all. "Nothing failed" must never read as "verified" here: a decision
        # bounded only by the observed library or by the project's own geometry is not bounded by the code, and
        # saying every binding clause is verified would be true and useless, because there are none.
        kinds = ", ".join(sorted({r.kind for r in rs})) or "none"
        return Verdict(decision, rs, [], None,
                       f"NO code clause binds this decision in the model: it carries {n_clause} clause bound(s) "
                       f"and is declared only by {kinds}. That is a gap in the constraint model, not a pass — "
                       f"either the clause has not been declared yet or the decision genuinely sits outside the "
                       f"code (see constraints.UNBOUNDED for the ones known to)")
    return Verdict(decision, rs, [], None,
                   f"all {n_clause} binding clause(s) are verified, but this module does not evaluate a "
                   "candidate: run the checks in pdf2bim/design/ and read their result")


def decisions():
    """Every decision this module declares a bound for, in catalogue order."""
    return list(BOUNDS)
