"""P9.1 — the Checker: re-reach a recorded result by an independent route and report agreement.

ADR-111, stage 1. The role and its boundaries are §3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md`:

  * **Input:** a bridge description plus ONE recorded result — a comparison row, a capacity, a gap action's claim.
  * **Forbidden:** sight of the tool or reasoning that produced the number; any write outside its own report; any
    statement of a number it did not get from a tested computation of its own.
  * **Method:** reach the same quantity by a DIFFERENT route and report agreement or disagreement, with both
    figures attached.
  * **Output:** `projects/<id>/check/<date>_<quantity>.md`, plus a register entry where it disagrees.

Two of those are enforced here in code rather than left to discipline, because a Checker that can be talked into
agreeing is worse than none:

  1. `Claim.recorded` is the only place a produced figure may enter, and a `Route` is handed the DESCRIPTION
     ONLY — never the claim. A route therefore cannot read the answer it is meant to reach independently. The
     comparison happens in `check()`, after the route has returned.
  2. Every figure a report states must carry provenance: `own` (this route computed it) or `recorded` (the claim
     under test). `Finding.state` refuses any other label, so a report cannot present a recorded number as though
     the Checker had reproduced it.

What this module does NOT do: it does not write to a description, accept a value, clear a Query Register entry, or
produce a design. Its whole output is agree / disagree and the arithmetic that says so.
"""
from __future__ import annotations

import datetime as _dt
import math
import os
from dataclasses import dataclass, field
from typing import Callable, Optional

__all__ = ["Claim", "Finding", "Route", "ROUTES", "route", "check", "report_markdown", "AGREE", "DISAGREE",
           "CANNOT_EVALUATE"]

AGREE = "AGREE"
DISAGREE = "DISAGREE"
CANNOT_EVALUATE = "CANNOT EVALUATE"


@dataclass(frozen=True)
class Claim:
    """One recorded result put to the Checker. `recorded` is the ONLY produced figure the Checker may see."""
    quantity: str
    recorded: Optional[float]
    unit: str
    source: str
    subject: str = ""
    tolerance_pct: Optional[float] = 1.0

    def __post_init__(self):
        if not self.quantity or not self.source:
            raise ValueError("a claim must name its quantity and where the recorded figure came from")
        # `None` means NO AGREEMENT BAND HAS BEEN SET for this quantity, which is different from a wide one. A
        # cross-METHOD check — the approximate method against strain compatibility, say — legitimately differs by
        # more than an arithmetic reproduction does, and how much counts as agreement is an engineering
        # judgement. The platform's own rule is that a tolerance becomes a gate only after a person has reviewed
        # it (VERIFICATION_STRATEGY.md §4), and ADR-005 is that an AI may not accept its own assumption. So the
        # Checker reports the difference and withholds the VERDICT rather than inventing a band to pass or fail
        # against. Widening a band until a check passes is the same defect as changing a number to suit a report.
        if self.tolerance_pct is not None and self.tolerance_pct <= 0:
            raise ValueError("tolerance must be positive — a tolerance of zero or less cannot be met")


@dataclass
class Finding:
    """What a route computed. Every stated figure carries where it came from."""
    value: Optional[float]
    unit: str
    state: str = "own"
    workings: list = field(default_factory=list)
    refused: Optional[str] = None

    def __post_init__(self):
        if self.state not in ("own", "recorded"):
            raise ValueError(f"a figure is either the Checker's own or the claim's recorded one, not {self.state!r}")
        if self.value is None and not self.refused:
            raise ValueError("a route that produces no figure must say why it refused")


@dataclass(frozen=True)
class Route:
    """An independent way to reach a quantity. It is given the description ONLY — never the claim."""
    name: str
    quantity: str
    describes: str
    fn: Callable


ROUTES: dict = {}


def route(name, quantity, describes):
    def deco(fn):
        r = Route(name=name, quantity=quantity, describes=describes, fn=fn)
        if name in ROUTES:
            raise ValueError(f"route {name!r} is already registered")
        ROUTES[name] = r
        return fn
    return deco


