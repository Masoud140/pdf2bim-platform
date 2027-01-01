# Gap register — addendum and corrections, 2026-12-31

**Why this file exists.** The gap-closure register (`actions`, 25 rows A01–A25) lives **only** in the status
dashboard and has no source in this repository. That is a defect in its own right: the project's own rule is that
*the GitHub repository is the authoritative record of progress, implementation, decisions and tests*, and a
register that exists only in a dashboard goes stale without anyone noticing. **A14 has read the wrong `kind` and
`status` for six days** while a note beside the dataset said so — which is exactly the failure mode.

Until the `actions` dataset is regenerated from a source in this repository, **this file is authoritative for the
entries below** and the dataset's note points here.

---

## A26 — NEW. The transfer compression check exceeds on 40 of 45 built girders, across four of the five bridges

| | |
|---|---|
| **Gap** | Transfer compression u > 1 on the engineers' own girders: SB01 **1.09** (14 of 14), SB02 **1.10** (4 of 4), SB41 WB **1.23** (18 of 18), SB41 EB **1.07** (4 of 4), SB42 0.97 (0 of 5) |
| **Kind** | Ours — can run now |
| **Status** | **Open. Highest-value engineering item on the platform's side.** |
| **Raised by** | ADR-125 finding 2 and ADR-126 finding 1, 2026-12-31 |

**What is measured.** The figures above are read out of the **committed** `projects/*/model/*.girder_checks.md`
files, not recomputed; `pdf2bim/design/engine.py` independently reproduces SB01's **1.0901** against the committed
1.09. **No number was moved to produce them.**

**Why it is the highest-value item.** On SB01 G01-01 — the one girder taken through the full check set by the
first P9.4 run — **transfer compression is the only failure.** Beside it: SLS stress 0.679, SLS with thermal
0.079, ULS bending 0.887, placement cover 0.836, minimum strength ok, debonding ok, development ok. A check that
a whole fleet of built girders fails, while every other check on those girders passes, is far more likely to be a
**platform-side modelling or input question** than a fleet of overstressed girders. Until it is settled, P8.3
cannot return a non-empty feasible set on four of the five bridges, so it sits on the stage's critical path.

**Candidates, none tested and none adopted:**

1. the **f'cp used at transfer** against the drawing's own (ADR-110 already records a related question on SB41 EB:
   table 4-32's 24 = 0.6 × 40 against drawing 0700's 35);
2. the **k interpolation** between 0.5 (uniform) and 0.6 (triangular) on the face-stress ratio —
   `prestress_checks._transfer` interpolates linearly on `lo/hi`, and the clause behind it is
   `AS5100.5:transfer:compression_limit`, **unverified** like every other entry (gate 1);
3. the **transfer support positions** — the check is run with the girder on its bearings from the losses
   analysis, and a girder lifted at different points at transfer has a different self-weight relief;
4. **ADR-110's +2 % capacity overstatement**, which stands on every capacity comparison.

**What would close it.** Two independent routes to the same transfer stress on one girder — the pattern that has
caught every selection error in this project (plan §2 rows 1, 7). Not a tolerance, and not a relaxed limit.

**What must NOT close it.** Adjusting the limit, the k interpolation or f'cp so the built girders pass. That is
ADR-090's defect and ADR-114's reason for holding the stage in the first place.

---

## A27 — NEW. The SB41 WB SLS soffit row is stale and the cause is not attributed

| | |
|---|---|
| **Gap** | Committed table and preamble read **9.72 MPa (+217.8 %)**; the current code on the current description gives **7.23 (+136.3 %)** — same girder, same combination row, same unchanged Ms\* 7,036 kNm |
| **Kind** | Ours — can run now |
| **Status** | Open. **Not attempted on 31 December** |
| **Raised by** | ADR-124 finding 1 (T29), carried as T33 |

The φMu row on that same girder **was** re-run and recorded by hand on 16 December, and the T29 re-run reproduces
that hand figure exactly — so a change reached the record for capacity and **not** for the SLS stress beside it.

**Three candidates, no evidence yet which:** the girder bars added under A17, the development-length cap, or
ADR-115's selection fix. **Method:** re-run the stress on the description as it stood at each of those three
commits and read which one moves it; `tools/sls_stress_split.py` decomposes the figure term by term and is pinned
7/7, so the derivation is readable rather than inferred.

**Why it was not done on 31 December:** three commits means three envelopes at ~10 min each plus girder checks —
hours, not minutes. **Do T34 first** (below): re-running a writer in place currently destroys the record.

**Outcome required:** an attribution, then a corrected row **with its cause named**. Not a quietly updated figure.

---

## A14 — CORRECTION, outstanding for six days

The dataset row reads **kind** *Ours — can run now*, **status** *Part done*. **It is neither.**

A14 left the platform's side on **25 December** (ADR-104, `docs/A14_HOG_BAND.md`,
`tests/design/test_hog_stack_bound.py` 18/18), bounded **exhaustively** at 432 runs per girder, and the unknown
inputs cannot reach drawing 109201 Table 1's hog **even all at once**.

- **kind** should read **Needs the designer**
- **status** should read **Open — bounded exhaustively, waiting on the designer**
- the question left is **which creep and shrinkage model the 60 mm was computed on** — now **S-6** in
  `docs/STANDING_DESIGNER_REGISTER.md`

Guarded since T30 (ADR-122): the `age_deck_cast` admissibility rule was seeded out of the single-input band and
**all 15 assertions passed with the defect present** — it would have read 67.0 mm against the drawing's 60
(+11.6 %) in place of the admissible 84.6 (+41.0), and **A14 would have looked nearly closed**. Now pinned.

---

## A08 — note, not a correction

A08's remaining question is **S-3** in `docs/STANDING_DESIGNER_REGISTER.md` (twelfth day). After T28 this row can
**never** be checked independently of the platform, because `tools/sls_stress_split.py` reproduces the platform's
own soffit figure exactly. Every modelling candidate on the platform's side is measured and exhausted.

---

## What the `actions` dataset should become

Regenerate it from a source committed in this repository, so that a stale row is a diff rather than a note. Until
then:

| Entry | Change |
|---|---|
| A14 | kind → *Needs the designer*; status → *Open — bounded exhaustively, waiting on the designer* |
| A26 | **add**, as above |
| A27 | **add**, as above |

---

## DISCHARGED 2027-01-02 — the `actions` dataset now has a committed source

The fix this file named is done. The register's source is committed at **`docs/gap_register/actions.csv`**
(27 rows, the six columns the dashboard reads) and the dashboard `actions` dataset is regenerated from it, so a
stale row is now a **diff** rather than a note.

The three outstanding corrections in the table above are applied in that file:

| Entry | Applied |
|---|---|
| A14 | kind → *Needs the designer*; status → *Open — bounded exhaustively. Waiting on the designer* |
| A26 | **added**, with the 40-of-45 reading per bridge and the four untested candidates |
| A27 | **added**, with the 9.72 / 7.23 MPa discrepancy and the three unattributed causes |

A08, A18 and A23 additionally now name their standing-register items (**S-3**, **S-5**, **S-2**), so every
designer-side row points at `docs/STANDING_DESIGNER_REGISTER.md`.

**No engineering number was changed.** Every figure in every carried row is the figure that was already there;
the two new rows carry figures read out of committed `girder_checks` records and committed comparison files. The
entries above are kept as the record of what was wrong and for how long — A14 read the wrong kind for **eight
days** with a note beside it saying so, which is the failure mode a committed source removes.
