# T8 / A10 — the unmodelled abutment stack: where part of the abutment pile under-read is (2026-12-25)

Decision: **ADR-107**. Raw output of the runs behind it, kept so the figures can be checked without re-running.

Command, from the repository root (one per abutment; `--platform` is the pile HEAD value re-issued in ADR-103):

```
python3 tools/abutment_stack_gap.py projects/B12461-S1/B12461-S1.bridge.0.2.json A --table1 4686 --platform 2868
```

## The measurement

`h_stack` is the mean bearing seat RL less the top of the modelled sill (pile `rl_top` + headstock depth) — every term Direct on the drawings. Where it is positive, that much abutment structure sits in **neither the model nor the comparison**: the integrated model carries the sill at the pile heads and nothing above it, which is exactly why `tools/pier_weight.py` exists for the piers (A12). The abutment equivalent was never added.

| Abutment | Piles | h_stack (m) | Pile line (m) | Column ext. (kN/pile) | Fill lower bound (kN/pile) | Bounded total | Gap vs table 1 | Now % | **Bounded share** | Left unexplained |
|---|---|---|---|---|---|---|---|---|---|---|
| SB42 abutment A | 4 | 4.962 | 10.50 | 79 | 566 | 645 | 1,818 | -38.8 | **≥ 35.5 %** | 1,173 |
| SB42 abutment B | 3 | 6.109 | 10.00 | 173 | 855 | 1,028 | 1,197 | -28.7 | **≥ 85.9 %** | 169 |
| SB41 WB abutment A | 6 | 5.007 | 17.49 | 80 | 635 | 715 | 1,597 | -34.1 | **≥ 44.7 %** | 882 |
| SB41 WB abutment B | 4 | 5.876 | 14.79 | 166 | 913 | 1,079 | 1,479 | -28.5 | **≥ 72.9 %** | 400 |
| SB41 EB abutment A | 3 | 5.157 | 8.00 | 82 | 598 | 680 | 1,480 | -40.0 | **≥ 46.0 %** | 800 |
| SB41 EB abutment B | 2 | 5.728 | 5.00 | 162 | 601 | 763 | 1,988 | -38.3 | **≥ 38.4 %** | 1,225 |
| SB01 abutment A1 | 11 | -0.533 | — | — | — | — | — | — | — | — |
| SB01 abutment B1 | 11 | -0.524 | — | — | — | — | — | — | — | — |
| SB02 abutment A2 | 3 | 0.010 | 5.80 | 0 | 1 | 1 | 378 | -13.9 | **≥ 0.2 %** | 377 |
| SB02 abutment B2 | 3 | 0.010 | 5.80 | 0 | 1 | 1 | 528 | -18.3 | **≥ 0.2 %** | 527 |

## What it says

**At the six Sydney Gateway abutments the bearing seats sit 4.96 to 6.11 m above the top of the modelled sill.** That is five to six metres of abutment — the Ø900 / Ø1200 column extensions and the headstock the supports' own `kind` notes describe — carried in neither the model nor the comparison, while the pier equivalent was added in A12 and duly widened every pier row.

**At SB01 and SB02 there is nothing above the sill at all.** SB01's seats are 0.53 m BELOW the sill top (a cast-in-place sill beam on sleeved piles, the support's own note) and SB02's are 0.010 m above it. So this candidate contributes nothing on those two bridges — and they are exactly the two bridges with the smallest under-reads. The correlation is the strongest part of the result: where there is five metres of unmodelled abutment the under-read is 28 to 40 %, and where there is none it is 4 to 18 %.

**A bounded share, not an estimate.** Two terms are computed, both from Direct values:

- the **column extensions** — one Ø(pile diameter) column per pile over `h_stack` at the substructure density. This part is CERTAIN: the structure exists, the drawings dimension it, and the model does not have it. It is 4.3 to 14.4 % of the gap on its own — real, and nowhere near the explanation.
- the **fill bearing on the buried sill**, which is the large term. It is given per metre of sill and then bounded from below by the pile line the sill must at least span, taken from the piles' own Direct E / N coordinates. The real sill is longer, so the bound understates it.

Together they account for **at least 35 to 86 % of the under-read** at the six Sydney Gateway abutments.

## What is NOT established, and must not be read as though it were

