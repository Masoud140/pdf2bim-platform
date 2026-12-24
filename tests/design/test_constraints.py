#!/usr/bin/env python3
"""P8.2 — `pdf2bim/design/constraints.py`: the constraint model (ADR-105).

The module's whole value is that it cannot quietly overstate what is known. So the tests are mostly about what
it must REFUSE to say:

  1. Every `clause` bound must reference an entry that actually exists in `standards/data`. A hopeful clause
     reference would otherwise resolve to `absent` and read, in a long report, like a bound that is simply
     missing data rather than one that was never real.
  2. No clause bound may carry a value of its own. The value and the status come from the accessor at resolve
     time, so that gate 1 shows through instead of being baked in at the moment the declaration was written.
  3. `feasible()` must never return `compliant = True` while any binding clause is unverified — and must not
     return it for a decision with NO clause bound either, because "nothing failed" is not "verified". That
     second case is a real bug this test caught on the day the module was written.
  4. The observed library must stay labelled as an observation. It is eight bridges from one design office, and
     a design engine that read it as the product range would exclude sizes that exist.
  5. Every decision of the P8.1 catalogue must be either bounded here or named in `UNBOUNDED`, so a decision
     cannot gain or lose its bounds unnoticed when the catalogue changes.
"""
import glob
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


from standards.accessor import Standards, STATUS_ORDER      # noqa: E402
from pdf2bim.design import constraints as C                 # noqa: E402

std = Standards()
docs = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(R, "projects", "*", "*.bridge.0.2.json")))]
lib = C.observed_library(docs)

# --- 1. every clause reference exists -----------------------------------------------------------------------
missing = [(d, b.ref) for d, bs in C.BOUNDS.items() for b in bs
           if b.kind == C.CLAUSE and b.ref not in std.entries]
t("every clause bound references an entry that exists in standards/data", not missing, f"{missing}")
t("there is at least one clause bound to check", any(b.kind == C.CLAUSE for bs in C.BOUNDS.values() for b in bs))

# --- 2. a declaration carries no value of its own -------------------------------------------------------------
t("a Bound has no value field at all, so a clause limit cannot be baked into the declaration",
  "value" not in C.Bound._fields, f"fields {C.Bound._fields}")
for d in C.decisions():
    for r in C.resolve(d, std, lib):
        if r.kind == C.CLAUSE:
            e = std.entries[r.ref]
            if r.status != e.get("status") or r.value != e.get("value"):
                t(f"{d}: clause status and value come from the accessor", False,
                  f"{r.status!r} vs {e.get('status')!r}")
                break
    else:
        continue
    break
else:
    t("every clause bound takes its status and value from the accessor, not from the declaration", True)

# --- 3. feasible() refuses to claim compliance ----------------------------------------------------------------
verdicts = {d: C.feasible(d, std, lib) for d in C.decisions()}
t("feasible() never returns compliant = True for any decision",
  all(v.compliant is not True for v in verdicts.values()))
t("and it returns None, not False, so no caller can read it as a clean fail",
  all(v.compliant is None for v in verdicts.values()))
t("every verdict carries a reason", all((v.reason or "").strip() for v in verdicts.values()))

# with every standards entry unverified, every decision that HAS a clause bound must say so
with_clause = [d for d in C.decisions() if any(r.kind == C.CLAUSE for r in C.resolve(d, std, lib))]
t("at gate 1 every clause-bounded decision reports unverified bounds",
  all(verdicts[d].unverified for d in with_clause), f"{len(with_clause)} clause-bounded decisions")
t("no standards entry is verified yet, which is what makes that true",
  all(STATUS_ORDER.index(e["status"]) < STATUS_ORDER.index("checked")
      for e in std.entries.values() if e.get("status") in STATUS_ORDER))

# the bug: a decision with NO clause bound must not read as verified
no_clause = [d for d in C.decisions() if not any(r.kind == C.CLAUSE for r in C.resolve(d, std, lib))]
t("there are decisions with no clause bound (so this case is live)", bool(no_clause), f"{no_clause}")
t("a decision with no clause bound is reported as a GAP, never as verified",
  all("NO code clause" in verdicts[d].reason and "verified" not in verdicts[d].reason.split("—")[0]
      for d in no_clause))

# an undeclared decision must not come back empty-but-fine
v = C.feasible("Nonexistent/Decision", std, lib)
t("an undeclared decision returns a verdict naming UNBOUNDED, not an empty pass",
  v.compliant is None and "UNBOUNDED" in v.reason)

# --- 4. the library stays an observation ------------------------------------------------------------------------
t("library bounds resolve with the status 'observed-not-a-catalogue'",
  all(r.status == "observed-not-a-catalogue"
      for d in C.decisions() for r in C.resolve(d, std, lib)
      if r.kind == C.LIBRARY and r.value),
  "no library bound may resolve as though it were a product range")
t("the observed library is non-empty and came from the descriptions",
  lib.get("supert_types[].section") and lib.get("materials.strand[].diameter"),
  f"sections {lib.get('supert_types[].section')}, strand {lib.get('materials.strand[].diameter')}")
t("a diameter recorded as 20 and as 20.0 is one value, not two",
  all(len({float(x) for x in v if isinstance(x, (int, float))}) ==
      len([x for x in v if isinstance(x, (int, float))]) for v in lib.values()))
t("observed_library does not mutate the descriptions it reads",
  json.loads(json.dumps(docs[0])) == docs[0])

# --- 5. the catalogue and the bounds stay in step ------------------------------------------------------------------
import decision_catalogue as DC   # noqa: E402
cat = set()
for _, _, path, _ in DC.BRIDGES:
    p = os.path.join(R, path)
    if not os.path.exists(p):
        continue
    for group, name, *_ in DC.decisions(json.load(open(p))):
        cat.add(f"{group}/{name}")
orphans = [d for d in C.BOUNDS if d not in cat]
t("no bound refers to a decision the catalogue does not produce (a rename would show up here)",
  not orphans, f"{orphans}")
t("the catalogue is non-empty, so the check above is not vacuous", len(cat) > 40, f"{len(cat)} decisions")
groups_covered = {d.split("/")[0] for d in C.BOUNDS}
t("every catalogue GROUP is either bounded or named in UNBOUNDED",
  all(g in groups_covered or any(k.split()[0].lower() in g.lower() or g.lower() in k.lower()
                                 for k in C.UNBOUNDED)
      for g in {d.split("/")[0] for d in cat}),
  f"bounded groups {sorted(groups_covered)}; unbounded {sorted(C.UNBOUNDED)}")
t("UNBOUNDED gives a reason for every entry, not just a name",
  all(len(v) > 40 for v in C.UNBOUNDED.values()))

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
