#!/usr/bin/env python3
"""P8.1: every design decision the platform currently READS, across the example bridges, with where it came from.

    python3 tools/decision_catalogue.py --out docs/DESIGN_DECISION_CATALOGUE.md --json docs/design_decision_catalogue.json

The platform checks a design; the goal is to produce one (`docs/P8_DESIGN_ENGINE_PLAN.md`). The first step is to
write down what an engineer actually decided on each worked bridge and, for every one of those decisions, whether
the platform reads it off a drawing or has to be told. That is what this builds:

  - one row per (bridge, decision), with the value, its unit, its tag (Direct / Calculated / Model / Assumed /
    Missing-Flagged) and the drawing it came from;
  - a roll-up per decision across the bridges: always Direct, sometimes assumed, or never on the drawings at all.

The roll-up is the point. A decision that is Direct on all eight bridges is one the design engine will have to
MAKE, because the drawings only record the answer. A decision that is Missing-Flagged everywhere is one the
platform must be told whatever it does. Nothing here is new engineering: it reads the descriptions and reports
what is in them, tags and all, and invents no value.
"""
import argparse
import json
import os
import sys
from collections import OrderedDict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

# The example bridges, in the order the dashboard lists them.
BRIDGES = [
    ("BR13A", "B12639", "projects/BR13A/BR13A.bridge.0.2.json", "Super-T"),
    ("B12626", "B12626", "projects/B12626/B12626.bridge.0.2.json", "Super-T"),
    ("SB01", "B12452", "projects/B12452/B12452.bridge.0.2.json", "Super-T"),
    ("SB02", "B12453", "projects/B12453/B12453.bridge.0.2.json", "Super-T"),
    ("SB42 S1", "B12461", "projects/B12461-S1/B12461-S1.bridge.0.2.json", "Super-T"),
    ("SB42 S2", "B12461", "projects/B12461-S2/B12461-S2.bridge.0.2.json", "Super-T"),
    ("SB41 EB S1", "B12460", "projects/B12460-S1/B12460-S1.bridge.0.2.json", "Super-T"),
    ("SB41 EB S2", "B12460", "projects/B12460-S2/B12460-S2.bridge.0.2.json", "Super-T"),
    ("SB41 EB S3", "B12460", "projects/B12460-S3/B12460-S3.bridge.0.2.json", "Super-T"),
    ("SB41 EB S4", "B12460", "projects/B12460-S4/B12460-S4.bridge.0.2.json", "Super-T"),
    ("SB41 WB S1", "B12459", "projects/B12459-S1/B12459-S1.bridge.0.2.json", "Super-T"),
    ("SB41 WB S2", "B12459", "projects/B12459-S2/B12459-S2.bridge.0.2.json", "Super-T"),
]

TAG_ORDER = ["Direct", "Calculated", "Standard-verify", "Input-user", "Model", "Assumed", "Missing-Flagged", "absent"]
FROM_DRAWING = {"Direct", "Calculated"}
NOT_ON_DRAWING = {"Assumed", "Missing-Flagged"}


def cell(x):
    """(value, tag, source) of a description field, whatever shape it has. The value the Reader would use is the
    latest override where one exists, so that is what is reported, with the override's own tag."""
    if not isinstance(x, dict):
        return (x, "Direct" if x is not None else "absent", "")
    tag = x.get("tag") or "absent"
    val = x.get("value")
    ovs = x.get("overrides") or []
    if ovs:
        ov = ovs[-1]
        v = ov.get("value")
        val = v.get("value") if isinstance(v, dict) and "value" in v else v
        tag = ov.get("tag") or tag
    src = x.get("source") or {}
    doc = src.get("doc") or ""
    if not doc and (x.get("derivation") or {}).get("formula"):
        doc = "derived: " + (x["derivation"]["formula"][:60])
    if not doc and x.get("note"):
        doc = x["note"][:60]
    return (val, tag, doc)


def rows_tagged(table):
    """[(cells, row_tag, row_source)] — the tag of a table row sits on the ROW, not inside its cells, so a helper
    that drops it reports every row as untagged. That bug is why this exists."""
    out = []
    rs = table.get("rows", []) if isinstance(table, dict) else (table if isinstance(table, list) else [])
    for r in rs:
        if isinstance(r, dict) and "cells" in r:
            tag = r.get("tag") or "absent"
            ovs = r.get("overrides") or []
            if ovs:
                tag = ovs[-1].get("tag") or tag
            out.append((r.get("cells") or {}, tag, (r.get("source") or {}).get("doc") or ""))
        else:
            out.append((r if isinstance(r, dict) else {}, "absent", ""))
    return out