def check(claim: Claim, rt: Route, doc: dict, subject: Optional[str] = None) -> dict:
    """Run `rt` against `doc` and compare with `claim`. The route never sees the claim."""
    if rt.quantity != claim.quantity:
        raise ValueError(f"route {rt.name!r} reaches {rt.quantity!r}, not the claim's {claim.quantity!r}")
    finding: Finding = rt.fn(doc, subject if subject is not None else claim.subject)
    if not isinstance(finding, Finding):
        raise TypeError(f"route {rt.name!r} must return a Finding")
    if finding.state != "own":
        raise ValueError(f"route {rt.name!r} returned a figure it did not compute — that is not a check")

    out = {"claim": claim, "route": rt, "finding": finding, "verdict": CANNOT_EVALUATE,
           "difference": None, "difference_pct": None, "reason": None}
    if finding.value is None:
        out["reason"] = finding.refused
        return out
    if claim.recorded is None:
        out["reason"] = "the claim carries no recorded figure to compare against"
        return out
    if finding.unit != claim.unit:
        out["reason"] = f"units differ: the route gives {finding.unit}, the claim is in {claim.unit}"
        return out

    d = finding.value - claim.recorded
    out["difference"] = d
    if claim.recorded != 0:
        out["difference_pct"] = 100.0 * d / claim.recorded
    if claim.tolerance_pct is None:
        out["reason"] = ("no agreement band has been set for this quantity, so the difference is reported and "
                         "the verdict is withheld. Both figures and the difference between them are above; what "
                         "counts as agreement between two different METHODS is an engineering judgement and the "
                         "Checker does not make it (ADR-005, and VERIFICATION_STRATEGY.md §4 — a tolerance is a "
                         "gate only once a person has reviewed it)")
        return out
    if claim.recorded != 0:
        out["verdict"] = AGREE if abs(out["difference_pct"]) <= claim.tolerance_pct else DISAGREE
    else:
        out["verdict"] = AGREE if d == 0 else DISAGREE
    return out


def report_markdown(out: dict, project: str, when: Optional[str] = None) -> str:
    """The check report. Every figure is labelled with whose it is."""
    c, rt, f = out["claim"], out["route"], out["finding"]
    when = when or _dt.date.today().isoformat()
    L = [f"# Check — {c.quantity}{(' — ' + c.subject) if c.subject else ''} ({project}, {when})",
         "",
         f"**Verdict: {out['verdict']}**",
         "",
         "Produced by the Checker (P9.1, ADR-111). It was given the description and **one recorded figure**, and "
         "reached the same quantity by an independent route. It did not see the tool or the reasoning that "
         "produced the recorded figure, and it changes nothing: no description is written, no value accepted, no "
         "comparison row touched.",
         "",
         "| | figure | whose |",
         "|---|---|---|",
         f"| recorded, under test | {'—' if c.recorded is None else f'{c.recorded:,.3f} {c.unit}'} | "
         f"the platform's, from {c.source} |",
         f"| this check | {'refused' if f.value is None else f'{f.value:,.3f} {f.unit}'} | "
         f"**the Checker's own**, by `{rt.name}` |"]
    if out["difference"] is not None:
        L += [f"| difference | {out['difference']:+,.3f} {c.unit}"
              + (f" ({out['difference_pct']:+.3f} %)" if out["difference_pct"] is not None else "")
              + (f" | tolerance ±{c.tolerance_pct:g} % |" if c.tolerance_pct is not None
                 else " | **no agreement band set — verdict withheld** |")]
    L += ["", f"**The independent route.** {rt.describes}", ""]
    if f.workings:
        L += ["```"] + list(f.workings) + ["```", ""]
    if out["reason"]:
        L += [f"**Why no verdict:** {out['reason']}", ""]
    if out["verdict"] == DISAGREE:
        L += ["**This disagreement is a finding, not a correction.** The Checker states what its own route gives "
              "and what the platform recorded; which is right is not its to decide, and it has changed neither. A "
              "Query Register entry belongs with this report.", ""]
    elif out["verdict"] == AGREE:
        L += ["**Agreement is evidence about the recorded figure, not a guarantee.** It says two routes concur, "
              "which is worth having and is not the same as the quantity being correct — both could share a "
              "wrong input, and inputs this check depends on may themselves be Assumed.", ""]
    return "\n".join(L) + "\n"


