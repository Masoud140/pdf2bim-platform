# Like-for-like audit — B12452 (2026-12-28)

**5 of 11 comparison rows carry an OPEN scope mismatch**.  (population 5)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Girder ULS sagging moment M* (kNm)

- recorded, benchmark: **15,924** (report table 4-6)
- recorded, platform: **15,588** at G01-01 ULS-B-0156, difference -2.1 %
- row: `COMPARISON_REPORT.md` line 7

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges'

## Girder SLS moment (kNm)

- recorded, benchmark: **10,528** (report table 4-4)
- recorded, platform: **10,183** at G01-01 SLS-S-0073, difference -3.3 %
- row: `COMPARISON_REPORT.md` line 8

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges'

## Girder ULS shear V* (kN)

- recorded, benchmark: **2,157** (report table 4-6 ('equivalent shear', incl. torsion))
- recorded, platform: **2,282** at G01-01, difference +5.8 %
- row: `COMPARISON_REPORT.md` line 9

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges'

## Girder ULS capacity φMu at midspan (kNm)

- recorded, benchmark: **17,057** (report table 4-6)
- recorded, platform: **14,486** at G01-02, difference -15.1 %
- row: `COMPARISON_REPORT.md` line 10

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges'

## Bearing SLS N max (kN)

- recorded, benchmark: **2,015** (report table 4-10)
- recorded, platform: **1,873** at A01-01, difference -7.1 %
- row: `COMPARISON_REPORT.md` line 11

**POPULATION** — the record states this benchmark is the critical value over a SET of bridges while the platform side is one run. The report's critical element may sit on a bridge this run does not contain, so a difference here can be scope and not accuracy

> record: '…lues are the critical element over the three bridges'

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- Pile SLS N max, abutment A1 (kN) — benchmark 3,491 (drawing 0201 table 1 (report 5-5: 3573 / 3515)), platform 2,617 at A01-11 SLS-S-0073
- Pile ULS N max, abutment A1 (kN) — benchmark 4,210 (drawing 0201 table 1 / report 5-5), platform 4,004 at A01-11 ULS-B-0138
- Pile ULS moment, abutment A1 (kNm) — benchmark 1,771 (drawing 0201 table 1), platform 980 at A01-10
- Pile SLS N max, abutment B1 (kN) — benchmark 2,791 (drawing 0201 table 1 (report 5-5: 3573 / 3515)), platform 2,637 at B01-11 SLS-S-0067
- Pile ULS N max, abutment B1 (kN) — benchmark 4,210 (drawing 0201 table 1 / report 5-5), platform 4,032 at B01-11 ULS-B-0090
- Pile ULS moment, abutment B1 (kNm) — benchmark 1,765 (drawing 0201 table 1), platform 988 at B01-11

