# Like-for-like audit — B12459 (2026-12-28)

**1 of 16 comparison rows carry an OPEN scope mismatch**, and 6 carry one the record itself resolves.  (location 6, member 1)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Girder ULS sagging M*, largest of the bridge (kNm)

- recorded, benchmark: **17,320** (report table 4-27 (41B-S1-09))
- recorded, platform: **17,960** at 41B-S1-01 ULS-B-0138, difference +3.7 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 7

**MEMBER** — the benchmark is stated for 41B-S1-09 and the platform row is 41B-S1-01 — a different member, so the two sides are not the same quantity on the same element

> record: Source: 'report table 4-27 (41B-S1-09)' | Where: '41B-S1-01 ULS-B-0138'

## Pile SLS N max, A-05/A-06/A-07/A-08 (kN)  — resolved in the record

- recorded, benchmark: **4,686** (0201 table 1)
- recorded, platform: **2,840** at A-08 SLS-S-0022, difference -39.4 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 15

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,134 kN at the toe, 294 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,134 kN at the toe, 294…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, A-05/A-06/A-07/A-08 (kN)  — resolved in the record

- recorded, benchmark: **6,606** (0201 table 1)
- recorded, platform: **4,166** at A-08 ULS-B-0102, difference -36.9 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 16

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,519 kN at the toe, 353 kN higher, which is the shaft's own weight of 294 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,519 kN at the toe, 353…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, A-09/A-10 (kN)  — resolved in the record

- recorded, benchmark: **3,702** (0201 table 1)
- recorded, platform: **2,624** at A-09 SLS-S-0373, difference -29.1 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 17

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 2,946 kN at the toe, 322 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,946 kN at the toe, 322…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, A-09/A-10 (kN)  — resolved in the record

- recorded, benchmark: **4,931** (0201 table 1)
- recorded, platform: **3,879** at A-09 ULS-B-0102, difference -21.3 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 18

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,265 kN at the toe, 386 kN higher, which is the shaft's own weight of 321 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,265 kN at the toe, 386…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, B-05/B-06/B-07/B-08 (kN)  — resolved in the record

- recorded, benchmark: **5,189** (0201 table 1)
- recorded, platform: **3,550** at B-08 SLS-S-0019, difference -31.6 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 19

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,884 kN at the toe, 334 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,884 kN at the toe, 334…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, B-05/B-06/B-07/B-08 (kN)  — resolved in the record

- recorded, benchmark: **7,840** (0201 table 1)
- recorded, platform: **5,450** at B-05 ULS-B-0156, difference -30.5 %
- row: `COMPARISON_REPORT_CONTINUOUS.md` line 20

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 5,851 kN at the toe, 401 kN higher, which is the shaft's own weight of 334 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 5,851 kN at the toe, 401…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- 41B-S1-09 ULS M* sagging (kNm) — benchmark 17,320 (report table 4-27), platform 14,203 at ULS-B-0102
- 41B-S1-09 ULS M* hogging (kNm) — benchmark 14,521 (report table 4-27 (φMu 14,698)), platform 12,984 at ULS-B-0108, ch 694.73
- 41B-S1-09 φMu hogging over the pier (kNm) — benchmark 14,698 (report table 4-27), platform 15,046 at x = 38.59 m, deck bars top 11 x (N32 + N32) over 1606 mm; bot 11 x (N32 + N32) over 1606 mm
- 41B-S1-09 ULS V* (kN) — benchmark 2,122 (report table 4-27), platform 2,110 at platform: largest
- 41B-S1-09 φMu at mid-span (kNm) — benchmark 17,720 (report table 4-27), platform 15,505 at t = 0.50, φ = 0.791
- 41B-S1-09 SLS soffit stress at Ms* (MPa) — benchmark 3.06 (report table 4-28 (tension; limit 3.16)), platform -0.36 at SLS-S-0027, Ms* 5,645 kNm
- 41B-S1-09 transfer compression (MPa) — benchmark 23.54 (report table 4-28 (compression; limit 24)), platform 28.29 at x = 8.44 m, limit 23.5
- Pier 1 (EB P2) pile SLS N max (kN) — benchmark 6,223 (0201 table 1 (P2-04)), platform 8,294 at P2-04
- Pier 1 (EB P2) pile ULS N max (kN) — benchmark 9,078 (0201 table 1 (P2-04)), platform 12,141 at P2-04