def report_path(project: str, quantity: str, when: Optional[str] = None, root: str = ".") -> str:
    when = when or _dt.date.today().isoformat()
    slug = "".join(ch if ch.isalnum() else "_" for ch in quantity).strip("_").lower()
    return os.path.join(root, "projects", project, "check", f"{when}_{slug}.md")


# --------------------------------------------------------------------------------------------------------------
# Route 1 — the shaft's own weight, by arithmetic, with no model built and no solver run.
# --------------------------------------------------------------------------------------------------------------

def _v(x):
    return x.get("value") if isinstance(x, dict) and "value" in x else x


def _rows(block):
    if block is None:
        return []
    if isinstance(block, dict) and "rows" in block:
        return block["rows"] or []
    return block if isinstance(block, list) else []


def _pile(doc, pile_id):
    for s in _rows(doc.get("supports")) or doc.get("supports") or []:
        for p in _rows(s.get("piles")):
            if _v(p.get("id")) == pile_id:
                return p
    return None


def _pile_density(doc):
    for r in _rows((doc.get("materials") or {}).get("concrete")):
        c = r.get("cells") or {}
        if str(c.get("element", "")).strip().lower().startswith("pile"):
            return c.get("density"), (r.get("source") or {}).get("doc")
    return None, None


@route("shaft_self_weight_arithmetic", "pile shaft self weight",
       "The shaft's own weight from the pile's Direct diameter and levels and the pile concrete density, as plain "
       "arithmetic — pi/4 x D^2 x (rl_top - rl_toe) x gamma. No model is built, no section library is consulted "
       "and no solver is run, so this route shares no code with the one that produced the recorded figure.")
def shaft_self_weight(doc, pile_id):
    p = _pile(doc, pile_id)
    if p is None:
        return Finding(None, "kN", refused=f"pile {pile_id!r} is not in this description")
    D, top, toe = _v(p.get("diameter")), _v(p.get("rl_top")), _v(p.get("rl_toe"))
    gamma, gdoc = _pile_density(doc)
    missing = [n for n, x in (("diameter", D), ("rl_top", top), ("rl_toe", toe), ("pile concrete density", gamma))
               if x is None]
    if missing:
        return Finding(None, "kN",
                       refused=f"{', '.join(missing)} absent from the description — the Checker does not supply a "
                               f"dimension or a density it was not given")
    D_m = float(D) / 1000.0 if float(D) > 100 else float(D)
    L = float(top) - float(toe)
    if L <= 0:
        return Finding(None, "kN", refused=f"rl_top {top} is not above rl_toe {toe}; the length would be {L:+.3f} m")
    area = math.pi / 4.0 * D_m ** 2
    w = area * L * float(gamma)
    return Finding(w, "kN", workings=[
        f"pile          : {pile_id}",
        f"diameter   D  : {D_m:.3f} m          (Direct)",
        f"rl_top        : {float(top):+.3f} m",
        f"rl_toe        : {float(toe):+.3f} m",
        f"length     L  : {L:.3f} m            (rl_top - rl_toe)",
        f"area    pi/4D^2: {area:.4f} m2",
        f"density gamma : {float(gamma):.1f} kN/m3   (concrete schedule"
        + (f", {gdoc}" if gdoc else "") + ")",
        f"weight        : {area:.4f} x {L:.3f} x {float(gamma):.1f} = {w:,.1f} kN",
    ])


# --------------------------------------------------------------------------------------------------------------
# Route 2 — which ULS load factor a barrier item is carried at, read off the DESCRIPTION's own tags.
#
# Deliberately aimed at the defect class of ADR-096: a SELECTION error, not an arithmetic one. The tool that got
# it wrong read each barrier's part from a load case that had already been built with the barrier switch on, where
# every barrier reports `DLb`, so the SDLs branch was unreachable and every barrier was re-factored from 2.0
# instead of its real 1.4. The tests passed throughout, because they pinned the re-factoring arithmetic, which was
# always right.
#
# This route never builds a case and never imports the load layer: it applies ADR-048's rule to the description's
# own barrier rows. A barrier whose weight is Direct, Calculated or Confirmed-Engineer is carried in SDLs; any
# other barrier, and any barrier with no recorded weight, is carried in SDLp; a `barrier_sdl_action = SDLp`
# project setting puts every barrier in SDLp whatever its tag. The ULS factor itself is read from the standards
# registry rather than written in here, and the route prints that entry's status, which is
# code-extracted-unverified while gate 1 is open.
# --------------------------------------------------------------------------------------------------------------

