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
    tolerance_pct: float = 1.0

    def __post_init__(self):
        if not self.quantity or not self.source:
            raise ValueError("a claim must name its quantity and where the recorded figure came from")
        if self.tolerance_pct <= 0:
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
              + f" | tolerance ±{c.tolerance_pct:g} % |"]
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
