# Standing register — the questions only the designer can settle

**Created 2026-12-31 (ADR-127).** Owner instruction the same day: *"I am tired of repeating same circle."*

This file exists to **stop the daily list re-issuing the same unanswerable items every morning.** Three of them
had been re-issued for between two and twelve consecutive days, each time with the same figures, because the
daily list treats "open" as "must appear today". That is the circle. An item here is not forgotten and not
closed: it is **parked, with everything needed to answer it in one place**, and the daily list carries a single
line pointing at this file instead of restating them.

**Rules for this file**

- An item moves here when every measurement on the platform's side is exhausted and the only thing left is a
  definition, a figure or a judgement that is the designer's. It does **not** move here to get it off the list.
- Nothing here is assumed in the meantime. `tools/query_register.py` refuses AI acceptance (ADR-005), ADR-101 is
  the evidence for why that gate exists, and every platform row affected stays on its **conservative** reading.
- An item leaves here only when the designer answers it. The answer is recorded as a decision with him named as
  its approver.
- **The platform does not wait on any of these.** Where an item blocked a stage, the stage either proceeds on a
  provisional restatement that relaxes nothing — as P8.3 now does under ADR-125 — or the limitation is carried in
  full and stated on every output. Blocking is no longer a state this project enters.

---

## S-1 — P8.3's acceptance test (was T32 / T17)

**State: ANSWERED PROVISIONALLY BY THE PLATFORM, 2026-12-31, and no longer blocking anything.**

Restated by **ADR-125** as *the platform's design must be no less conservative than the engineers' on every check
the platform can evaluate*, in place of membership of the feasible set. Chosen because it is the only one of the
three recorded options that **relaxes nothing**: a candidate failing any evaluated check is still never feasible.

**What is still the designer's:** confirming that restatement, or replacing it. One sentence. Until then the test
is marked provisional on every output that uses it, and P8.3 and P9.4 are built and running on it.

**What changed the ground under this question on 2026-12-31 (ADR-125 finding 2).** Every statement of this item
for five days said the engineers' own girders fail a platform check on *two* of the five bridges. Reading the
committed `girder_checks` records gives **four**, on the transfer compression check alone — SB01 **1.09** (14 of
14 girders), SB02 **1.10** (4 of 4), SB41 WB **1.23** (18 of 18), SB41 EB **1.07** (4 of 4), SB42 0.97 (0 of 5).
**40 of 45 girders.** The bridge that was named, SB41 EB, is the mildest of the four; **SB41 WB at 1.23 is the
worst and had never been named.** Membership was therefore further out of reach than the question ever said.

---

## S-2 — Pier pile table 1: shared across the pier line, or per pile? (was T5, action A23)

**State: open, with the platform on the conservative reading. Two minutes of the designer's time.**

- At the **abutments** it can only be per-pile: the A10 runs tested the same table on three pile ranges and a
  shared or total reading is out by a factor of **2.6 to 4.6** on every one — an impossibility, not an
  interpretation.
- At the **pier** it is unsettled, and the two readings are far apart:
  - **shared**: permanent 5,096 kN plus a shared live part gives **5,883–6,731 kN** against the drawing's
    **6,223** — agreement within **−5.5 % to +8.2 %**;
  - **worst-pile**: **8,543–9,307 kN**, or **+37 % to +50 %**.
- **The rows stay on worst-pile**, the conservative reading, until he answers. A shared answer makes the pier pile
  overshoot *ours to fix* rather than a gap to report.
- P9.2 reached this same question independently from the record, on five pier rows across three bridges.
- **Bears directly on it (T29, ADR-124):** the two pier pile rows in the committed B12459 table were never
  re-issued on the head reading — ADR-103 covered the 28 abutment rows only — and whether they should be is
  exactly this question.

---

## S-3 — SB42 report table 4-30: is 3.15 MPa a concrete soffit tensile stress, and under which combination? (was T7 / Q4b, action A08)

**State: open, twelfth day, and every modelling candidate on the platform's side is measured and exhausted.**

The limit beside it, 3.16, is exactly 0.5 √40 — a Cl 8.6.2.1 **serviceability** cracking limit, which is what the
platform compares against. But the text before that table describes **ULS** combinations, and a concrete tensile
stress is not normally checked at ULS. So either:

1. **4-30 is an SLS concrete stress table** and the ULS sentence belongs to a neighbouring one. The platform is
   then comparing the right quantity, and the **3.966 MPa exceedance has no remaining explanation** and becomes a
   genuine open engineering question on a built bridge; or
2. **4-30 is not a concrete soffit stress at all**, in which case A08 has been comparing the wrong quantity
   throughout and the −112 % to +218 % spread is not a gap.

Case 2 is the more likely reading of a +180 % difference on one row while every other row on that bridge agrees
within a few per cent — **but it is his to state and not ours to assume.**

