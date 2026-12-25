# T10 / A10 — SB01's own abutment under-read: the residue is in the SLS BENCHMARK, not the model (2026-12-26)

Decision: **ADR-108**. Raw output of the run behind it is at the foot of this file, kept so the figures can be
checked without re-running. Tool: `tools/benchmark_ratio_check.py`, tests
`tests/model/test_benchmark_ratio_check.py` **20/20**.

## What T10 was

ADR-107 attributed a bounded 35 to 86 per cent of the abutment pile under-read at the **six** Sydney Gateway
abutments to five to six metres of abutment structure the model does not carry. It explicitly did not touch
SB01, whose bearing seats sit **0.53 m below** the top of its sill: there is nothing above the sill there, so
that explanation cannot apply at all. SB01 was left with an under-read of its own — **A1 SLS −25.0 %** against
drawing 0201 table 1 — and no candidate for it.

## The question that had not been asked

Before looking for a cause in the model: **does the benchmark agree with itself?** Table 1 gives, for the same
abutment, a design maximum axial compression at SLS and one at ULS. Those stand in a ratio which is a property
of the load mix and the partial factors, not of the platform. The model's ratio at the same abutment is
**independent of any uniform scale error in it** — were the platform light by a quarter, both its numbers would
be light by a quarter and its ratio unchanged. So where the two ratios disagree, the two sides are not
describing the same quantity, and the SLS and ULS rows of that abutment cannot both be like-for-like
comparisons.

## What the run says

Every figure below is Direct (table 1, `supports[].piles[].design_actions`) or from the run, at the governing
pile head — ADR-103's reading, through `tools/pile_head_reissue.analyse` unchanged, so this cannot disagree
with the 28 re-issued rows about what the platform says. It does not: all four rows reproduce
`docs/A10_SHARED_ABUTMENT_GROUP.md` exactly.

| Bridge | Abutment | table 1 SLS | table 1 ULS | **table 1 ratio** | platform SLS | platform ULS | **platform ratio** | ratio diff | SLS row | **ULS row** |
|---|---|---|---|---|---|---|---|---|---|---|
| SB01 | A1 | 3,491 | 4,210 | **1.206** | 2,617 | 4,004 | **1.530** | **−21.2 %** | −25.0 % | **−4.9 %** |
| SB01 | B1 | 2,791 | 4,210 | **1.508** | 2,637 | 4,032 | **1.529** | −1.3 % | −5.5 % | **−4.2 %** |
| SB02 | A2 | 2,713 | 3,524 | **1.299** | 2,335 | 3,332 | **1.427** | −9.0 % | −13.9 % | **−5.5 %** |
| SB02 | B2 | 2,885 | 3,524 | **1.221** | 2,357 | 3,342 | **1.418** | −13.9 % | −18.3 % | **−5.2 %** |

**Every ULS row on both bridges agrees within 4.2 to 5.5 per cent.** The whole of the apparent under-read on the
two bridges that have no unmodelled stack sits in their **SLS** rows.

Three things make that hard to read as a model error.

1. **A model error large enough to cost a quarter at SLS would have to vanish at ULS.** It is one model: the same
   geometry, the same piles, the same permanent loads, which the ULS combination carries at a *higher* factor. No
   permanent-or-live mix makes a 25 per cent shortfall disappear when the factors go up.
2. **The benchmark is not self-consistent between SB01's twin abutments.** Table 1's ULS value is **4,210 kN at
   both** A1 and B1 and its ULS moments differ by 6 kNm (1,771 / 1,765) — the drawing treats the two abutments as
   the same structure. Its SLS values differ by **700 kN, 25.1 per cent**. The platform's ratio is 1.530 at A1 and
   1.529 at B1: the model treats them as the same structure, which the drawing's own ULS column says they are.
3. **The platform's permanent load path at the two abutments is symmetric to 0.4 per cent** —
   `tools/pier_pile_breakdown.py` on the two governing piles gives characteristic permanent head N of
   **1,266.4 kN** at A01-11 and **1,261.3 kN** at B01-11 (self weight 984.5 / 985.6, SDL 281.9 / 275.7). No
   model-side asymmetry of 0.4 per cent produces a benchmark asymmetry of 25 per cent.

## The second benchmark, which the descriptions already recorded

Both descriptions carry a note against their table 1 rows citing **report table 5-5**, and the tool prints it
verbatim rather than leaving it in the file:

| | drawing 0201 table 1 SLS | report table 5-5 SLS | drawing vs report | platform vs **report** |
|---|---|---|---|---|
| SB01 A1 | 3,491 | 3,573 | −2.3 % | **−26.8 %** |
| SB01 B1 | 2,791 | 3,515 | **−20.6 %** | **−25.0 %** |
| SB02 A2 | 2,713 | 3,281 | −17.3 % | **−28.8 %** |
| SB02 B2 | 2,885 | 3,281 | −12.1 % | **−28.2 %** |

So the two benchmark sources **agree about SB01 A1 and disagree about the other three**, and on the report's
basis the platform under-reads by a consistent **25 to 29 per cent at all four abutments**. B1's apparent
−5.5 per cent agreement with the drawing is against a drawing value its own design report contradicts by a fifth.

## What this establishes, and what it does not

**Establishes.** The residue on the two no-stack bridges is concentrated entirely in the SLS rows; their ULS rows
agree within 5.5 per cent; and the SLS benchmark values are the ones that do not agree — with their own ULS
values, with their twin abutment, or with their own design report. **T10's gap is a benchmark definition, not an
identified model error**, and no platform number can be moved on it.

**Corroborates ADR-107, independently.** Split the 28 re-issued rows by whether the abutment has an unmodelled
stack and the ULS rows separate cleanly:

| | ULS rows, range |
|---|---|
| The six Sydney Gateway abutments (stack 4.96 to 6.11 m) | **−13.6 % to −38.3 %** |
| SB01 and SB02 (nothing above the sill) | **−4.2 % to −5.5 %** |

Unmodelled structure is permanent weight, so it must show in the ULS rows as well — and it does, on exactly the
six abutments that have it, and nowhere else. That was not an input to ADR-107.

**Does NOT establish which SLS value is right, and the alternative must carry equal weight.** The report's
values are *higher* than the drawing's at B1 and at both SB02 abutments. **If report table 5-5 governs, the
platform under-reads by 25 to 29 per cent at all four of these abutments, uniformly, and the gap is entirely
real** — just not asymmetric. The ratio evidence shows the drawing's SLS column is internally inconsistent; it
cannot pick between the two sources.

**The implied-SLS diagnostic is an identity, not evidence, and is labelled as one.** "Were table 1's own ULS
value to stand in the platform's ratio, the SLS comparison would read −4.9 per cent" is arithmetically the same
statement as "the ULS row reads −4.9 per cent". Its only use is to put the benchmark's internal inconsistency in
kilonewtons (A1: 3,491 against an implied 2,751, a difference of 740 kN). It is not a correction and nothing is
adopted from it.

**Nothing was adopted.** No description was written, no comparison row changed, no value accepted. Drawing 0201
table 1 remains a SOFT benchmark (ADR-094).

## What to ask the designer — Q6

1. **Which SLS value governs at SB01 B1 and at both SB02 abutments** — drawing 0201 table 1 (2,791 / 2,713 /
   2,885) or report table 5-5 (3,515 / 3,281 / 3,281)? They differ by 12 to 21 per cent and the comparison
   reads −5.5 per cent on one and −25.0 per cent on the other. This single answer decides whether SB01 has a
   residual gap at all.
2. **Why is table 1's SLS value 700 kN higher at SB01 A1 than at B1 when its ULS value is 4,210 kN at both?**
   If A1's SLS figure covers a load case or a construction stage B1's does not, it is not the quantity the
   platform's in-service SLS envelope should be set against.
3. **Is table 1's SLS value at these abutments derived from the ULS value** rather than from an SLS analysis?
   4,210 / 1.2 = 3,508, which is 0.5 per cent from A1's 3,491. That is an observation about two numbers and is
   not evidence on its own — but it would explain a ratio of 1.206 on one row and 1.508 on its twin, and the
   designer can answer it in a word.

## Still open on our side after this

The SLS residue cannot be pursued further here: both candidate benchmarks are the designer's to settle, and the
only unmodelled items SB01's own description flags at both abutments — `curtain_wall` ("curtain wall above the
seat, 0302 / 0303 sections not read") and `backfill` — are **Missing — Flagged with no dimensions in the
description**, so neither can be bounded without drawing 0302. Those are data requests, not runs. If report
table 5-5 turns out to govern, the curtain wall becomes the first thing to dimension.

## Raw output

