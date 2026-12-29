#!/usr/bin/env python3
"""T30 — P9.2 the Auditor against the records AS THE DEFECTS WERE ACTUALLY WRITTEN (ADR-122).

`tests/agents/test_auditor.py` runs the auditor over the comparison reports **as they stand today** and that is
the half of the acceptance test that cannot fail: today's reports were written after ADR-092 and ADR-094 were
understood, so their wording already carries the scope language the auditor reads. The acceptance test says
*re-derives ADR-092 and ADR-094 from the record without being told the answer*, and the only form of it that can
fail is the **seeded** one — the record as it read when the defect was live.

**No code is seeded and no scratch branch is needed: the defective records are in git.** The fixtures below are
the committed reports at the commits named, quoted verbatim, so the fixture is the project's own history rather
than anything invented for the test:

  * `337523d` — `projects/B12453/model/COMPARISON_REPORT.md` as written 2026-11-04, the record ADR-092 was
    later raised against. Its preamble states *"report values are the critical element over the three bridges
    unless marked per abutment"*.
  * `662861d` — `projects/B12460/model/COMPARISON_REPORT.md` as first written, the record carrying ADR-094's
    per-pile-against-shared pier rows and ADR-100's toe reading.

**What the seeded run found on 2026-12-30, before the fixes this file pins (ADR-122).** Both defects were
missed, and in each case for a reason of WORDING rather than of engineering:

  1. **`as above` (3 rows missed).** On `662861d` the three pier pile **SLS** rows were flagged and their **ULS**
     twins were silent — the same comparison, the same drawing value, the same table — because the ULS rows'
     note abbreviated to the two words `as above`. The auditor reads rows one at a time, so a note that defers
     to the row above carried no scope language at all.
  2. **A preamble clause that names no subject (ADR-092's whole record missed).** `_preamble_population` applied
     a clause only to rows whose own subject the clause named. SB02's clause names none — it says *"report
     values"* — so it reached no row, and **0 of 13 rows on the record ADR-092 was raised against carried a
     flag**. SB01's report states the same thing about the same three bridges and names its subjects (*"Report
     girder / bearing values are …"*), which is the only reason SB01 flagged and SB02 did not.

Both are fixed in `pdf2bim/agents/auditor.py` and pinned below. The fixes are to the READING of the record, not
to any threshold: a deferring note is resolved against the row above, and a clause that names no subject is read
as the blanket statement it is. Neither invents a number and neither relaxes anything.

**The control is the half that makes this mean something** — the fixes must not turn the auditor into something
that flags everything, which is this role's characteristic failure mode. Pinned below: a deferring note after a
CLEAN row still raises nothing, a clause that names a subject stays scoped to that subject, and an exception the
row satisfies still cancels its flag.
"""
import os
import subprocess
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R)

from pdf2bim.agents import auditor as A

res = []


def t(name, ok, info=""):
    res.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""))


def at(commit, path):
    """The committed report exactly as it read at that commit. The fixture is the project's own history."""
    p = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=R, capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else ""


def rows_of(text, tmp):
    open(tmp, "w").write(text)
    return A.parse_report(tmp)


TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_seeded_fixture.md")

# ---------------------------------------------------------------------------------------------------------
# Fixture 1 — ADR-092, SB02 as written (337523d): the wrong critical member, the POPULATION class
# ---------------------------------------------------------------------------------------------------------
SB02 = at("337523d", "projects/B12453/model/COMPARISON_REPORT.md")
t("fixture 1 is the committed SB02 record at 337523d", bool(SB02) and "RPT-000001" in SB02,
  f"{len(SB02.splitlines())} lines")
t("and its preamble carries the subject-less clause the defect turned on",
  "report values are the critical element over the three bridges" in SB02)

sb02 = rows_of(SB02, TMP)
t("fixture 1 parses into its comparison rows", len(sb02) == 13, f"{len(sb02)} rows")

sb02f = {r.item: A.audit_row(r) for r in sb02}
pop = [i for i, f in sb02f.items() if any(x.kind == "population" for x in f)]
t("ADR-092 IS re-derived from the record as it was written — the girder rows flag population",
  len([i for i in pop if "Girder" in i]) == 4, f"{sorted(i for i in pop if 'Girder' in i)}")
t("and so do the bearing rows, which the same clause covers",
  len([i for i in pop if "Bearing" in i]) == 2)
t("every population flag quotes the record text that produced it",
  all(x.evidence and "three bridges" in x.evidence
      for f in sb02f.values() for x in f if x.kind == "population"))