**Exhausted on our side, each measured:** the limit (settled, 12/12), the combination (98.9 % of ours, ruled out),
the losses (whole band worth 0.894 MPa, ruled out), the total depth (worth +0.67 to +0.76 **the wrong way**,
10/10), the staging split (withdrawn — his convention is ours). **After T28 this row can never be checked
independently of the platform**, because `tools/sls_stress_split.py` reproduces the platform's own figure exactly.
No platform number changes either way.

---

## S-4 — gate 1: the licensed AS 5100 folder

**State: closed as permanently unanswered (ADR-114), and the consequence is carried in full rather than waiting.**

No licensed copy has been supplied and **no conservative default substitutes for a verified clause** — a
substituted factor would be the invented value ADR-001 forbids. Every shipped standards entry is
`code-extracted-unverified`; not one is approved, checked, or names an authorised source.

**Standing consequence, not a pending question:** the platform makes **no compliance claim** about any of the five
bridges, about any decision the P8.2 constraint model binds, or about anything P8.3 or P9.4 produces. Every output
keeps **preliminary — not for construction**, pinned by four assertions in `tests/standards/test_standards.py`.

---

## S-5 — the strand property: fpb 1,695 MPa / E 205 GPa against the report's 1,860 / 195 (action A18)

**State: open, not adopted, worth about −2 % on capacity.** Two sources for the same 15.7 mm strand. The platform
carries the drawings' 1,860 / 195. Which one it should carry is his.

---

## S-6 — A14: which creep and shrinkage model was the 60 mm hog computed on? (action A14)

**State: open and exhaustively bounded on our side since 25 December (ADR-104).** 432 runs per girder; the unknown
inputs cannot reach drawing 109201 Table 1's hog **even all at once**. Guarded since T30 (ADR-122): the
`age_deck_cast` admissibility rule was seeded out of the single-input band and **all 15 assertions passed with the
defect present** — it would have read 67.0 mm against the drawing's 60 (+11.6 %) in place of the admissible 84.6
(+41.0), and **A14 would have looked nearly closed**. Now pinned.

> **The `actions` dataset row for A14 is still stale** and has been for three days: it reads kind *Ours — can run
> now*, status *Part done*, and it is neither. It should read **Needs the designer**.

---

## S-7 — the girder aggregate size: the drawings name a specification, not a number (action A26, was T36)

**State: open, new 2027-01-01, and the extraction is exhausted on the platform's side.**

T36 had been carried as *"the cheapest item on the whole list — one Direct value from the drawings, 30 minutes"*.
**It is not on the drawings.** All nine committed descriptions were read on 1 January:

| Project | `design.girder_options.aggregate_size` |
|---|---|
| B12459-S1, B12459-S2 | **Missing — Flagged**, note *"0700 refers to TfNSW B80; no number on the drawings"* |
| B12460-S1, S2, S3, S4 | **Missing — Flagged**, note *"0700: 'MINIMUM AGGREGATE SIZE IN ACCORDANCE WITH TfNSW SPECIFICATION D&C B80' — no number on the drawings (shear / torsion needs it)"* |
| **B12452 (SB01)** | **no entry at all** — not even a flag, on the one bridge the first design run was made on |
| B12626 | 14 mm, **Direct** — a different bridge |
| BR13A | 20 mm, **Assumed** — a different bridge |

- Drawing 0700 names **TfNSW D&C B80**. Reading a number out of that specification and recording it as extracted
  is exactly what the project's extraction rule forbids, and copying B12626's 14 mm across is the cross-project
  reuse the same rule forbids. **Neither will be done.**
- **Consequence, carried in full on every output:** the shear and torsion check is reported
  *not evaluated* on **every** design candidate of **every** design run, so a candidate that passes everything
  else still has an unchecked check. It is one of the 11 queries on the first design artefact.
- **What is his:** the aggregate size, or the B80 clause it comes from. One value.
- **What stayed ours and is done separately:** recording B12452's absent entry as Missing — Flagged against 0700,
  so the artefact's query points at a sheet rather than at nothing.

---

## What the platform does while these are open

| Item | What it blocked | What happens now instead |
|---|---|---|
| S-1 | P8.3, and P9.4 behind it | **Built and running** on ADR-125's provisional restatement, marked provisional |
| S-2 | nothing | pier pile rows stay on the conservative worst-pile reading |
| S-3 | nothing | the SB42 SLS row is reported as a measured difference with its cause unresolved |
| S-4 | every compliance claim | the limitation is stated on every output, permanently |
| S-5 | nothing | the drawings' values are carried |
| S-6 | nothing | the band is published and the drawing's figure sits outside it |
| S-7 | nothing | shear and torsion reported **not evaluated** on every design candidate, stated on every output |
