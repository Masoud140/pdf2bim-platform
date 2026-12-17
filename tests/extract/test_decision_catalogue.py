#!/usr/bin/env python3
"""P8.1 decision catalogue: it must report what the descriptions hold, and nothing else.

The catalogue is the input to the design engine's constraint model, so a silent extraction bug there would
propagate into every later stage. Two bugs were found while building it and both are pinned here: a table's tag
sits on the ROW, not inside its cells, and `bearings.items` carries no row tag at all (each field is tagged), so a
helper that reads only one level reports real data as absent."""
import json, os, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "tools"))
from decision_catalogue import BRIDGES, decisions, cell, rows_tagged, row_tag   # noqa: E402

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


docs = {}
for name, ref, path, _ in BRIDGES:
    f = os.path.join(R, path)
    if os.path.exists(f):
        docs[name] = json.load(open(f))
t("every description listed in the catalogue exists in this clone", len(docs) == len(BRIDGES),
  f"{len(docs)} of {len(BRIDGES)}")

rows = {n: decisions(d) for n, d in docs.items()}
t("every bridge yields decisions", all(len(v) > 40 for v in rows.values()),
  f"{min(len(v) for v in rows.values())} to {max(len(v) for v in rows.values())} rows")

# ---------------------------------------------------------------- row-level tags are read (bug 1)
sb01 = docs["SB01"]
T = sb01["superstructure"]["supert_types"][0]
tg, src = row_tag(T.get("bars"))
tags_seen = {x for _, x, _ in rows_tagged(T.get("bars"))}
t("a table's ROW tag is read, not the cells' (SB01 girder bars cite DRG-0654 and carry real tags, not 'absent')",
  "absent" not in tags_seen and "0654" in src, f"tags {sorted(tags_seen)}, source {src!r}")
t("a mixed table reports its WEAKEST tag, not its best — SB01's bars are Direct (G3/G4/G5, DRG-0654) plus Model "
  "rows from the engineer's table (ADR-088), so the summary must say Model",
  tags_seen == {"Direct", "Model"} and tg == "Model", f"tags {sorted(tags_seen)} -> {tg}")
by = {(g, d): (v, tag) for g, d, v, u, tag, s in rows["SB01"]}
t("SB01 girder bar rows are reported as present (13 rows), which the earlier version wrongly read as absent",
  by[("Reinforcement", "Girder bar rows")][0] == 13,
  f"{by[('Reinforcement', 'Girder bar rows')]}")

# ---------------------------------------------------------------- field-level tags are read (bug 2)
tg2, _ = row_tag((sb01.get("bearings") or {}).get("items"), via="type")
t("bearings.items carries no row tag, so the field's tag is used instead",
  tg2 == "Direct", f"tag {tg2}")
t("bearings are not reported as absent on any bridge",
  all(dict(((g, d), tag) for g, d, v, u, tag, s in r)[("Bearings", "Bearings")] != "absent" for r in rows.values()))

# ---------------------------------------------------------------- the override is what the Reader would use
age = T.get("age_at_transfer")
v, tag, _ = cell(age)
t("a Missing-Flagged field with a D-1 override reports the override's value and tag, as the Reader would",
  v == 1 and tag == "Assumed", f"value {v}, tag {tag}")

# ---------------------------------------------------------------- nothing invented
t("no decision reports a value where the description holds none",
  all(not (tag == "absent" and val not in (None, 0, "", "?")) for r in rows.values() for g, d, val, u, tag, s in r))

# ---------------------------------------------------------------- the roll-up's facts
sb02 = dict(((g, d), (v, tag)) for g, d, v, u, tag, s in rows["SB02"])
t("SB02 still has no girder bars — the open item that needs drawing 0655",
  sb02[("Reinforcement", "Girder bar rows")][0] in (0, None) or sb02[("Reinforcement", "Girder bar rows")][1] == "absent",
  f"{sb02[('Reinforcement', 'Girder bar rows')]}")
t("the ages are assumed or flagged on every bridge (never on the drawings)",
  all(dict(((g, d), tag) for g, d, v, u, tag, s in r)[("Prestress", "Age at transfer")] in ("Assumed", "Missing-Flagged")
      for r in rows.values()))
t("girder depth is Direct on every bridge (a decision the drawings only record)",
  all(dict(((g, d), tag) for g, d, v, u, tag, s in r)[("Girder", "Girder depth")] == "Direct" for r in rows.values()))

# ---------------------------------------------------------------- the written catalogue matches a fresh run
md = os.path.join(R, "docs/DESIGN_DECISION_CATALOGUE.md")
js = os.path.join(R, "docs/design_decision_catalogue.json")
t("the catalogue has been written out", os.path.exists(md) and os.path.exists(js))
if os.path.exists(js):
    j = json.load(open(js))
    t("the written catalogue covers the same bridges as a fresh run", set(j["bridges"]) == set(rows),
      f"{len(j['bridges'])} bridges")
    t("the written roll-up states a verdict for every decision",
      all(x.get("verdict") for x in j["rollup"]), f"{len(j['rollup'])} decisions")

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
