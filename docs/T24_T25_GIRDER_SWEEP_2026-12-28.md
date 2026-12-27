# T24 / T25 — the sweep extended to the girder rows, and P9.2's output acted on (2026-12-28)

**Runs:** `python3 tools/checker_sweep.py --write` and `python3 tools/auditor.py --write`. No bridge built, both
well inside the 600 s ceiling. Decisions: **ADR-118**.

## T24 — the girder capacity rows

### The route, and what makes it independent

The platform's φMu comes from a strain-compatibility engine over the section library. The new route
`phimu_approximate_method` reaches the same quantity by **AS 5100.5 Cl 8.1.8's approximate method** — a
rectangular stress block in the deck slab and the tendon stress at ultimate from a closed form — reading the
strand pattern, girder depth, slab thickness, deck f'c, strand area and fpb from the description. It imports no
section library, builds no model and runs no solver. `tools/phimu_hand_check.py` already did exactly this once,
by hand, on SB42 42-S1-05; the route is that check made repeatable.

**Two things it is not, and both are printed in its own workings rather than buried here:**

1. **It is not independent of the platform's flange idealisation.** The approximate method needs an effective
   deck width and **no description in this set records one** — `top_flange_width` is Missing-Flagged throughout.
   The route takes the **girder spacing** from the description's own line offsets, which is ADR-021's grillage
   idealisation, and says so. Inventing a width would be worse; refusing everywhere would check nothing.
2. **It refuses on an edge girder**, where the effective flange is half the spacing plus the deck overhang and
   the overhang needs `edge_flange_setback` — Missing-Flagged on all five bridges (only BR13A records it, as 0).

### The verdict is WITHHELD on every one of these rows, deliberately

Two different **methods** are being compared, not one quantity reproduced. Two methods legitimately differ by
more than an arithmetic reproduction does, and **what counts as agreement between them is an engineering
judgement**. So the claim carries no agreement band: the difference is computed and printed and no AGREE or
DISAGREE is stated. `VERIFICATION_STRATEGY.md` §4 already says a tolerance becomes a gate only once a person has
reviewed it, and ADR-005 says an AI may not accept its own assumption. **Choosing a band so that a check passes
is the same defect as changing a number to suit a report.**

### Result: 1 of 6 recorded capacities is reachable at all, and the refusals are the finding

| bridge | girder | platform, recorded | approximate method | difference | |
|---|---|---|---|---|---|
| SB01 | **G01-02** | 14,486 kNm | **14,793 kNm** | **+2.12 %** | no band set — verdict withheld |
| SB02 | G02-02 | 14,002 kNm | refused | — | no haunch recorded for this girder type |
| SB41 WB | 41B-S1-09 | 15,117 kNm | refused | — | edge girder (last of 9) |
| SB41 WB cont | 41B-S1-09 | 15,505 kNm | refused | — | edge girder (last of 9) |
| SB41 EB | 41A-S3-04 | 11,852 kNm | refused | — | edge girder (last of 4) |
| SB42 | 42-S1-05 | 13,484 kNm | refused | — | edge girder (last of 5) |

**The pattern is worth seeing: four of the six benchmarked girders are the EDGE girder of their bridge.** The
edge girder is the one whose effective flange neither this route nor the description can give without
`edge_flange_setback`, and that field is Missing-Flagged on every bridge in the set.

**What that does and does not say.** It says the independent route cannot reach those four rows. It does **not**
say the platform's own φMu for them is wrong: the platform builds an edge girder's flange from the deck edge
geometry in P1, which is a different path from this route's. **Whether the platform's edge-girder flange
ultimately rests on a proposed value for `edge_flange_setback` is a separate question this sweep does not
answer**, and it is the named next step rather than a claim.

On the one reachable row the two methods are **2.12 %** apart, with the approximate method **higher**. For
comparison, the single hand check already in the record (SB42 42-S1-05, `b` 2.4 m by hand) read **2.4 % lower**
than the platform. Neither is a verdict.

## T25 — acting on P9.2's output: 39 flags became 12

The audit's 39 flagged rows were a list nobody could act on. Two refinements, each with a negative test beside it
so neither can become a rubber stamp:

1. **A row whose own note states what was done about its mismatch is classified RESOLVED, never suppressed.** The
   bar is two-part: the note must use a word of resolution **and** cite a decision by number. A word alone does
   not resolve it; a citation alone does not either; and *"raised with the designer as Q1"* does not — **being
   asked is not being answered.** A resolved flag stays in the audit with its resolution attached, so the
   resolution can be checked rather than trusted.
2. **A preamble clause carrying its own exception does not flag a row that satisfies it.** SB02's preamble reads
   *"...the critical element over the three bridges **unless marked per abutment**"*, and its pile rows are
   marked per abutment. Flagging those was crying wolf. The exception counts only where a content word of it
   appears in the row's own item, so a vague *"unless stated otherwise"* cancels nothing.

**39 → 12 open flags, 23 resolved in the record**, and the 12 are three questions, not twelve:

| rows | class | the question |
|---|---|---|
| **5 — SB01** girder M\*, SLS moment, shear, φMu and the bearing row | `population` | The report's values are the critical element over SB01 / SB02 / SB03. **ADR-092 already settled this for table 4-6's ULS M\*** (SB01's G01-01 is the set's critical girder, −2.1 %) — but SB01's own rows cite no decision, while SB02's row does. The other four rows carry the same scope question for tables 4-4, 4-6 shear and 4-10, where it has **not** been measured. |
| **2 — SB41 WB** "largest of the bridge" | `member` | The benchmark names 41B-S1-09 and the platform row is 41B-S1-01. The record answers this in the report **body** — 41B-S1-01 carries a 3.9 m overhang that does not exist, so compare girder 09 — but not on the row, so the row still flags. |
| **5 — the pier rows** across SB41 EB / WB and SB42 | `aggregation` | Per-pile or shared, which is **Q1 / A23** and already question 1 of the unsent query letter. The auditor reached it from the record without being told. |

**Nothing was changed in any comparison report.** Two of the three groups would be closed by a cross-reference on
a published row — the SB01 ULS M\* row to ADR-092, and the SB41 WB row to its own report body — and editing a
published benchmark row is a deliberate act, not a tidy-up. **That is the one recommendation this run leaves for
the engineer**, and it changes no number.

## What is still not swept

Girder **M\***, **V\***, SLS stresses, bearing reactions and pile moments. Each needs its own independent route
and none exists. M\* and V\* cannot be reached without building a model, which the 600 s ceiling will not admit
by design; the SLS stress decomposition in `tools/sls_stress_split.py` reproduces the platform's figure exactly
and so is **not** independent of it.