def row_tag(table, via=None):
    """The tag of a table's rows: the one they share, else the worst of them.

    Some tables (bearings.items) carry no row-level tag at all — each FIELD is tagged instead. For those, pass
    `via` = a representative field name and the tag is taken from it, rather than reporting the table untagged."""
    rt = [t for _, t, _ in rows_tagged(table)]
    if via and rt and set(rt) == {"absent"}:
        cells = [c for c, _, _ in rows_tagged(table)]
        vt = [cell(c.get(via))[1] for c in cells if c.get(via) is not None]
        if vt:
            src = next((cell(c.get(via))[2] for c in cells if cell(c.get(via))[2]), "")
            return (vt[0] if len(set(vt)) == 1 else sorted(vt, key=lambda x: TAG_ORDER.index(x) if x in TAG_ORDER else 9)[-1]), src
    if not rt:
        return "absent", ""
    src = next((s for _, _, s in rows_tagged(table) if s), "")
    if len(set(rt)) == 1:
        return rt[0], src
    for want in ("Missing-Flagged", "Assumed", "Model", "Calculated", "Direct"):
        if want in rt:
            return want, src
    return rt[0], src


def rows_of(table):
    if isinstance(table, dict):
        return [r.get("cells", r) for r in table.get("rows", [])]
    if isinstance(table, list):
        return [r.get("cells", r) if isinstance(r, dict) else r for r in table]
    return []


def first_type(doc):
    t = (doc.get("superstructure") or {}).get("supert_types") or []
    if t:
        return t[0], "Super-T"
    t = (doc.get("superstructure") or {}).get("plank_types") or []
    return (t[0], "plank") if t else ({}, "?")


