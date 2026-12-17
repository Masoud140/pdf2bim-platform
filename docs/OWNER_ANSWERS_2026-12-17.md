# Owner's answers, 2026-12-17

Returned in the item list issued the same day, with screen captures of the code clauses and of the design file,
plus `Loads_for_SB42_ASBD_Export.rtf` (his SB42 load export). This file records what each answer settles, what it
changes, and what is still open. Nothing here has been applied to a platform number yet: each change is listed with
the action it belongs to.

---

## 1. SLS: the combination and the 3.16 MPa limit (Q3 / A08) — **ANSWERED, and the limit is now derived**

**His answer:** check SLS cracking to **AS 5100.5:2017 Clause 8.6.2.1** (screen capture supplied, together with
Table 8.6.2.1 and Clause 8.6 / Tables 8.6.1(A) and (B) for the reinforced case). He also confirms **f'cp is the
compressive strength of the concrete at transfer**, and supplied his software's SLS combination list:
**"PE + Transient + 0.7 Thermal"**, with the alternative "PE + 0.7 Transient + Thermal".

**Clause 8.6.2.1, as supplied:** flexural cracking in a prestressed beam is controlled if, under SLS load
combinations, the maximum concrete tensile stress does not exceed **0.25√f'c and 0.25√f'cp**; or, if it is exceeded,
by providing reinforcement or bonded tendons near the tensile face at a spacing not over 200 mm **and** limiting
either (a) the maximum flexural tensile stress under the SLS combination, including transfer, to **0.5√f'c and
0.5√f'cp**, or (b) the increment in steel stress to Table 8.6.2.1.

**What that settles.** The report's limit is the clause 8.6.2.1(a) branch, not the deemed-to-comply one:

| Limit in the report | 0.5√f'c or 0.5√f'cp with | Check |
|---|---|---|
| **3.16 MPa** (tables 4-30, 4-32) | f' = 40 MPa | 0.5 × √40 = **3.1623** |
| **3.06 MPa** (table 4-28, SB41 WB) | f' = 37.5 MPa | 0.5 × √37.5 = **3.0619** |
| (the deemed-to-comply limit would be) | 0.25 × √40 | 1.58 MPa — not what the report uses |

So the limit is **0.5√(the lesser of f'c and f'cp)**, it varies girder by girder with that strength, and the report's
two different values fall straight out of it. That is the whole of question (b), closed arithmetically rather than
by assertion.

**Still to do (ours):** implement the limit as 0.5√min(f'c, f'cp) with the clause cited, including the 200 mm
spacing precondition and the alternative steel-stress check, and re-run the SLS comparison on all five bridges with
the combination above. Until the licensed code is in hand the entry stays code-extracted, but it is now extracted
from the clause itself rather than inferred.

**Still open:** which f'cp applies at transfer on SB41 EB, where table 4-32's 24 MPa is 0.6 × 40 while drawing 0700
gives f'cp = 35. His note that f'cp is the transfer strength narrows it but does not decide which value his table
used.

## 2. SB02 girder reinforcement (A17) — **SUPPLIED**

Section supplied showing, from the soffit up: **G3 1-N28-S-EF at 65**, **G4 1-N24-S-EF at 165**, **G5 1-N28-S-EF at
265** (100 typical between levels), **G6** at the trough bottom, **G7 1-N16-S-150EF** in the webs, **G8 2-N16-V-150**
and **G9 / G10 'n'-N12-S** in the top flanges at 4 equal spaces, **30 cover**.

**Owner instruction:** *"for now use this as a typical reinforcement for all cases"*, and *"we need to check girder
shear and torsion at the ends too — in this example G8 is important; Super-Ts and planks have a solid section at the
ends for that reason."*

**Flag, deliberately recorded:** the sheet number is not legible in the supplied crop. It is taken as DRG-0655
because that is the sheet the question asked for; the bars go into B12453 as Direct on that basis, and this note is
the provenance. Applying the same section to other bridges is an **owner decision**, not an extraction, and is
tagged Model with this file cited — not Direct.

## 3. Licensed codes (gate 1) — **COMING**

*"I will provide codes in a folder, just remind me."* Until the folder arrives the 63 standards entries stay
`code-extracted-unverified`. The clause captures supplied today are enough to extract clause 8.6.2.1 properly, and
that one will carry its clause reference.

## 4. SB42 shear (Q2 / A07) — **THE REPORT'S 1,716 kN IS SUPERSEDED**

His design file's shear diagram for span 1 (31.283 m) gives a **design shear of 1,923.8 kN** at the girder end, with
the maximum allowable 13,259 kN at the solid end dropping to 3,000 kN, and the shear resistance with nominal links
running 1,107 to 3,370 kN. His comment: *"probably 1,716 kN is not an updated number."*

**Effect on the comparison:** the platform's 2,404 kN at the girder end is **+25.0 % against 1,923.8 kN**, not
+40.1 % against 1,716. The gap roughly halves and the remaining difference is of the same order as the other four
bridges' spread. A07 is re-based on the new figure; the arc-offset and critical-section explanations stay ruled out.

