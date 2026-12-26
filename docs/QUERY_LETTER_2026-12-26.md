# Design queries — Sydney Gateway Stage 1 (SB01, SB02) and SB41 / SB42

**To:** the design engineer, RPT-000001 rev E / RPT-410001 rev D
**From:** BG&E
**Date:** 26 December 2026

Six questions, ordered so the cheapest to answer come first. **Four can be answered in a word or a sentence.**
Every figure quoted below is either printed on your drawings and report or produced by a tested run of our model;
none is an assumption of ours, and nothing in our model has been changed to suit any of your figures. Where our
figure differs from yours we are asking which quantity yours is, not asserting that ours is right.

---

## 1. Is drawing 0201 table 1 a **per-pile** value at the piers, as it is at the abutments? *(one word)*

At the abutments we have measured that it must be per pile: table 1 is given there per pile **range**, and on all
three ranges and both limit states a shared or whole-group reading is out by a factor of **2.6 to 4.6**, which is
not an interpretation but an impossibility. Worst-pile is the only reading of the right order.

At the piers we cannot tell. It matters because the two readings put our model on opposite sides of your value:

| Reading of table 1 at pier P2 | Our figure against your 6,223 kN |
|---|---|
| shared across the pier line | 5,883 to 6,731 kN, **−5.5 % to +8.2 %** |
| worst pile | 8,543 to 9,307 kN, **+37 % to +50 %** |

If it is per pile, we have a real over-read at the piers to explain and we will pursue it. If it is a pier-line
value, the difference is a like-for-like scope difference and there is nothing to chase. **Yes or no is enough.**

---

## 2. Which SLS pile value governs at SB01 abutment B1 and at both SB02 abutments — **drawing 0201 table 1, or your report table 5-5**? *(one line)*

Your two documents give different values for what appears to be the same quantity:

| | drawing 0201 table 1, SLS | report table 5-5, SLS | difference |
|---|---|---|---|
| SB01 A1 | 3,491 kN | 3,573 kN | −2.3 % |
| SB01 B1 | 2,791 kN | 3,515 kN | **−20.6 %** |
| SB02 A2 | 2,713 kN | 3,281 kN | **−17.3 %** |
| SB02 B2 | 2,885 kN | 3,281 kN | **−12.1 %** |

Our figure reads **−5.5 %** against one and **−25.0 %** against the other at SB01 B1, so this single answer decides
whether SB01 has a residual difference at all. Against report table 5-5 our model under-reads by a consistent
**25 to 29 % at all four abutments**; against the drawing it under-reads by 25.0 % at one abutment and 5.5 % at its
twin.

**Two observations on your own numbers that prompted the question**, offered as the reason we are asking rather
than as any claim about which is right:

- Table 1's **ULS** value is **4,210 kN at both SB01 abutments** and its ULS moments differ by 6 kNm (1,771 /
  1,765) — the drawing treats A1 and B1 as the same structure. Its **SLS** values differ by **700 kN (25.1 %)**.
  Our model's own ULS/SLS ratio is 1.530 at A1 and 1.529 at B1, and its permanent load path at the two abutments
  is symmetric to **0.4 %** (characteristic permanent pile-head axial 1,266.4 kN against 1,261.3 kN).
- 4,210 / 1.2 = 3,508, which is 0.5 % from A1's 3,491. **Is table 1's SLS value at these abutments derived from
  the ULS value rather than from an SLS analysis?** That is an observation about two numbers and is not evidence
  on its own, but it would account for a ULS/SLS ratio of 1.206 on one row and 1.508 on its twin, and it can be
  answered in a word.

---

## 3. Does **your** table 1 pile value include the abutment above the sill, and the fill bearing on it? *(one line, plus one dimension)*

