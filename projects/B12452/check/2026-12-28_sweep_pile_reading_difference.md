# Sweep — recorded pile reading differences (B12452, 2026-12-28)

**4 agree, 0 disagree, 0 cannot be evaluated**, of 4 recorded rows.

Produced by the Checker (P9.1, ADR-111) through the P9.0 harness (ADR-113), swept by `tools/checker_sweep.py` (T20). Each row's recorded difference was put to `pile_reading_difference_arithmetic`, which reaches what that difference must be from the pile's own Direct diameter and levels, the pile concrete density and the limit state's DLc factor from the standards registry. No model was built, nothing was imported from the model layer, and nobody chose which rows to check: every re-issued row in this project's comparison reports is here.

Nothing is adopted. No description is written, no comparison row is touched and no value is accepted.

| row | pile | LS | recorded difference | this check | diff | verdict | the row's own numbers |
|---|---|---|---|---|---|---|---|
| Pile SLS N max, abutment A1 (kN) | A01-11 | SLS | 407 kN | 407.1 kN | +0.03 % | **AGREE** | consistent |
| Pile ULS N max, abutment A1 (kN) | A01-11 | ULS | 488 kN | 488.5 kN | +0.11 % | **AGREE** | consistent |
| Pile SLS N max, abutment B1 (kN) | B01-11 | SLS | 465 kN | 464.9 kN | -0.02 % | **AGREE** | consistent |
| Pile ULS N max, abutment B1 (kN) | B01-11 | ULS | 558 kN | 557.9 kN | -0.02 % | **AGREE** | consistent |
## Girder mid-span capacity — the verdict is WITHHELD on every row

AS 5100.5 Cl 8.1.8's approximate method against the platform's strain-compatibility figure. **Two different methods are being compared, not one quantity reproduced**, so the claim carries no agreement band: the difference is computed and printed and no verdict is stated. What counts as agreement between the two methods is an engineering judgement (ADR-005; `VERIFICATION_STRATEGY.md` §4 — a tolerance is a gate only once a person has reviewed it). Choosing a band so that a check passes is the same defect as changing a number to suit a report.

| girder | platform, recorded | approximate method | difference | |
|---|---|---|---|---|
| G01-02 | 14,486 kNm | 14,793 kNm | +2.12 % | no band set — verdict withheld |


**The last column is not an independent check.** It is arithmetic on the row's own three figures — whole-pile minus head against the difference the note states — so it catches a row that disagrees with itself and nothing more. Only the verdict column is the Checker's own route.

**Agreement is evidence about these recorded figures, not a guarantee.** Both the route and the figures it checks rest on the same Direct dimensions, and the ULS factor comes from a standards entry whose status is `code-extracted-unverified` while gate 1 is open.