## 5. Prestress losses and relaxation (A09 / A25) — **DIRECTION GIVEN**

*"For relaxation, regardless of what the engineer has done, use the code AS 5100.5. This code has been updated
recently and the old design example we have used the old code."*

**What this means for the comparison:** the engineer's figures are not the target. The platform follows the current
code, and where his model differs, that is recorded as a difference in his basis, not a platform error. This
re-frames A25: the ~9 percentage points between his SB01 (27 % loss) and his SB41 EB (18 % loss) no longer need an
answer from him before we proceed — the platform uses the code either way.

**Ours:** confirm the platform's relaxation model against the current AS 5100.5 clause once the code folder arrives,
and record which edition each benchmark's design was produced under.

## 6. Pier piles and soil springs (A23 / A13) — **ANSWERED, with an instruction**

*"They should consider HLP400 on the pile as this bridge. Regarding pile load, we miss a very important step and
that's soil spring values along the piles, for all bridges. For now we can assume reasonable values, but later we
need to ask for soil geotech information at each location for piles and along the piles."*

- **HLP400 is on the pier** — so the platform including it is right, and that part of A23 is settled.
- **Soil springs:** assuming reasonable values for now is authorised, and the result must stay flagged. They are
  already D-1 Assumed, so nothing changes today except that the assumption is now owner-approved rather than
  AI-proposed, and A13 stays open as a data request.
- **Not answered:** whether drawing 0201 table 1's per-pile value is a shared pier-line reaction or a worst-pile
  value. That was the question the arithmetic reduced to, and it is still the one thing that would close the pier
  pile rows. Carried in A23.

## 7. SB42 load factors and live-load distribution (D4 / A20) — **SUPPLIED, and it explains the SDL difference**

From `Loads_for_SB42_ASBD_Export.rtf` (his ASBD export):

| Compilation | Load case | γ | k | ALF | DLA | Total |
|---|---|---|---|---|---|---|
| C1 SDL **ULS** | Barrier | 1.2 | 1.0 | | | **1.2** |
| | Asphalt | 2.0 | 1.0 | | | **2.0** |
| | Footpath | 1.2 | 1.0 | | | 1.2 |
| | Wind 35 m/s | 1.0 | 1.0 | | | 1.0 |
| C2 SDL **SLS** | Barrier | 1.0 | 1.0 | | | 1.0 |
| | Asphalt | 1.3 | 1.0 | | | 1.3 |
| | Footpath | 1.0 | 1.0 | | | 1.0 |
| C3 girder My sagging **ULS** | **HLP400 alone** | 1.8 | 1.0 | 1.0 | 1.1 | **1.98** |
| C4 girder My sagging **SLS** | HLP400 | 1.0 | 1.0 | 1.0 | 1.1 | 1.1 |
| | Service Live Load | 1.0 | 0.7 | 0.5 | 1.0 | 0.35 |

Two things fall out, both of which the comparison has been chasing for weeks:

1. **The SDL difference is a factor difference, not a weight difference.** He factors the **barrier at 1.2** and the
   **asphalt at 2.0**; the platform puts barriers, surfacing and the haunch all in SDLp at **2.0**. That is exactly
   the "his SDL is about 1.7 to 1.8 times ours" pattern recorded in A20 / A21, and it is a definition, not an error
   on either side. It also bears directly on A04: the haunch question is one instance of a broader split in how
   permanent loads are factored.
2. **His girder ULS live load is HLP400 alone**, 4,000 kN with 1.8 m bogie separation and DLA 0.1, factored 1.98.
   The "Service Live Load" in his model is a **2.2 kN walkway point load**, and his lane loads are
   "SM1600/Walkway" at a walkway intensity of 3.69 kN/m². The platform instead envelopes M1600, S1600 and HLP400
   over five design lanes with the accompanying-lane factors. These are not the same live load model, which is why
   the live-load lines have never agreed.

**Ours, next:** compare case by case on his basis — HLP400 at 1.98 against the platform's HLP400 — rather than
platform envelope against his envelope. Note the platform's HLP ULS factor from the standards data is **1.5**
against his **1.8 × 1.1**; that difference alone is worth about 32 % on the HLP line and needs checking against the
clause when the code arrives.

## 8. SB43 — **OUT OF SCOPE for now**

*"Delete this one from this research. We are not looking at this one at this stage."* SB43 (B12468) is removed from
the current work. The consequence is recorded rather than buried: the example set is now **Super-T only**, so
nothing learned from it is yet shown to generalise to another member type. The radial code path and the survey stay
in the repository, unused.

## 9. Merge to main — **AUTHORISED**

*"Merge now, but keep all of the work before that so we have a backup. Also upload all of the work we have done on
GitHub and update our review platform."* Done the same day; see `CHANGELOG.md` and the backup refs recorded there.

## 10. Optimisation objective and cost basis — **ASK LATER**

Both deferred by the owner. P8.5 and the estimating side of P9 stay gated, as planned.