_KNOWN_WEIGHT = ("Direct", "Calculated", "Confirmed-Engineer")


def _barrier_rows(doc):
    return _rows((doc.get("deck") or {}).get("barriers"))


def _barrier(doc, item_id):
    for b in _barrier_rows(doc):
        if _v(b.get("id")) == item_id:
            return b
    return None


def _tag_of(rec):
    """The tag of the value actually in use. A proposed override carries its own tag."""
    if not isinstance(rec, dict):
        return None
    cur = rec.get("current")
    if cur and isinstance(rec.get(cur), dict) and rec[cur].get("tag"):
        return rec[cur]["tag"]
    return rec.get("tag")


def _uls_factor(part):
    """The ULS factor for an action part, from the standards registry — never written in this module."""
    try:
        from standards.accessor import Standards
    except Exception as exc:                                             # pragma: no cover - import guard
        return None, None, f"the standards registry could not be read ({exc})"
    try:
        v = Standards().get(f"AS5100.2:load_factor:{part}")
    except Exception as exc:
        return None, None, f"no standards entry for {part!r} ({exc})"
    val = v.value["uls"] if isinstance(v.value, dict) else v.value
    if val is None:
        return None, None, f"the {part} entry carries no ULS factor"
    return float(val), v.status, None


@route("barrier_uls_factor_from_description", "barrier ULS load factor",
       "Which ULS load factor a barrier item is carried at, reached from the description's own tags by ADR-048's "
       "rule — a barrier whose weight is Direct, Calculated or Confirmed-Engineer is SDLs, any other is SDLp, and "
       "a barrier_sdl_action = SDLp setting puts every barrier in SDLp. No load case is built, the load layer is "
       "not imported and no solver is run, so this route cannot inherit the part a built case reports. The factor "
       "itself is read from the standards registry and its status is printed with it.")
def barrier_uls_factor(doc, item_id):
    b = _barrier(doc, item_id)
    if b is None:
        have = ", ".join(str(_v(x.get("id"))) for x in _barrier_rows(doc)) or "none"
        return Finding(None, "-", refused=f"barrier item {item_id!r} is not in this description (it has: {have})")

    if bool(_v((doc.get("analysis") or {}).get("barrier_as_dead_load"))):
        return Finding(None, "-", refused="this description opts the barriers into the dead-load case "
                                          "(analysis.barrier_as_dead_load, ADR-098), so the factor is the "
                                          "dead-load one and not an SDL part; this route reaches only the "
                                          "ADR-048 SDL selection and does not supply a factor it was not given")

    forced = False
    for r in _rows((doc.get("combinations") or {}).get("settings")):
        c = r.get("cells") or r
        if str(c.get("item", "")).strip() == "barrier_sdl_action" and str(c.get("value", "")).strip() == "SDLp":
            forced = True

    rec = b.get("weight")
    tag = _tag_of(rec)
    if forced:
        part, why = "SDLp", "combinations.settings barrier_sdl_action = SDLp — every barrier is SDLp whatever its tag"
    elif rec is None:
        part, why = "SDLp", "no weight recorded for this item, so its weight is not accurately known"
    elif tag in _KNOWN_WEIGHT:
        part, why = "SDLs", f"the weight in use is tagged {tag} — accurately known"
    else:
        part, why = "SDLp", f"the weight in use is tagged {tag or 'untagged'} — not accurately known"

    f, status, refused = _uls_factor(part)
    if f is None:
        return Finding(None, "-", refused=refused)

    w = _v(rec) if rec is not None else None
    return Finding(f, "-", workings=[
        f"barrier item   : {item_id}",
        f"recorded weight: {'none' if w is None else f'{float(w):.3f} kN/m'}"
        + (f"   (tag {tag})" if tag else ""),
        f"ADR-048 rule   : {why}",
        f"action part    : {part}",
        f"ULS factor     : {f:g}   (standards entry AS5100.2:load_factor:{part}, status {status})",
        "",
        "No load case was built and the load layer was not imported, so this factor cannot have been inherited",
        "from the part a built case reports — which is the exact way ADR-096's barrier-factor bug arose.",
        f"The factor is only as good as the standards entry behind it: {status} while gate 1 is open.",
    ])


