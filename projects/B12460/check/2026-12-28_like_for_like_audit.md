# Like-for-like audit — B12460 (2026-12-28)

**3 of 16 comparison rows carry an OPEN scope mismatch**, and 4 carry one the record itself resolves.  (aggregation 3, location 4)

**The open ones are the worklist.** A row whose own note states what was done about its mismatch, and cites the decision that did it, is listed separately below — classified, not dropped, so the resolution can be checked rather than taken on trust. Being asked is not being answered: a row that says a question has been raised with the designer stays open.

Produced by the Auditor (P9.2) through the P9.0 harness (ADR-113). It asks one question of each row: are the two sides the same quantity, on the same member, at the same location, over the same scope? **It states no engineering number of its own** — every flag carries the verbatim text from the record that produced it, so the derivation can be checked rather than trusted.

A flag is **not** a statement that the platform is right or that the gap is not real. It says the comparison does not yet mean what it appears to mean. Nothing is adopted, no value accepted, no comparison row changed.

## Pier 1 pile SLS N max (kN)

- recorded, benchmark: **3,641** (0201 table 1)
- recorded, platform: **5,381** at P1-01, difference +47.8 %
- row: `COMPARISON_REPORT.md` line 17

**AGGREGATION** — the platform side declares itself an envelope or an upper bound, and the record does not state what the benchmark is an aggregation of — one value per item, or one shared across the group. A per-item envelope is an upper bound by construction, so against a shared value it overstates the platform side and against a per-item value it does not. Which it is decides whether there is a gap here at all, and the record does not say

> record: envelope side: "both spans' envelopes added; wall / columns above the sill not included" | benchmark: '0201 table 1' — no aggregation stated

## Pier 2 pile SLS N max (kN)

- recorded, benchmark: **6,223** (0201 table 1)
- recorded, platform: **10,524** at P2-06, difference +69.1 %
- row: `COMPARISON_REPORT.md` line 19

**AGGREGATION** — one side is a GROUP or shared design value and the other is a per-item envelope. An envelope taken item by item is an upper bound by construction — no single load position produces every item's worst case at once — so comparing it against a value stated for the group overstates the platform side by construction, whatever the model does

> record: group side: '…ove the sill not included; P2 shared with SB41 WB (its share not included)' | envelope side: "both spans' envelopes added; wall / columns above the sill not included; P2 shar…"

## Pier 3 pile SLS N max (kN)

- recorded, benchmark: **3,668** (0201 table 1)
- recorded, platform: **6,034** at P3-02, difference +64.5 %
- row: `COMPARISON_REPORT.md` line 21

**AGGREGATION** — the platform side declares itself an envelope or an upper bound, and the record does not state what the benchmark is an aggregation of — one value per item, or one shared across the group. A per-item envelope is an upper bound by construction, so against a shared value it overstates the platform side and against a per-item value it does not. Which it is decides whether there is a gap here at all, and the record does not say

> record: envelope side: "both spans' envelopes added; wall / columns above the sill not included" | benchmark: '0201 table 1' — no aggregation stated

## Pile SLS N max, abutment A (kN)  — resolved in the record

- recorded, benchmark: **3,702** (0201 table 1)
- recorded, platform: **2,222** at A-12 SLS-S-0067, difference -40.0 %
- row: `COMPARISON_REPORT.md` line 13

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: '…; re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 2,543 kN at the toe, 321 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 2,543 kN at the toe, 321…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, abutment A (kN)  — resolved in the record

- recorded, benchmark: **4,931** (0201 table 1)
- recorded, platform: **3,137** at A-12 ULS-B-0102, difference -36.4 %
- row: `COMPARISON_REPORT.md` line 14

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,523 kN at the toe, 386 kN higher, which is the shaft's own weight of 321 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,523 kN at the toe, 386…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile SLS N max, abutment B (kN)  — resolved in the record

- recorded, benchmark: **5,189** (0201 table 1)
- recorded, platform: **3,201** at B-10 SLS-S-0019, difference -38.3 %
- row: `COMPARISON_REPORT.md` line 15

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: '…; re-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 3,558 kN at the toe, 357 kN higher, which is the shaft's own weight" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 3,558 kN at the toe, 357…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Pile ULS N max, abutment B (kN)  — resolved in the record

- recorded, benchmark: **7,840** (0201 table 1)
- recorded, platform: **4,841** at B-10 ULS-B-0081, difference -38.3 %
- row: `COMPARISON_REPORT.md` line 16

**LOCATION** — the record names more than one location for this quantity. Two readings at different places along a member differ by what lies between them — on a pile, the shaft's own weight — so the comparison only means something once both sides name the same location

> record: 're-issued 2026-12-25 on the PILE HEAD reading (ADR-100 / ADR-103, `tools/pile_head_reissue.py`), …' | "…ow used to carry was 5,269 kN at the toe, 428 kN higher, which is the shaft's own weight of 357 kN a…" | '…201 table 1 is stated at; the whole-pile maximum this row used to carry was 5,269 kN at the toe, 428…'

**Resolved in the record:** the row's own note states *re-issued — ADR-100, ADR-103*. The mismatch is real; what is recorded is what was done about it.

## Rows this audit raises nothing about

The two sides name the same member, scope and location as far as the record states them. That is not a finding that the numbers agree — only that a difference between them would be about the engineering rather than about the comparison.

- Girder ULS sagging moment M*, largest of the bridge (kNm) — benchmark 9,023 (report table 4-31 (41A-S3-04)), platform 10,304 at 41A-S3-04 ULS-B-0156
- 41A-S3-04 ULS M* (kNm) — benchmark 9,023 (report table 4-31), platform 10,304 at ULS-B-0156
- 41A-S3-04 ULS V* (kN) — benchmark 2,005 (report table 4-31), platform 2,041 at platform: largest
- 41A-S3-04 φMu at mid-span (kNm) — benchmark 13,725 (report table 4-31), platform 11,852 at t = 0.50, φ = 0.800, kuo 0.090
- 41A-S3-04 SLS soffit stress at Ms* (MPa) — benchmark 1.99 (report table 4-32 (tension; limit 3.16)), platform 0.13 at SLS-S-0373, Ms* 4,508 kNm
- 41A-S3-04 transfer compression (MPa) — benchmark 19.98 (report table 4-32 (compression; limit 24)), platform 22.46 at x = 8.44 m, limit 20.9
- Pier 1 pile ULS N max (kN) — benchmark 5,322 (0201 table 1), platform 8,027 at P1-01
- Pier 2 pile ULS N max (kN) — benchmark 9,078 (0201 table 1), platform 16,311 at P2-06
- Pier 3 pile ULS N max (kN) — benchmark 5,188 (0201 table 1), platform 8,479 at P3-02