1. **Whether fill actually bears on the buried sill is conditional on the construction detail.** These abutments sit inside a reinforced soil wall, and such a wall may carry its own fill on its reinforcement layers rather than on the sill below. The column term is certain; **the fill term is a bounded candidate until the designer says which.** If the wall carries its fill, the explained share drops back to the column term alone and T8 is substantially still open.
2. **The fill density is Assumed**, not Direct: `supports[].backfill` is Missing - Flagged on every example bridge with a D-1 override of 20 kN/m³, while each description's own note cites 22 kN/m³ from report table 2-4. Both are reported above; neither is adopted.
3. **The abutment sill LENGTH is not dimensioned in any of the six descriptions** (`headstock.length` absent), so no total can be produced and the tool refuses to invent one. That single dimension is what blocks turning this from a bound into a calculation.
4. **SB01 still has an unexplained under-read of its own** (A1 SLS −25.0 %) with no stack to account for any of it, so the cause is bridge-specific and this is not a universal answer to A10.
5. Nothing is adopted. No description is written, no comparison row is changed by this analysis, and drawing 0201 table 1 remains a SOFT benchmark (ADR-094).

## What to ask the designer

- **The abutment sill length and section**, on all six Sydney Gateway abutments — the one dimension that turns this bound into a number.
- **Does the reinforced soil wall carry its own fill, or does fill bear on the buried abutment sill?** This decides whether the large term is real at all.
- **Does his table 1 pile value include the abutment above the sill and the fill on it?** If it does and ours does not, most of the abutment under-read is a completeness gap of exactly the kind A12 closed at the piers.

## Raw output

