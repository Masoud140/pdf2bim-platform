# Sweep — recorded pile reading differences (B12459, 2026-12-28)

**12 agree, 0 disagree, 0 cannot be evaluated**, of 12 recorded rows.

Produced by the Checker (P9.1, ADR-111) through the P9.0 harness (ADR-113), swept by `tools/checker_sweep.py` (T20). Each row's recorded difference was put to `pile_reading_difference_arithmetic`, which reaches what that difference must be from the pile's own Direct diameter and levels, the pile concrete density and the limit state's DLc factor from the standards registry. No model was built, nothing was imported from the model layer, and nobody chose which rows to check: every re-issued row in this project's comparison reports is here.

Nothing is adopted. No description is written, no comparison row is touched and no value is accepted.

| row | pile | LS | recorded difference | this check | diff | verdict | the row's own numbers |
|---|---|---|---|---|---|---|---|
| Pile SLS N max, A-05/A-06/A-07/A-08 (kN) | A-08 | SLS | 294 kN | 294.2 kN | +0.08 % | **AGREE** | consistent |
| Pile ULS N max, A-05/A-06/A-07/A-08 (kN) | A-08 | ULS | 353 kN | 353.1 kN | +0.02 % | **AGREE** | consistent |
| Pile SLS N max, A-09/A-10 (kN) | A-09 | SLS | 322 kN | 321.3 kN | -0.23 % | **AGREE** | consistent |
| Pile ULS N max, A-09/A-10 (kN) | A-09 | ULS | 385 kN | 385.5 kN | +0.14 % | **AGREE** | consistent |
| Pile SLS N max, B-05/B-06/B-07/B-08 (kN) | B-05 | SLS | 334 kN | 334.3 kN | +0.08 % | **AGREE** | consistent |
| Pile ULS N max, B-05/B-06/B-07/B-08 (kN) | B-05 | ULS | 401 kN | 401.1 kN | +0.03 % | **AGREE** | consistent |
| Pile SLS N max, A-05/A-06/A-07/A-08 (kN) | A-08 | SLS | 294 kN | 294.2 kN | +0.08 % | **AGREE** | consistent |
| Pile ULS N max, A-05/A-06/A-07/A-08 (kN) | A-08 | ULS | 353 kN | 353.1 kN | +0.02 % | **AGREE** | consistent |
| Pile SLS N max, A-09/A-10 (kN) | A-09 | SLS | 322 kN | 321.3 kN | -0.23 % | **AGREE** | consistent |
| Pile ULS N max, A-09/A-10 (kN) | A-09 | ULS | 386 kN | 385.5 kN | -0.12 % | **AGREE** | consistent |
| Pile SLS N max, B-05/B-06/B-07/B-08 (kN) | B-08 | SLS | 334 kN | 334.3 kN | +0.08 % | **AGREE** | consistent |
| Pile ULS N max, B-05/B-06/B-07/B-08 (kN) | B-05 | ULS | 401 kN | 401.1 kN | +0.03 % | **AGREE** | consistent |
## Girder mid-span capacity — the verdict is WITHHELD on every row

AS 5100.5 Cl 8.1.8's approximate method against the platform's strain-compatibility figure. **Two different methods are being compared, not one quantity reproduced**, so the claim carries no agreement band: the difference is computed and printed and no verdict is stated. What counts as agreement between the two methods is an engineering judgement (ADR-005; `VERIFICATION_STRATEGY.md` §4 — a tolerance is a gate only once a person has reviewed it). Choosing a band so that a check passes is the same defect as changing a number to suit a report.

| girder | platform, recorded | approximate method | difference | |
|---|---|---|---|---|
| 41B-S1-09 | 15,117 kNm | refused | — | not reachable |
| 41B-S1-09 | 15,505 kNm | refused | — | not reachable |

**41B-S1-09 — not reachable.** 41B-S1-09 is an EDGE girder (last of 9). Its effective flange is half the spacing plus the deck overhang, and the overhang needs superstructure.edge_flange_setback, which is Missing-Flagged in this set. The Checker does not supply a dimension it was not given

**41B-S1-09 — not reachable.** 41B-S1-09 is an EDGE girder (last of 9). Its effective flange is half the spacing plus the deck overhang, and the overhang needs superstructure.edge_flange_setback, which is Missing-Flagged in this set. The Checker does not supply a dimension it was not given


**The last column is not an independent check.** It is arithmetic on the row's own three figures — whole-pile minus head against the difference the note states — so it catches a row that disagrees with itself and nothing more. Only the verdict column is the Checker's own route.

**Agreement is evidence about these recorded figures, not a guarantee.** Both the route and the figures it checks rest on the same Direct dimensions, and the ULS factor comes from a standards entry whose status is `code-extracted-unverified` while gate 1 is open.

