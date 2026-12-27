# Sweep — recorded pile reading differences (B12460, 2026-12-28)

**4 agree, 0 disagree, 0 cannot be evaluated**, of 4 recorded rows.

Produced by the Checker (P9.1, ADR-111) through the P9.0 harness (ADR-113), swept by `tools/checker_sweep.py` (T20). Each row's recorded difference was put to `pile_reading_difference_arithmetic`, which reaches what that difference must be from the pile's own Direct diameter and levels, the pile concrete density and the limit state's DLc factor from the standards registry. No model was built, nothing was imported from the model layer, and nobody chose which rows to check: every re-issued row in this project's comparison reports is here.

Nothing is adopted. No description is written, no comparison row is touched and no value is accepted.

| row | pile | LS | recorded difference | this check | diff | verdict | the row's own numbers |
|---|---|---|---|---|---|---|---|
| Pile SLS N max, abutment A (kN) | A-12 | SLS | 321 kN | 321.3 kN | +0.08 % | **AGREE** | consistent |
| Pile ULS N max, abutment A (kN) | A-12 | ULS | 386 kN | 385.5 kN | -0.12 % | **AGREE** | consistent |
| Pile SLS N max, abutment B (kN) | B-10 | SLS | 357 kN | 356.9 kN | -0.03 % | **AGREE** | consistent |
| Pile ULS N max, abutment B (kN) | B-10 | ULS | 428 kN | 428.3 kN | +0.06 % | **AGREE** | consistent |
## Girder mid-span capacity — the verdict is WITHHELD on every row

AS 5100.5 Cl 8.1.8's approximate method against the platform's strain-compatibility figure. **Two different methods are being compared, not one quantity reproduced**, so the claim carries no agreement band: the difference is computed and printed and no verdict is stated. What counts as agreement between the two methods is an engineering judgement (ADR-005; `VERIFICATION_STRATEGY.md` §4 — a tolerance is a gate only once a person has reviewed it). Choosing a band so that a check passes is the same defect as changing a number to suit a report.

| girder | platform, recorded | approximate method | difference | |
|---|---|---|---|---|
| 41A-S3-04 | 11,852 kNm | refused | — | not reachable |

**41A-S3-04 — not reachable.** 41A-S3-04 is an EDGE girder (last of 4). Its effective flange is half the spacing plus the deck overhang, and the overhang needs superstructure.edge_flange_setback, which is Missing-Flagged in this set. The Checker does not supply a dimension it was not given


**The last column is not an independent check.** It is arithmetic on the row's own three figures — whole-pile minus head against the difference the note states — so it catches a row that disagrees with itself and nothing more. Only the verdict column is the Checker's own route.

**Agreement is evidence about these recorded figures, not a guarantee.** Both the route and the figures it checks rest on the same Direct dimensions, and the ULS factor comes from a standards entry whose status is `code-extracted-unverified` while gate 1 is open.