```
BENCHMARK INTERNAL CONSISTENCY — B12452  (projects/B12452/B12452.bridge.0.2.json)
   table 1's own ULS/SLS ratio against the platform's, at the governing pile HEAD (ADR-103).
   A ratio that does not match means the two sides are not the same quantity, whatever either is worth.

   support A
      drawing 0201 table 1   SLS    3,491   ULS    4,210   ULS/SLS 1.206
      platform (pile head)   SLS    2,617   ULS    4,004   ULS/SLS 1.530   (governing A01-11 / A01-11)
      ratio difference       -21.2 %  (the benchmark's internal ratio against the model's)
      comparison as it stands:  SLS -25.0 %   ULS -4.9 %
      DIAGNOSTIC, nothing adopted: were table 1's own ULS value to stand in the platform's ratio, its SLS would be 2,751 kN
      and the SLS comparison would read -4.9 % instead of -25.0 %.
      note recorded against table 1, verbatim: report table 5-5 gives SLS 3573 (A) / 3515 (B) kN for socket design (query)

   support B
      drawing 0201 table 1   SLS    2,791   ULS    4,210   ULS/SLS 1.508
      platform (pile head)   SLS    2,637   ULS    4,032   ULS/SLS 1.529   (governing B01-11 / B01-11)
      ratio difference       -1.3 %  (the benchmark's internal ratio against the model's)
      comparison as it stands:  SLS -5.5 %   ULS -4.2 %
      DIAGNOSTIC, nothing adopted: were table 1's own ULS value to stand in the platform's ratio, its SLS would be 2,753 kN
      and the SLS comparison would read -4.2 % instead of -5.5 %.
      note recorded against table 1, verbatim: report table 5-5 gives SLS 3573 (A) / 3515 (B) kN for socket design (query)

Nothing is adopted, no description is written and no comparison row is changed by this tool. Drawing 0201 table 1 remains a SOFT benchmark (ADR-094). Where the ratios disagree the comparison is not like for like, which is a question for the designer and not a licence to move a platform number.

BENCHMARK INTERNAL CONSISTENCY — B12453  (projects/B12453/B12453.bridge.0.2.json)
   table 1's own ULS/SLS ratio against the platform's, at the governing pile HEAD (ADR-103).
   A ratio that does not match means the two sides are not the same quantity, whatever either is worth.

   support A
      drawing 0201 table 1   SLS    2,713   ULS    3,524   ULS/SLS 1.299
      platform (pile head)   SLS    2,335   ULS    3,332   ULS/SLS 1.427   (governing A-01 / A-01)
      ratio difference       -9.0 %  (the benchmark's internal ratio against the model's)
      comparison as it stands:  SLS -13.9 %   ULS -5.5 %
      DIAGNOSTIC, nothing adopted: were table 1's own ULS value to stand in the platform's ratio, its SLS would be 2,469 kN
      and the SLS comparison would read -5.5 % instead of -13.9 %.
      note recorded against table 1, verbatim: report table 5-5 gives SLS 3281 kN for socket design (query)

   support B
      drawing 0201 table 1   SLS    2,885   ULS    3,524   ULS/SLS 1.221
      platform (pile head)   SLS    2,357   ULS    3,342   ULS/SLS 1.418   (governing B-03 / B-03)
      ratio difference       -13.9 %  (the benchmark's internal ratio against the model's)
      comparison as it stands:  SLS -18.3 %   ULS -5.2 %
      DIAGNOSTIC, nothing adopted: were table 1's own ULS value to stand in the platform's ratio, its SLS would be 2,485 kN
      and the SLS comparison would read -5.2 % instead of -18.3 %.
      note recorded against table 1, verbatim: report table 5-5 gives SLS 3281 kN for socket design (query)

Nothing is adopted, no description is written and no comparison row is changed by this tool. Drawing 0201 table 1 remains a SOFT benchmark (ADR-094). Where the ratios disagree the comparison is not like for like, which is a question for the designer and not a licence to move a platform number.

written: /tmp/claude-0/-home-claude-pdf2bim-platform/0fcfe4e8-e2e0-5b55-be84-78b1b72ff7d3/scratchpad/ratio_sb01_sb02.json
```

The permanent-load symmetry check (`tools/pier_pile_breakdown.py`, characteristic and unfactored):

```
description : projects/B12452/B12452.bridge.0.2.json
pile        : A01-11

load case                                             pile head N (kN)
----------------------------------------------------------------------
DLc self weight of every member                                  984.5
SDL all parts (-3,527 kN applied)                                281.9
----------------------------------------------------------------------
PERMANENT TOTAL (characteristic, unfactored)                   1,266.4



description : projects/B12452/B12452.bridge.0.2.json
pile        : B01-11

load case                                             pile head N (kN)
----------------------------------------------------------------------
DLc self weight of every member                                  985.6
SDL all parts (-3,527 kN applied)                                275.7
----------------------------------------------------------------------
PERMANENT TOTAL (characteristic, unfactored)                   1,261.3


```
