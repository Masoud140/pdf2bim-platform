#!/usr/bin/env python3
"""T26 — `tools/edge_flange_sensitivity.py`: the setback band, and the two things it must never do.

`superstructure.edge_flange_setback` is Missing-Flagged on every benchmarked bridge and each description carries
a proposed, AI-authored, unapproved D-1 override of 40 mm (tag Assumed). The geometry cannot be built without it
at all, so every benchmarked run used it — which matters because four of the six benchmarked girder capacity rows
are the edge girder of their bridge.

Pinned here, at unit level, with no bridge built:

  1. **The description on disk is never touched.** The tool varies the proposal in a deep copy; the original
     record must be byte-identical afterwards, and the copy must not share structure with it.
  2. **It refuses where there is nothing to vary.** A description whose setback is Direct, or that carries no
     proposed override, gets a refusal rather than a band over a value somebody measured.
  3. The varied value is the PROPOSED override's, not the record's: a band that silently varied the record would
     report a band around `None`.
"""
import copy
import json
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))

from edge_flange_sensitivity import with_setback

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def doc_with(proposed=40.0, tag="Missing-Flagged", value=None):
    rec = {"tag": tag, "unit": "mm", "value": value, "current": "original",
           "original": {"value": value, "unit": "mm", "tag": tag}}
    if proposed is not None:
        rec["overrides"] = [{"id": "OV-1", "value": proposed, "tag": "Assumed", "decision": "D-1",
                             "author": "AI", "approval": {"status": "proposed"},
                             "reason": "edge flange tip to deck edge not dimensioned"}]
    return {"superstructure": {"edge_flange_setback": rec}}


d = doc_with()
before = copy.deepcopy(d)
out = with_setback(d, 100.0)
t("the varied copy carries the new setback on the PROPOSED override",
  out["superstructure"]["edge_flange_setback"]["overrides"][0]["value"] == 100.0)
t("THE DESCRIPTION ON DISK IS UNTOUCHED — the original record is unchanged afterwards",
  d == before, "mutated" if d != before else "identical")
t("and the copy shares no structure with it, so a later edit cannot reach back",
  out["superstructure"]["edge_flange_setback"] is not d["superstructure"]["edge_flange_setback"])
t("the record's own value is left alone: only the proposal is varied, never the Missing-Flagged record",
  out["superstructure"]["edge_flange_setback"].get("value") is None)

# It must refuse where there is nothing to vary.
try:
    with_setback(doc_with(proposed=None), 100.0)
    t("a description with no proposed override is REFUSED, not given a band over nothing", False, "returned")
except SystemExit as exc:
    t("a description with no proposed override is REFUSED, not given a band over nothing", True)
    t("and the refusal says to check whether the value is Direct, where this tool does not apply",
      "Direct" in str(exc))
try:
    with_setback({"superstructure": {}}, 40.0)
    t("a description with no setback record at all is refused", False, "returned")
except SystemExit:
    t("a description with no setback record at all is refused", True)

# An APPROVED override is not a proposal and must not be varied either: that would be varying a decided value.
approved = doc_with()
approved["superstructure"]["edge_flange_setback"]["overrides"][0]["approval"] = {"status": "approved"}
try:
    with_setback(approved, 100.0)
    t("an APPROVED override is not varied — a decided value is not an assumption", False, "returned")
except SystemExit:
    t("an APPROVED override is not varied — a decided value is not an assumption", True)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