# --------------------------------------------------------------------------------------------------------------
# Route 3 — the DIFFERENCE between the platform's two readings of a pile's axial force, by arithmetic.
#
# Aimed at the defect class of ADR-100, which §5 item 3 of the plan picks as the best of the seeded-defect set
# because NO test fails when it is present. The platform carries two readings of a pile's axial force: the maximum
# over every element of the pile, which under gravity sits at the TOE and carries the whole shaft's own weight,
# and the reading at the pile HEAD, which is what drawing 0201 table 1 is stated at (ADR-094). Every `Pile ... N
# max` row in every comparison report was produced by the first where the benchmark wants the second.
#
# A tool that does not distinguish the two reports the same figure for both, so the difference it reports is zero
# and nothing in the row looks wrong. This route reaches what that difference MUST be, from the pile's own Direct
# diameter and levels, the pile concrete density and the limit state's load factor on cast-in-place concrete dead
# load — read from the standards registry, never written in here. It builds no model, runs no solver and imports
# nothing from the model layer, so it has no path to the reading rule it is checking.
#
# The subject names the pile and the limit state: `A-05@SLS` or `A-05@ULS`. SLS carries the self weight at 1.0,
# ULS at the registry's DLc ULS factor, which is the x1.200 the A10 re-issue runs printed on every pile.
# --------------------------------------------------------------------------------------------------------------

_LIMIT_STATES = ("SLS", "ULS")


def _dead_load_factor(limit_state):
    """The factor the shaft's own weight is carried at, from the standards registry — never written in here."""
    if limit_state == "SLS":
        return 1.0, "serviceability — the self weight is carried unfactored", None
    try:
        from standards.accessor import Standards
    except Exception as exc:                                             # pragma: no cover - import guard
        return None, None, f"the standards registry could not be read ({exc})"
    try:
        v = Standards().get("AS5100.2:load_factor:DLc")
    except Exception as exc:
        return None, None, f"no standards entry for the cast-in-place concrete dead load factor ({exc})"
    val = v.value["uls"] if isinstance(v.value, dict) else v.value
    if val is None:
        return None, None, "the DLc entry carries no ULS factor"
    return float(val), f"standards entry AS5100.2:load_factor:DLc uls, status {v.status}", None


def _split_subject(subject):
    s = str(subject or "")
    if "@" not in s:
        return s, None
    pile, _, ls = s.partition("@")
    return pile.strip(), ls.strip().upper()


@route("pile_reading_difference_arithmetic", "pile whole-pile minus head axial difference",
       "What the difference between the platform's two readings of a pile's axial force MUST be, from the pile's "
       "Direct diameter and levels, the pile concrete density and the limit state's factor on cast-in-place "
       "concrete dead load — pi/4 x D^2 x (rl_top - rl_toe) x gamma x the factor. The whole-pile maximum sits at "
       "the toe and carries the shaft's own weight; the head reading does not. No model is built, no solver is "
       "run and nothing is imported from the model layer, so this route has no path to the reading rule it is "
       "checking: a tool that reports the same figure for both readings cannot make this route report zero.")
