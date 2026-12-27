# Like-for-like audit — B12453 (2026-12-28)

**7 of 16 comparison rows are not like for like on the record's own wording.**  (population 7)

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Girder ULS sagging moment M* (kNm)

- recorded, benchmark: **15,924** (report table 4-6 (critical over SB01/SB02/SB03))
- recorded, platform: **14,281** at G02-01 ULS-B-0318, difference -10.3 %
- row: `COMPARISON_REPORT.md` line 7

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: "…value is the critical element over the three bridges and SB01's G01-01 is the set's critical girder (15,588, -2.…"

## Pile SLS N max, abutment A2 (kN)

- recorded, benchmark: **2,713** (drawing 0201 table 1 (report 5-5: 3281))
- recorded, platform: **2,335** at A-01 SLS-S-0089, difference -13.9 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,738 kN at the toe, 403 kN higher, which is the shaft's own weight
- row: `COMPARISON_REPORT.md` line 13

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Pile ULS N max, abutment A2 (kN)

- recorded, benchmark: **3,524** (drawing 0201 table 1 / report 5-5)
- recorded, platform: **3,332** at A-01 ULS-B-0106, difference -5.5 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,816 kN at the toe, 484 kN higher, which is the shaft's own weight of 307 kN at the permanent-load factor (x1.577; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry)
- row: `COMPARISON_REPORT.md` line 14

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Pile ULS moment, abutment A2 (kNm)

- recorded, benchmark: **2,049** (drawing 0201 table 1 (report 4-15: 2053))
- recorded, platform: **967** at A-03, difference -52.8 %
- row: `COMPARISON_REPORT.md` line 15

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Pile SLS N max, abutment B2 (kN)

- recorded, benchmark: **2,885** (drawing 0201 table 1 (report 5-5: 3281))
- recorded, platform: **2,357** at B-03 SLS-S-0088, difference -18.3 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,812 kN at the toe, 455 kN higher, which is the shaft's own weight
- row: `COMPARISON_REPORT.md` line 16

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Pile ULS N max, abutment B2 (kN)

- recorded, benchmark: **3,524** (drawing 0201 table 1 / report 5-5)
- recorded, platform: **3,342** at B-03 ULS-B-0159, difference -5.2 % — re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), which is the location drawing 0201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,889 kN at the toe, 547 kN higher, which is the shaft's own weight of 425 kN at the permanent-load factor (x1.288; AS 5100.2 gives 1.2 for concrete self weight where it reduces safety, and that factor is a code-extracted-unverified standards entry)
- row: `COMPARISON_REPORT.md` line 17

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Pile ULS moment, abutment B2 (kNm)

- recorded, benchmark: **2,031** (drawing 0201 table 1 (report 4-15: 2053))
- recorded, platform: **997** at B-01, difference -50.9 %
- row: `COMPARISON_REPORT.md` line 18

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges unless marked per abutment'

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- Girder SLS moment (kNm) — benchmark 10,528 (report table 4-4), platform 10,217 at G02-01 SLS-S-0091
- Girder ULS shear V* (kN) — benchmark 2,157 (report table 4-6 ('equivalent shear', incl. torsion)), platform 2,006 at G02-01
- Girder ULS capacity φMu at midspan (kNm) — benchmark 17,057 (report table 4-6), platform 14,002 at G02-02
- Bearing SLS N max (kN) — benchmark 2,015 (report table 4-10), platform 1,866 at A-01
- Bearing SLS N min (kN) — benchmark 946 (report table 4-10), platform 482 at A-04
- Pile SLS moment (kNm) — benchmark 952 (report table 4-14 (with N 2358)), platform 673 at B-02
- Bridge — benchmark Girders (Critical girder), platform M* (kNm) at Spread across the bridge
- SB01 (B12452) — benchmark 14 (G01-01), platform 15,588 at +17.3 % (G01-09 13,289 to G01-01)
- SB02 (B12453) — benchmark 4 (G02-01), platform 14,281 at +3.1 %