```

ABUTMENT A — what sits above the modelled sill  (4 piles, Ø900)
   pile rl_top                   2.100 m   (0201 table 1, Direct)
   + sill depth                  1.200 m   (headstock depth, Direct)
   = top of the modelled sill    3.300 m
   mean bearing seat RL          8.262 m   (top_rl - bearing_height, Direct)
   = h_stack                     4.962 m

   4.962 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 0.900^2 x 4.962 x 25.0 = 79 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.175 x 4.962 x gamma
         = 216 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 237 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         10.50 m between the outermost of this support's 4 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 566 kN/pile at the Assumed gamma (623 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 4,686 kN, platform at the pile head 2,868 kN, gap 1,818 kN (-38.8 %)
      the column extensions account for 79 kN, 4.3 % of it — real, and NOT the explanation on its own
      remainder 1,739 kN/pile
      with the fill lower bound as well: at least 645 kN/pile, 35.5 % of the gap, leaving 1,173 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 32.2 m long
      (at the Assumed gamma, shared equally between the 4 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12461-S1_A.json

ABUTMENT B — what sits above the modelled sill  (3 piles, Ø1200)
   pile rl_top                   1.022 m   (0201 table 1, Direct)
   + sill depth                  1.000 m   (headstock depth, Direct)
   = top of the modelled sill    2.022 m
   mean bearing seat RL          8.131 m   (top_rl - bearing_height, Direct)
   = h_stack                     6.109 m

   6.109 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 1.200^2 x 6.109 x 25.0 = 173 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.100 x 6.109 x gamma
         = 257 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 282 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         10.00 m between the outermost of this support's 3 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 855 kN/pile at the Assumed gamma (941 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 4,177 kN, platform at the pile head 2,980 kN, gap 1,197 kN (-28.7 %)
      the column extensions account for 173 kN, 14.4 % of it — real, and NOT the explanation on its own
      remainder 1,024 kN/pile
      with the fill lower bound as well: at least 1,028 kN/pile, 85.9 % of the gap, leaving 169 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 12.0 m long
      (at the Assumed gamma, shared equally between the 3 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12461-S2_B.json

ABUTMENT A — what sits above the modelled sill  (6 piles, Ø900)
   pile rl_top                   2.100 m   (0201 table 1, Direct)
   + sill depth                  1.200 m   (headstock depth, Direct)
   = top of the modelled sill    3.300 m
   mean bearing seat RL          8.307 m   (top_rl - bearing_height, Direct)
   = h_stack                     5.007 m

   5.007 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 0.900^2 x 5.007 x 25.0 = 80 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.175 x 5.007 x gamma
         = 218 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 240 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         17.49 m between the outermost of this support's 6 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 635 kN/pile at the Assumed gamma (698 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 4,686 kN, platform at the pile head 3,089 kN, gap 1,597 kN (-34.1 %)
      the column extensions account for 80 kN, 5.0 % of it — real, and NOT the explanation on its own
      remainder 1,517 kN/pile
      with the fill lower bound as well: at least 715 kN/pile, 44.7 % of the gap, leaving 882 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 41.8 m long
      (at the Assumed gamma, shared equally between the 6 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12459-S1_A.json

ABUTMENT B — what sits above the modelled sill  (4 piles, Ø1200)
   pile rl_top                   1.022 m   (0201 table 1, Direct)
   + sill depth                  1.000 m   (headstock depth, Direct)
   = top of the modelled sill    2.022 m
   mean bearing seat RL          7.898 m   (top_rl - bearing_height, Direct)
   = h_stack                     5.876 m

   5.876 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 1.200^2 x 5.876 x 25.0 = 166 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.100 x 5.876 x gamma
         = 247 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 271 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         14.79 m between the outermost of this support's 4 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 913 kN/pile at the Assumed gamma (1,004 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 5,189 kN, platform at the pile head 3,710 kN, gap 1,479 kN (-28.5 %)
      the column extensions account for 166 kN, 11.2 % of it — real, and NOT the explanation on its own
      remainder 1,313 kN/pile
      with the fill lower bound as well: at least 1,079 kN/pile, 72.9 % of the gap, leaving 400 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 21.3 m long
      (at the Assumed gamma, shared equally between the 4 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12459-S2_B.json

ABUTMENT A — what sits above the modelled sill  (3 piles, Ø900)
   pile rl_top                   2.100 m   (0201 table 1, Direct)
   + sill depth                  1.200 m   (headstock depth, Direct)
   = top of the modelled sill    3.300 m
   mean bearing seat RL          8.457 m   (top_rl - bearing_height, Direct)
   = h_stack                     5.157 m

   5.157 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 0.900^2 x 5.157 x 25.0 = 82 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.175 x 5.157 x gamma
         = 224 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 247 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         8.00 m between the outermost of this support's 3 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 598 kN/pile at the Assumed gamma (658 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 3,702 kN, platform at the pile head 2,222 kN, gap 1,480 kN (-40.0 %)
      the column extensions account for 82 kN, 5.5 % of it — real, and NOT the explanation on its own
      remainder 1,398 kN/pile
      with the fill lower bound as well: at least 680 kN/pile, 46.0 % of the gap, leaving 800 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 18.7 m long
      (at the Assumed gamma, shared equally between the 3 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12460-S1_A.json

ABUTMENT B — what sits above the modelled sill  (2 piles, Ø1200)
   pile rl_top                   1.022 m   (0201 table 1, Direct)
   + sill depth                  1.000 m   (headstock depth, Direct)
   = top of the modelled sill    2.022 m
   mean bearing seat RL          7.750 m   (top_rl - bearing_height, Direct)
   = h_stack                     5.728 m

   5.728 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 1.200^2 x 5.728 x 25.0 = 162 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 2.100 x 5.728 x gamma
         = 241 kN/m at the Assumed gamma 20 (D-1, Missing - Flagged)
         = 265 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         5.00 m between the outermost of this support's 2 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 601 kN/pile at the Assumed gamma (662 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   NOT COMPUTABLE: the abutment sill LENGTH is not dimensioned in this description (`headstock.length` absent),
      so the fill load cannot be totalled and the tool will not invent it. This is a data request, not a modelling error.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 5,189 kN, platform at the pile head 3,201 kN, gap 1,988 kN (-38.3 %)
      the column extensions account for 162 kN, 8.1 % of it — real, and NOT the explanation on its own
      remainder 1,826 kN/pile
      with the fill lower bound as well: at least 763 kN/pile, 38.4 % of the gap, leaving 1,225 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 15.2 m long
      (at the Assumed gamma, shared equally between the 2 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12460-S4_B.json

ABUTMENT A — what sits above the modelled sill  (11 piles, Ø1050)
   pile rl_top                   7.752 m   (0201 table 1, Direct)
   + sill depth                  1.750 m   (headstock depth, Direct)
   = top of the modelled sill    9.502 m
   mean bearing seat RL          8.970 m   (top_rl - bearing_height, Direct)
   = h_stack                    -0.533 m

   the bearing seat is at or below the top of the modelled sill, so NOTHING sits above it: there is no unmodelled abutment stack here and this candidate is ruled out for this support.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12452_A.json

ABUTMENT B — what sits above the modelled sill  (11 piles, Ø1050)
   pile rl_top                   7.913 m   (0201 table 1, Direct)
   + sill depth                  1.750 m   (headstock depth, Direct)
   = top of the modelled sill    9.663 m
   mean bearing seat RL          9.139 m   (top_rl - bearing_height, Direct)
   = h_stack                    -0.524 m

   the bearing seat is at or below the top of the modelled sill, so NOTHING sits above it: there is no unmodelled abutment stack here and this candidate is ruled out for this support.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12452_B.json

ABUTMENT A — what sits above the modelled sill  (3 piles, Ø1050)
   pile rl_top                   7.227 m   (0201 table 1, Direct)
   + sill depth                  1.220 m   (headstock depth, Direct)
   = top of the modelled sill    8.447 m
   mean bearing seat RL          8.457 m   (top_rl - bearing_height, Direct)
   = h_stack                     0.010 m

   0.010 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 1.050^2 x 0.010 x 25.0 = 0 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 1.350 x 0.010 x gamma
         = 0 kN/m at the Assumed gamma 22 (D-1, Missing - Flagged)
         = 0 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         5.80 m between the outermost of this support's 3 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 1 kN/pile at the Assumed gamma (1 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 2,713 kN, platform at the pile head 2,335 kN, gap 378 kN (-13.9 %)
      the column extensions account for 0 kN, 0.1 % of it — real, and NOT the explanation on its own
      remainder 378 kN/pile
      with the fill lower bound as well: at least 1 kN/pile, 0.2 % of the gap, leaving 377 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 3722.9 m long
      (at the Assumed gamma, shared equally between the 3 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12453_A.json

ABUTMENT B — what sits above the modelled sill  (3 piles, Ø1050)
   pile rl_top                   7.461 m   (0201 table 1, Direct)
   + sill depth                  1.220 m   (headstock depth, Direct)
   = top of the modelled sill    8.681 m
   mean bearing seat RL          8.691 m   (top_rl - bearing_height, Direct)
   = h_stack                     0.010 m

   0.010 m of abutment structure sits between the modelled sill and the bearings, and
   it is in NEITHER the model NOR the comparison. The pier equivalent was added in A12
   (tools/pier_weight.py); the abutment equivalent never was.

   COMPUTABLE FROM DIRECT VALUES
      column extension, one per pile: pi/4 x 1.050^2 x 0.010 x 25.0 = 0 kN/pile
      fill bearing on the buried sill, PER METRE of sill: 1.350 x 0.010 x gamma
         = 0 kN/m at the Assumed gamma 22 (D-1, Missing - Flagged)
         = 0 kN/m at the 22 the description's own backfill note cites (report table 2-4)
      LOWER BOUND on the fill, with no invented dimension: the sill is at least as long as the pile line it caps,
         5.80 m between the outermost of this support's 3 pile heads (Direct E / N, 0201 table 1),
         so the fill is at least 1 kN/pile at the Assumed gamma (1 at 22).
         The real sill is longer than the pile line, so this UNDERSTATES the missing load.

   AGAINST THE MEASURED UNDER-READ
      drawing 0201 table 1 2,885 kN, platform at the pile head 2,357 kN, gap 528 kN (-18.3 %)
      the column extensions account for 0 kN, 0.0 % of it — real, and NOT the explanation on its own
      remainder 528 kN/pile
      with the fill lower bound as well: at least 1 kN/pile, 0.2 % of the gap, leaving 527 kN/pile unexplained
      DIAGNOSTIC, not a value to adopt: the fill would carry that remainder if the sill were 5243.7 m long
      (at the Assumed gamma, shared equally between the 3 piles). Whether it is that long is the designer's to say — it is the missing dimension above.

Nothing adopted, no description written, no platform number changed. Drawing 0201 table 1 is a SOFT benchmark (ADR-094).
written: /tmp/claude-0/-home-claude-pdf2bim-platform/1fb8098e-573b-54f1-9136-f9ce23fb562a/scratchpad/runs/T8_B12453_B.json

```