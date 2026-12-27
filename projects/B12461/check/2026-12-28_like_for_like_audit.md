# Like-for-like audit — B12461 (2026-12-28)

**1 of 12 comparison rows carry an OPEN scope mismatch**, and 4 carry one the record itself resolves.  (aggregation 3, location 4)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Pier 1 pile SLS N max (kN)

- recorded, benchmark: **5,763** (0201 table 1 / report)
- recorded, platform: **8,703** at SB42 P1-01, difference +51.0 %
- row: `COMPARISON_REPORT.md` line 17

**AGGREGATION** — the platform side declares itself an envelope or an upper bound, and the record does not state what the benchmark is an aggregation of — one value per item, or one shared across the group. A per-item envelope is an upper bound by construction, so against a shared value it overstates the platform side and against a per-item value it does not. Which it is decides whether there is a gap here at all, and the record does not say

> record: envelope side: 'span 1 + span 2 + wall: upper bound for traffic; blade wall 22.02 m2 (12.05 x 1.65 + π 0.825², …' | benchmark: '0201 table 1 / report' — no aggregation stated

## Pile SLS N max, abutment A (kN)  — resolved in the record

- recorded, benchmark: **4,686** (0201 table 1 (design max for the abutment))
- recorded, platform: **2,868** at A-03 SLS-S-0091, difference -38.8 %
- row: `COMPARISON_REPORT.md` line 13

**AGGREGATION** — the benchmark is stated for a group, and the record does not say whether the platform side is a per-item envelope or the same group value. An unstated aggregation is not an agreeing one

> record: '0201 table 1 (design max for the abutment)'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: '…; re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,175 kN at the toe, 307 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,175 kN at the toe, 307…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, abutment A (kN)  — resolved in the record

- recorded, benchmark: **6,606** (0201 table 1)
- recorded, platform: **4,535** at A-04 ULS-B-0087, difference -31.3 %
- row: `COMPARISON_REPORT.md` line 14

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,904 kN at the toe, 369 kN higher, which is the shaft's own weight of 307 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,904 kN at the toe, 369…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, abutment B (kN)  — resolved in the record

- recorded, benchmark: **4,177** (0201 table 1 (design max for the abutment))
- recorded, platform: **2,980** at B-02 SLS-S-0229, difference -28.7 %
- row: `COMPARISON_REPORT.md` line 15

**AGGREGATION** — the benchmark is stated for a group, and the record does not say whether the platform side is a per-item envelope or the same group value. An unstated aggregation is not an agreeing one

> record: '0201 table 1 (design max for the abutment)'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,404 kN at the toe, 424 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,404 kN at the toe, 424…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, abutment B (kN)  — resolved in the record

- recorded, benchmark: **5,840** (0201 table 1)
- recorded, platform: **4,333** at B-02 ULS-B-0156, difference -25.8 %
- row: `COMPARISON_REPORT.md` line 16

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,843 kN at the toe, 510 kN higher, which is the shaft's own weight of 425 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,843 kN at the toe, 510…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- Girder ULS sagging moment M* (kNm) — benchmark 15,089 (report table 4-29 (42-S1-05)), platform 16,354 at 42-S1-05 ULS-B-0156
- 42-S1-05 ULS M* (kNm) — benchmark 15,089 (report table 4-29), platform 16,354 at ULS-B-0156
- 42-S1-05 ULS V* (kN) — benchmark 1,716 (report table 4-29), platform 2,404 at platform: largest
- 42-S1-05 φMu at mid-span (kNm) — benchmark 15,726 (report table 4-29), platform 13,484 at t = 0.50, φ = 0.791, kuo 0.087
- 42-S1-05 φMu, independent hand check (kNm) — benchmark 15,726 (report table 4-29), platform 13,158 at AS 5100.5 Cl 8.1.8 approximate method, b 2.4 m, haunch 85 mm
- 42-S1-05 SLS soffit stress at Ms* (MPa) — benchmark 3.15 (report table 4-30 (tension; limit 3.16)), platform 8.83 at SLS-S-0073, Ms* 7,099 kNm
- Pier 1 pile ULS N max (kN) — benchmark 8,562 (0201 table 1 / report), platform 12,994 at SB42 P1-01