def decisions(doc):
    """[(group, decision, value, unit, tag, source)] for one description."""
    out = []

    def add(group, name, x, unit=""):
        v, tag, src = cell(x)
        out.append((group, name, v, unit, tag, src))

    D = doc.get("deck") or {}
    S = doc.get("superstructure") or {}
    T, kind = first_type(doc)

    # --- the deck the engineer chose
    add("Deck", "Slab thickness", D.get("slab_thickness"), "mm")
    add("Deck", "Surfacing thickness", D.get("surfacing_thickness"), "mm")
    add("Deck", "Deck edge, left", D.get("edge_left"), "m")
    add("Deck", "Deck edge, right", D.get("edge_right"), "m")
    add("Deck", "Carriageway, left", D.get("carriageway_left"), "m")
    add("Deck", "Carriageway, right", D.get("carriageway_right"), "m")
    add("Deck", "End gap", D.get("end_gap"), "mm")
    out.append(("Deck", "Barriers", len(D.get("barriers") or []), "count", "Model" if D.get("barriers") else "absent", "deck.barriers"))

    # --- the girder the engineer chose
    out.append(("Girder", "Member type", kind, "", "Direct", "superstructure.type"))
    out.append(("Girder", "Girder lines", len(S.get("members") or []), "count", "Direct", "superstructure.members"))
    add("Girder", "Girder depth", T.get("depth"), "mm")
    add("Girder", "Section / type mark", T.get("section"))
    add("Girder", "Top flange width", T.get("top_flange_width"), "mm")
    add("Girder", "Haunch", T.get("haunch"), "mm")
    add("Girder", "Flange gap", S.get("flange_gap"), "mm")
    add("Girder", "Edge flange setback", S.get("edge_flange_setback"), "mm")
    cgt, cgsrc = row_tag(S.get("cross_girders"))
    out.append(("Girder", "Cross girders", len(rows_of(S.get("cross_girders"))), "count", cgt,
                cgsrc or "superstructure.cross_girders"))

    # --- prestress: the decisions that size a Super-T
    sp = rows_of(T.get("strand_pattern"))
    on = [r for r in sp if (cell(r.get("on"))[0] in (True, 1, "true", None)) or r.get("on") is None]
    spt, spsrc = row_tag(T.get("strand_pattern"))
    out.append(("Prestress", "Strands in the pattern", len(sp), "count", spt, spsrc or "strand_pattern"))
    debond = [r for r in sp if cell(r.get("debond_left"))[0] or cell(r.get("debond_right"))[0]]
    out.append(("Prestress", "Strands debonded", len(debond), "count", spt, "strand_pattern debond_left / right"))
    add("Prestress", "Jacking ratio", T.get("jacking_ratio"))
    add("Prestress", "f'cp at transfer", T.get("concrete_transfer"), "MPa")
    add("Prestress", "f'c at 28 days", T.get("concrete_28d"), "MPa")
    add("Prestress", "Age at transfer", T.get("age_at_transfer"), "days")
    add("Prestress", "Age at deck cast", T.get("age_deck_cast"), "days")
    add("Prestress", "Age at erection", T.get("age_at_erection"), "days")

    # --- reinforcement
    bars = rows_of(T.get("bars"))
    bt, bsrc = row_tag(T.get("bars"))
    out.append(("Reinforcement", "Girder bar rows", len(bars), "count", bt, bsrc or "supert_types[].bars"))
    db = rows_of(T.get("deck_bars"))
    dt, dsrc = row_tag(T.get("deck_bars"))
    out.append(("Reinforcement", "Deck bar rows", len(db), "count", dt, dsrc or "supert_types[].deck_bars"))
    fi = rows_of(T.get("fitments"))
    ft, fsrc = row_tag(T.get("fitments"))
    out.append(("Reinforcement", "Fitment zones", len(fi), "count", ft, fsrc or "supert_types[].fitments"))

    # --- materials
    for r in rows_of((doc.get("materials") or {}).get("concrete")):
        el = cell(r.get("element"))[0]
        v, tag, src = cell(r.get("fc"))
        out.append(("Materials", f"Concrete f'c, {el}", v, "MPa", tag, src))
    for r in rows_of((doc.get("materials") or {}).get("strand")):
        v, tag, src = cell(r.get("fpb"))
        out.append(("Materials", f"Strand fpb, {cell(r.get('diameter'))[0]} mm", v, "MPa", tag, src))

    # --- bearings
    bi = rows_of((doc.get("bearings") or {}).get("items"))
    bit, bisrc = row_tag((doc.get("bearings") or {}).get("items"), via="type")
    out.append(("Bearings", "Bearings", len(bi), "count", bit, bisrc or "bearings.items"))
    if bi:
        for f, unit in (("type", ""), ("plan_a", "mm"), ("plan_b", "mm"), ("bearing_height", "mm"),
                        ("elastomer_thickness", "mm"), ("shear_modulus", "MPa"),
                        ("restraint_longitudinal", ""), ("restraint_transverse", "")):
            add("Bearings", f.replace("_", " ").capitalize(), bi[0].get(f), unit)

    # --- substructure
    for s in doc.get("supports") or []:
        sid = s.get("id")
        hs = rows_of(s.get("headstock"))
        if hs:
            for f, unit in (("width", "mm"), ("depth", "mm"), ("length", "m")):
                add("Substructure", f"{sid} headstock {f}", hs[0].get(f), unit)
        piles = s.get("piles") or []
        pt = cell((piles[0] or {}).get("diameter"))[1] if piles else "absent"
        out.append(("Substructure", f"{sid} pile count", len(piles), "count", pt, "supports[].piles"))
        if piles:
            for f, unit in (("diameter", "mm"), ("rl_top", "m"), ("rl_toe", "m"), ("rl_rock", "m")):
                add("Substructure", f"{sid} pile {f}", piles[0].get(f), unit)
        sl = rows_of(s.get("soil_layers"))
        st_, ssrc = row_tag(s.get("soil_layers"))
        out.append(("Substructure", f"{sid} soil layers", len(sl), "count", st_, ssrc or "supports[].soil_layers"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "docs/DESIGN_DECISION_CATALOGUE.md"))
    ap.add_argument("--json", default=os.path.join(ROOT, "docs/design_decision_catalogue.json"))
    a = ap.parse_args()

    data, missing = OrderedDict(), []
    for name, ref, path, _ in BRIDGES:
        f = os.path.join(ROOT, path)
        if not os.path.exists(f):
            missing.append(f"{name} ({path})")
            continue
        data[name] = {"ref": ref, "path": path, "rows": decisions(json.load(open(f)))}

    # roll-up: per decision, the tags seen across the bridges that have it
    roll = OrderedDict()
    for name, d in data.items():
        for group, dec, val, unit, tag, src in d["rows"]:
            k = (group, dec)
            r = roll.setdefault(k, {"tags": OrderedDict(), "unit": unit, "bridges": 0})
            r["tags"][tag] = r["tags"].get(tag, 0) + 1
            r["bridges"] += 1

    def verdict(tags):
        """Who settles this decision, judged from the tags it carries across the bridges that have it."""
        t = {k for k in tags if k != "absent"}
        if not t:
            return "Not present in any description", "nothing to say yet"
        if t <= {"Direct"}:
            return "On the drawings everywhere", "the drawings only RECORD it, so the design engine must DECIDE it"
        if t <= FROM_DRAWING:
            return "On the drawings or derived from them everywhere", "the design engine must DECIDE it"
        if t <= NOT_ON_DRAWING:
            how = "flagged as missing" if t == {"Missing-Flagged"} else ("assumed" if t == {"Assumed"} else "assumed or flagged")
            return "Never on the drawings in this set", f"{how} on every bridge: the platform must be TOLD it, whatever else changes"
        if t <= {"Model"}:
            return "A modelling choice, not a drawing value", "the platform's own idealisation, to be declared and defended"
        if t <= {"Standard-verify"}:
            return "From the standards data", "unverified until the licensed codes are checked (gate 1)"
        if t <= {"Input-user"}:
            return "Supplied by the user", "not a drawing value and not the engine's to choose"
        if t & FROM_DRAWING and t & NOT_ON_DRAWING:
            n_ok = sum(v for k, v in tags.items() if k in FROM_DRAWING)
            n_no = sum(v for k, v in tags.items() if k in NOT_ON_DRAWING)
            return "Sometimes on the drawings", (f"read on {n_ok}, assumed or missing on {n_no}: the engine needs a "
                                                 "default AND the flag that says it used one")
        return "Mixed sources", "see the per-bridge rows"

    L = ["# Design-decision catalogue (P8.1)", "",
         "Every decision the platform currently **reads** from a bridge description, for each worked example, with the",
         "tag and source it carries. Built by `tools/decision_catalogue.py` from the descriptions alone: no value here",
         "is new, and none is invented — a blank is a blank.", "",
         "Why it exists: the platform checks a design, and the goal is to produce one (`P8_DESIGN_ENGINE_PLAN.md`).",
         "A decision that is **Direct on every bridge** is one the drawings only *record* — the design engine will have",
         "to make it. A decision that is **never on the drawings** is one the platform must be told whatever it does.",
         "That split is the roll-up below, and it is the first complete answer to \"what must the platform still be told",
         "rather than work out\".", ""]
    if missing:
        L += ["**Descriptions not found in this clone:** " + ", ".join(missing), ""]
    L += ["**Not in this catalogue: SB43 (B12468)**, the prestressed-plank portal roof. Its survey and the radial",
          "code path are complete but the description is not written, because six inputs are still outstanding",
          "(MCH0 alignment, geotechnical springs, the strand query, jacking ratio and ages, design lanes, the",
          "interface shear clause). It is the only non-Super-T bridge in the set, so the catalogue is Super-T-only",
          "until it arrives — a real limit on how far anything learned here generalises.", ""]
    L += [f"Bridges in this catalogue: **{len(data)}** span descriptions across "
          f"**{len({d['ref'] for d in data.values()})}** bridges. Decisions tracked: **{len(roll)}**.", "",
          "## 1. Roll-up — who decides what", "",
          "| Group | Decision | Tags across the bridges | Reading |", "|---|---|---|---|"]
    for (group, dec), r in roll.items():
        tags = ", ".join(f"{k} ×{v}" for k, v in sorted(r["tags"].items(), key=lambda kv: TAG_ORDER.index(kv[0]) if kv[0] in TAG_ORDER else 9))
        v, why = verdict(r["tags"])
        L.append(f"| {group} | {dec} | {tags} | **{v}** — {why} |")

    L += ["", "## 2. Per bridge", ""]
    for name, d in data.items():
        L += [f"### {name} ({d['ref']}) — `{d['path']}`", "",
              "| Group | Decision | Value | Unit | Tag | Source |", "|---|---|---|---|---|---|"]
        for group, dec, val, unit, tag, src in d["rows"]:
            sval = "" if val is None else (f"{val:,.3f}".rstrip("0").rstrip(".") if isinstance(val, float) else str(val))
            L.append(f"| {group} | {dec} | {sval} | {unit} | {tag} | {src} |")
        L.append("")

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w").write("\n".join(L) + "\n")
    json.dump({"bridges": {k: v for k, v in data.items()},
               "rollup": [{"group": g, "decision": d, "tags": r["tags"], "bridges": r["bridges"],
                           "verdict": verdict(r["tags"])[0]} for (g, d), r in roll.items()]},
              open(a.json, "w"), indent=1, default=str)
    print(f"{len(data)} descriptions, {len(roll)} decisions -> {a.out} and {a.json}")
    for v in sorted({verdict(r["tags"])[0] for r in roll.values()}):
        n = sum(1 for r in roll.values() if verdict(r["tags"])[0] == v)
        print(f"   {n:3d}  {v}")


if __name__ == "__main__":
    main()
