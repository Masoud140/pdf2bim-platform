# Like-for-like audit — B12459 (2026-12-28)

**2 of 15 comparison rows carry an OPEN scope mismatch**, and 6 carry one the record itself resolves.  (aggregation 1, location 6, member 1)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Girder ULS sagging M*, largest of the bridge (kNm)

- recorded, benchmark: **17,320** (report table 4-27 (41B-S1-09))
- recorded, platform: **21,205** at 41B-S1-01 ULS-B-0156, difference +22.4 %
- row: `COMPARISON_REPORT.md` line 7

**MEMBER** — the benchmark is stated for 41B-S1-09 and the platform row is 41B-S1-01 — a different member, so the two sides are not the same quantity on the same element

> record: Source: 'report table 4-27 (41B-S1-09)' | Where: '41B-S1-01 ULS-B-0156'

## Pier 1 (EB P2) pile SLS N max (kN)

- recorded, benchmark: **6,223** (0201 table 1 (P2-04))
- recorded, platform: **9,498** at P2-04, difference +52.6 %
- row: `COMPARISON_REPORT.md` line 20

**AGGREGATION** — the platform side declares itself an envelope or an upper bound, and the record does not state what the benchmark is an aggregation of — one value per item, or one shared across the group. A per-item envelope is an upper bound by construction, so against a shared value it overstates the platform side and against a per-item value it does not. Which it is decides whether there is a gap here at all, and the record does not say

> record: envelope side: "both spans' envelopes added; wall weight and the SB41 EB share not included" | benchmark: '0201 table 1 (P2-04)' — no aggregation stated

## Pile SLS N max, A-05/A-06/A-07/A-08 (kN)  — resolved in the record

- recorded, benchmark: **4,686** (0201 table 1)
- recorded, platform: **3,089** at A-08 SLS-S-0067, difference -34.1 %
- row: `COMPARISON_REPORT.md` line 14

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,383 kN at the toe, 294 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,383 kN at the toe, 294…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, A-05/A-06/A-07/A-08 (kN)  — resolved in the record

- recorded, benchmark: **6,606** (0201 table 1)
- recorded, platform: **4,499** at A-08 ULS-B-0108, difference -31.9 %
- row: `COMPARISON_REPORT.md` line 15

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,852 kN at the toe, 353 kN higher, which is the shaft's own weight of 294 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,852 kN at the toe, 353…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, A-09/A-10 (kN)  — resolved in the record

- recorded, benchmark: **3,702** (0201 table 1)
- recorded, platform: **2,914** at A-09 SLS-S-0091, difference -21.3 %
- row: `COMPARISON_REPORT.md` line 16

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,236 kN at the toe, 322 kN higher, which is the shaft's own weight — **RESOLVE…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,236 kN at the toe, 322…'

**Resolved in the record:** the row's own note states *resolved — ADR-100, ADR-103, ADR-106*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, A-09/A-10 (kN)  — resolved in the record

- recorded, benchmark: **4,931** (0201 table 1)
- recorded, platform: **4,260** at A-09 ULS-B-0108, difference -13.6 %
- row: `COMPARISON_REPORT.md` line 17

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,645 kN at the toe, 385 kN higher, which is the shaft's own weight of 321 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,645 kN at the toe, 385…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, B-05/B-06/B-07/B-08 (kN)  — resolved in the record

- recorded, benchmark: **5,189** (0201 table 1)
- recorded, platform: **3,710** at B-05 SLS-S-0379, difference -28.5 %
- row: `COMPARISON_REPORT.md` line 18

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 4,044 kN at the toe, 334 kN higher, which is the shaft's own weight — **RESOLVE…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 4,044 kN at the toe, 334…'

**Resolved in the record:** the row's own note states *resolved — ADR-100, ADR-103, ADR-106*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, B-05/B-06/B-07/B-08 (kN)  — resolved in the record

- recorded, benchmark: **7,840** (0201 table 1)
- recorded, platform: **5,833** at B-05 ULS-B-0162, difference -25.6 %
- row: `COMPARISON_REPORT.md` line 19

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 6,234 kN at the toe, 401 kN higher, which is the shaft's own weight of 334 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 6,234 kN at the toe, 401…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- 41B-S1-09 ULS M* sagging (kNm) — benchmark 17,320 (report table 4-27), platform 16,941 at ULS-B-0156
- 41B-S1-09 ULS M* hogging (kNm) — benchmark 14,521 (report table 4-27 (φMu 14,698)), platform — at not modelled
- 41B-S1-09 ULS V* (kN) — benchmark 2,122 (report table 4-27), platform 2,278 at platform: largest
- 41B-S1-09 φMu at mid-span (kNm) — benchmark 17,720 (report table 4-27), platform 15,117 at t = 0.50, φ = 0.796
- 41B-S1-09 SLS soffit stress at Ms* (MPa) — benchmark 3.06 (report table 4-28 (tension; limit 3.16)), platform 9.72 at SLS-S-0073, Ms* 7,036 kNm
- 41B-S1-09 transfer compression (MPa) — benchmark 23.54 (report table 4-28 (compression; limit 24)), platform 28.29 at x = 8.44 m, limit 23.5
- Pier 1 (EB P2) pile ULS N max (kN) — benchmark 9,078 (0201 table 1 (P2-04)), platform 14,132 at P2-04