Our integrated model carries the abutment sill at the pile heads and nothing above it. At the six Sydney Gateway
abutments of SB41 and SB42 your bearing seats sit **4.96 to 6.11 m above the top of that sill** — five to six
metres of column extension and headstock that is in neither our model nor our comparison. At SB01 and SB02 the
seat sits on the sill (SB01's seats are 0.53 m *below* its sill top) and there is nothing above it.

That difference tracks the comparison exactly, which is why we think it is the right thing to ask about: at ULS,
the six abutments with structure above the sill read **−13.6 % to −38.3 %** against table 1, and SB01 and SB02,
which have none, read **−4.2 % to −5.5 %**.

Three things would let us close it rather than bound it:

a. **The abutment sill length and section** on each of the six. `headstock.length` is not dimensioned on any sheet
   in the set we hold, so we cannot total the weight above the sill and will not assume the dimension. **This is
   the one input that turns a bound into a number.**
b. **Does the reinforced soil wall carry its own fill on its reinforcement layers, or does fill bear on the buried
   abutment sill?** The column extensions are certain either way but are only 4 to 14 % of the difference; fill on
   the sill would carry 35 to 86 % of it. This decides whether the large term exists at all.
c. **Does your table 1 value include that structure and that fill?** If it does and ours does not, most of the
   abutment difference is a completeness difference of exactly the kind we have already closed at the piers.

We have not added any of it to our comparison, because whether the fill bears on the sill is conditional on a
construction detail we do not hold.

---

## 4. Which table carries the **in-service SLS concrete soffit tensile stress** at mid-span of SB42 girder 42-S1-05? *(one line)*

We read **3.15 MPa from table 4-30** as a concrete soffit tensile stress and compare it against a limit of
3.16 MPa, which is exactly 0.5 √40 — Cl 8.6.2.1 with bonded tendons at ≤ 200 mm. Our model gives **7.13 MPa** at
the same location, an exceedance of 3.97 MPa.

Your wording does not support our reading: you describe **table 4-28** as a *steel stress increment, SLS at
transfer*, and the text before **table 4-30** as *ULS*. So either we have been comparing the wrong quantity
throughout, or the exceedance has no explanation — and the first is much the likelier, because every other row on
this bridge agrees within a few per cent while this one differs by +180 %.

Everything on our side is exhausted and measured, so no further run of ours can touch this:

| Candidate | Measured | Verdict |
|---|---|---|
| the limit | 0.5 √ min(f'c 60, f'cp 40) = 3.162 MPa | settled, from your clause |
| the combination | your PE + Transient + 0.7 Thermal = 98.9 % of our envelope | ruled out |
| the prestress losses | whole sensitivity band worth 0.894 MPa at the soffit | ruled out |
| the total depth | your 1,745 vs our 1,800 mm, same 1,515 mm girder | ruled out — a shallower section makes it **worse** |
| the staging split | your convention confirmed as ours (21 Dec) | withdrawn |

**If 4-30 is not an in-service SLS soffit stress, please say which table is — or that none is.** Either answer
closes this; no number of ours changes on it.

---

## 5. Which **f'cp** applies at transfer on SB41 EB girder 41A-S3-04? *(one line — and it is a pass/fail)*

Our transfer compression is **22.46 MPa** and does **not** move with your answer. The limit straddles it:

| Basis | Limit | Utilisation | Outcome |
|---|---|---|---|
| drawing 0700's f'cp 35 | 21.00 MPa | **1.070** | the girder **fails** transfer |
| report table 4-32's implied 40 | 24.00 MPa | 0.936 | the girder passes |

One of three things is true: the drawing's 35 is superseded, table 4-32's 24 MPa was taken at the wrong strength,
or the girder is genuinely marginal at transfer. We are not able to choose between them and will not.

---

## 6. Where do **fpb 1,695 MPa and E 205 GPa** come from? *(one line)*

Your model carries those values for the 15.7 mm strand; report table 2-3 gives **1,860 MPa and 195 GPa** for the
same strand, and the drawings agree with the report. The difference is worth about **−2 %** on flexural capacity.
We have adopted neither — we would like to know which is the intended basis, and whether 1,695 / 205 is a
different product or a different edition.

---

## What we are not asking

None of the above asks you to agree with a number of ours. Where our figure differs from yours we have left our
figure alone and raised the question instead; no value in our model has been changed to match any figure in your
report or on your drawings, and nothing above is adopted pending your answers.

**Supporting detail**, if any of it is wanted: `docs/T10_SB01_ABUTMENT.md` (question 2),
`docs/A10_ABUTMENT_STACK.md` (question 3), `docs/DESIGNER_QUERIES.md` Q3–Q6 (questions 2, 3, 4).
