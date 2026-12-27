# Like-for-like audit — B12453 (2026-12-28)

**0 of 16 comparison rows carry an OPEN scope mismatch**, and 1 carry one the record itself resolves.  (population 1)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Girder ULS sagging moment M* (kNm)  — resolved in the record

- recorded, benchmark: **15,924** (report table 4-6 (critical over SB01/SB02/SB03))
- recorded, platform: **14,281** at G02-01 ULS-B-0318, difference -10.3 %
- row: `COMPARISON_REPORT.md` line 7

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: "…value is the critical element over the three bridges and SB01's G01-01 is the set's critical girder (15,588, -2.…"

**Resolved in the record:** the row's own note states *not a gap — ADR-092*. The mismatch is real; what is recorded is what was done about it.

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- Girder SLS moment (kNm) — benchmark 10,528 (report table 4-4), platform 10,217 at G02-01 SLS-S-0091
- Girder ULS shear V* (kN) — benchmark 2,157 (report table 4-6 ('equivalent shear', incl. torsion)), platform 2,006 at G02-01
- Girder ULS capacity φMu at midspan (kNm) — benchmark 17,057 (report table 4-6), platform 14,002 at G02-02
- Bearing SLS N max (kN) — benchmark 2,015 (report table 4-10), platform 1,866 at A-01
- Bearing SLS N min (kN) — benchmark 946 (report table 4-10), platform 482 at A-04
- Pile SLS N max, abutment A2 (kN) — benchmark 2,713 (drawing 0201 table 1 (report 5-5: 3281)), platform 2,335 at A-01 SLS-S-0089
- Pile ULS N max, abutment A2 (kN) — benchmark 3,524 (drawing 0201 table 1 / report 5-5), platform 3,332 at A-01 ULS-B-0106
- Pile ULS moment, abutment A2 (kNm) — benchmark 2,049 (drawing 0201 table 1 (report 4-15: 2053)), platform 967 at A-03
- Pile SLS N max, abutment B2 (kN) — benchmark 2,885 (drawing 0201 table 1 (report 5-5: 3281)), platform 2,357 at B-03 SLS-S-0088
- Pile ULS N max, abutment B2 (kN) — benchmark 3,524 (drawing 0201 table 1 / report 5-5), platform 3,342 at B-03 ULS-B-0159
- Pile ULS moment, abutment B2 (kNm) — benchmark 2,031 (drawing 0201 table 1 (report 4-15: 2053)), platform 997 at B-01
- Pile SLS moment (kNm) — benchmark 952 (report table 4-14 (with N 2358)), platform 673 at B-02
- Bridge — benchmark Girders (Critical girder), platform M* (kNm) at Spread across the bridge
- SB01 (B12452) — benchmark 14 (G01-01), platform 15,588 at +17.3 % (G01-09 13,289 to G01-01)
- SB02 (B12453) — benchmark 4 (G02-01), platform 14,281 at +3.1 %