def pile_reading_difference(doc, subject):
    pile_id, ls = _split_subject(subject)
    if ls is None:
        return Finding(None, "kN", refused=f"the subject {subject!r} does not name a limit state — give it as "
                                           f"<pile>@SLS or <pile>@ULS, because the difference is the shaft's own "
                                           f"weight at that limit state's factor and differs between them")
    if ls not in _LIMIT_STATES:
        return Finding(None, "kN", refused=f"limit state {ls!r} is not one this route reaches "
                                           f"({' or '.join(_LIMIT_STATES)})")
    base = shaft_self_weight(doc, pile_id)
    if base.value is None:
        return Finding(None, "kN", refused=base.refused)

    gf, why, refused = _dead_load_factor(ls)
    if gf is None:
        return Finding(None, "kN", refused=refused)

    d = base.value * gf
    return Finding(d, "kN", workings=list(base.workings) + [
        "",
        f"limit state   : {ls}",
        f"load factor   : {gf:g}   ({why})",
        f"difference    : {base.value:,.1f} x {gf:g} = {d:,.1f} kN",
        "",
        "This is what the whole-pile maximum must exceed the head reading BY. The whole-pile maximum is taken",
        "over every element of the pile and under gravity sits at the toe, which carries the shaft's own weight;",
        "the head reading does not, and drawing 0201 table 1 is stated at the head (ADR-094). A tool that does",
        "not distinguish the two readings reports the same figure for both and so reports a difference of zero,",
        "which is the ADR-100 defect; no model was built here, so this route cannot inherit that.",
    ])


# --------------------------------------------------------------------------------------------------------------
# Route 4 — a girder's mid-span flexural capacity by the AS 5100.5 APPROXIMATE method (T24).
#
# The platform's phiMu comes from a strain-compatibility engine over the section library. This route reaches the
# same quantity by Cl 8.1.8's approximate method — a rectangular stress block in the deck slab and the tendon
# stress at ultimate from a closed form — reading the strand pattern, girder depth, slab thickness, deck f'c,
# strand area and fpb from the description. It imports no section library, builds no model and runs no solver,
# so it shares neither code nor method with the figure it checks. `tools/phimu_hand_check.py` already did exactly
# this once, by hand, on SB42 42-S1-05; this route is that check made repeatable so a sweep can run it.
#
# TWO THINGS IT IS NOT, both stated rather than hidden:
#
#   1. **It is not independent of the platform's flange idealisation.** The approximate method needs an effective
#      deck width, and no description in this set records one — `top_flange_width` is Missing-Flagged throughout.
#      The route therefore takes the GIRDER SPACING from the description's own line offsets, which is the
#      grillage idealisation of ADR-021 (composite flange on the P1 deck width), and prints that it has done so.
#      A route that invented a width would be worse, and one that refused everywhere would check nothing.
#   2. **It refuses on an EDGE girder.** There the effective flange is half the spacing plus the overhang, and
#      the overhang needs `edge_flange_setback`, which is Missing-Flagged. The Checker does not supply a
#      dimension it was not given, so an edge girder gets no figure and a stated reason.
#
# Its coefficients are the platform's transcription of AS 5100.5 and are unverified while gate 1 is open, so a
# disagreement here can be the transcription as easily as the engine.
# --------------------------------------------------------------------------------------------------------------

def _girder_rows(doc):
    return _rows((doc.get("superstructure") or {}).get("members"))


def _offset(row):
    """A girder line's offset from the setout line: the mean of its two end offsets where both are given."""
    a, b = _v(row.get("line_offset_A")), _v(row.get("line_offset_B"))
    vals = [float(x) for x in (a, b) if x is not None]
    return sum(vals) / len(vals) if vals else None


def _effective_width_m(doc, girder_id):
    """(width in m, how it was reached) or (None, why not). Never a width the description did not give."""
    rows = _girder_rows(doc)
    if not rows:
        return None, "this description records no girder members, so no girder spacing can be reached"
    ids = [_v(r.get("id")) for r in rows]
    if girder_id not in ids:
        return None, f"girder {girder_id!r} is not in this description (it has: {', '.join(str(i) for i in ids)})"
    i = ids.index(girder_id)
    if i == 0 or i == len(ids) - 1:
        return None, (f"{girder_id} is an EDGE girder ({'first' if i == 0 else 'last'} of {len(ids)}). Its "
                      f"effective flange is half the spacing plus the deck overhang, and the overhang needs "
                      f"superstructure.edge_flange_setback, which is Missing-Flagged in this set. The Checker "
                      f"does not supply a dimension it was not given")
    here, left, right = _offset(rows[i]), _offset(rows[i - 1]), _offset(rows[i + 1])
    if None in (here, left, right):
        return None, (f"a girder line offset next to {girder_id} is absent from the description, so the spacing "
                      f"cannot be computed from the description's own values")
    sl, sr = abs(here - left), abs(right - here)
    w = (sl + sr) / 2.0
    return w, (f"girder spacing from the description's own line offsets: {sl:.4f} m to {ids[i - 1]}, "
               f"{sr:.4f} m to {ids[i + 1]}, mean {w:.4f} m")