# The control for fixture 1: the exception in that same clause must still cancel the rows it covers.
t("CONTROL — the rows the clause's own exception covers are NOT flagged (per abutment)",
  not [i for i in pop if "abutment" in i.lower()],
  f"{len([i for i in sb02f if 'abutment' in i.lower()])} such rows, none flagged")

# ---------------------------------------------------------------------------------------------------------
# Fixture 2 — ADR-094, SB41 EB as written (662861d): per-pile against shared, the AGGREGATION class
# ---------------------------------------------------------------------------------------------------------
SB41 = at("662861d", "projects/B12460/model/COMPARISON_REPORT.md")
t("fixture 2 is the committed SB41 EB record at 662861d", bool(SB41) and "Pier 1 pile" in SB41,
  f"{len(SB41.splitlines())} lines")
t("and it carries the `as above` notes the second defect turned on", "| as above |" in SB41)

sb41 = rows_of(SB41, TMP)
agg = [r.item for r in sb41 if any(x.kind == "aggregation" for x in A.audit_row(r))]
t("ADR-094 IS re-derived — every pier pile row flags aggregation, SLS and ULS alike",
  len([i for i in agg if "Pier" in i]) == 6, f"{len(agg)} pier rows flagged")
t("specifically, the ULS twins are no longer silent (defect 1 of this run)",
  all(any(x.kind == "aggregation" for x in A.audit_row(r))
      for r in sb41 if "Pier" in r.item and "ULS" in r.item))

# ---------------------------------------------------------------------------------------------------------
# The deferral rule itself, both directions. A rule that made every `as above` row flag would be worthless.
# ---------------------------------------------------------------------------------------------------------
t("a pure deferral is recognised", all(A._defers(s) for s in
                                       ("as above", "As above", "  as above.  ", "ditto", "same as above")))
t("and a note that defers AND adds its own text is read as written, not resolved",
  not any(A._defers(s) for s in ("as above, but the wall is in", "as above; see ADR-094", "", "re-issued")))

CLEAN = ("| Item | Report | Source | Platform | Where | Difference | Note |\n"
         "|---|---|---|---|---|---|---|\n"
         "| Girder ULS M* 41A-S3-04 (kNm) | 9,023 | report table 4-31 | 10,304 | 41A-S3-04 ULS-B | +14.2 % | "
         "same girder, same combination |\n"
         "| Girder ULS V* 41A-S3-04 (kN) | 2,122 | report table 4-31 | 2,180 | 41A-S3-04 | +2.7 % | as above |\n")
clean = rows_of(CLEAN, TMP)
t("CONTROL — `as above` after a CLEAN row inherits a clean scope and raises nothing",
  not A.audit_row(clean[1]), f"{[f.kind for f in A.audit_row(clean[1])]}")

# ---------------------------------------------------------------------------------------------------------
# The preamble rule, both directions. The scoping that stops it flagging every row must survive.
# ---------------------------------------------------------------------------------------------------------
NAMED = ("Report girder / bearing values are the critical element over the three bridges; "
         "pile values are SB01 per abutment (0201).")
t("CONTROL — a clause that NAMES its subject stays scoped to it: the pile row does not flag on the girder clause",
  not [f for f in A.audit_row(A.Row(item="Pile SLS N max, abutment A (kN)", reference="4,686",
                                    source="0201 table 1", platform="3,089", where="A-08",
                                    difference="-34.1 %", note="", preamble=NAMED))
       if f.kind == "population"])
t("and the girder row on that same preamble does flag",
  [f for f in A.audit_row(A.Row(item="Girder ULS sagging M* (kNm)", reference="15,924",
                                source="report table 4-6", platform="15,588", where="G01-01",
                                difference="-2.1 %", note="", preamble=NAMED))
   if f.kind == "population"])
t("a subject-less clause reaches a row of ANY subject — the blanket statement it is",
  all([f for f in A.audit_row(A.Row(item=item, reference="1", source="report table 4-6", platform="1",
                                    where="X", difference="0 %", note="",
                                    preamble="report values are the critical element over the three bridges."))
       if f.kind == "population"]
      for item in ("Girder ULS M* (kNm)", "Bearing SLS N max (kN)", "Sill ULS My (kNm)")))

# ---------------------------------------------------------------------------------------------------------
# The standing constraint on this role: it states no engineering number of its own.
# ---------------------------------------------------------------------------------------------------------
import re  # noqa: E402

says = [x.says for f in list(sb02f.values()) + [A.audit_row(r) for r in sb41] for x in f]
t("no flag states a number of the auditor's own",
  not [s for s in says if re.search(r"\d[\d,]*\.?\d*\s*(kN|kNm|MPa|mm|%)", s)],
  f"{len(says)} flag statements checked")

if os.path.exists(TMP):
    os.remove(TMP)

print(f"\n{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