@route("phimu_approximate_method", "girder phiMu at mid-span",
       "A girder's mid-span flexural capacity by AS 5100.5 Cl 8.1.8's APPROXIMATE method — rectangular stress "
       "block in the deck slab, tendon stress at ultimate from the closed form, phi from Table 2.3.2 — reading "
       "the strand pattern, girder depth, slab thickness, deck f'c, strand area and fpb from the description. No "
       "section library is imported, no model is built and no solver is run, so it shares neither code nor "
       "method with the strain-compatibility figure it checks. It is NOT independent of the platform's flange "
       "idealisation: no description here records an effective deck width, so the route takes the girder spacing "
       "from the description's own line offsets (ADR-021's idealisation) and prints that it has. It REFUSES on "
       "an edge girder, where the overhang would be needed and is Missing-Flagged.")
def phimu_approximate(doc, girder_id):
    w, why = _effective_width_m(doc, girder_id)
    if w is None:
        return Finding(None, "kNm", refused=why)

    T = ((doc.get("superstructure") or {}).get("supert_types") or [{}])[0]
    h = _v(T.get("haunch"))
    if h is None:
        return Finding(None, "kNm", refused="the description records no haunch for this girder type, and the "
                                            "approximate method needs the depth to the strand centroid — the "
                                            "Checker does not substitute one")
    try:
        import sys as _sys
        _root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        if os.path.join(_root, "tools") not in _sys.path:
            _sys.path.insert(0, os.path.join(_root, "tools"))
        from phimu_hand_check import check_doc
    except Exception as exc:                                             # pragma: no cover - import guard
        return Finding(None, "kNm", refused=f"the approximate-method check could not be loaded ({exc})")
    try:
        out = check_doc(doc, w, [float(h)])[0]
    except (KeyError, IndexError, TypeError, ValueError, StopIteration, ArithmeticError) as exc:
        # ArithmeticError covers an empty bonded-strand set, which divides by zero at the strand centroid: a
        # description with no bonded bottom strands gives no figure, rather than one from an empty pattern.
        return Finding(None, "kNm",
                       refused=f"the description does not carry an input the approximate method needs "
                               f"({type(exc).__name__}: {exc}) — no value is substituted for it")

    return Finding(float(out["phiMu"]), "kNm", workings=[
        f"girder             : {girder_id}",
        f"effective width  b : {w:.4f} m",
        f"                     {why}",
        f"                     NOT a recorded width: top_flange_width is Missing-Flagged in this set, so this is",
        f"                     the platform's own flange idealisation (ADR-021) and not an independent input.",
        f"haunch             : {float(h):.0f} mm      (from the description)",
        f"bonded bottom strands: {out['n']}   Apt {out['Apt']:,.0f} mm2",
        f"dp                 : {out['dp']:,.0f} mm    (depth to the strand centroid)",
        f"sigma_pu           : {out['sigma_pu']:,.0f} MPa   (Cl 8.1.8 closed form)",
        f"dn                 : {out['dn']:,.1f} mm    stress block "
        + ("INSIDE the slab" if out["block_in_slab"] else "BELOW the slab — the rectangular-block assumption is "
                                                          "then approximate"),
        f"kuo                : {out['kuo']:.3f}",
        f"Mu  (nominal)      : {out['Mu']:,.0f} kNm",
        f"phi                : {out['phi']:.3f}   (Table 2.3.2)",
        f"phiMu              : {out['phiMu']:,.0f} kNm",
        "",
        "No section library was imported, no model built and no solver run. The coefficients are the platform's",
        "transcription of AS 5100.5 and are UNVERIFIED while gate 1 is open, so a disagreement here can be the",
        "transcription as easily as the engine.",
    ])
