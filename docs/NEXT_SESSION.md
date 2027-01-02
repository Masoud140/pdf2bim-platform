# Next session — resume here

## 2027-01-03 — nothing moved on 2 January; the head recorded below is the commit that carries this note; A26 is on its fourth carried day

**Repository checked before the list was written, as the notes below demand.** Branch `p4-verification` head at
the start of today was **`bd3706e`** (the 2 January daily position, committed 2 Jan 07:09). The 2 January header
below records the head as **`884d3cc`** — it was written *before* the commit that carries it, which is the
**third consecutive day** the recorded head has been one or two commits behind for exactly that reason. The fix
is structural, not another correction: **from today a daily header records the head as the commit carrying that
header**, and anyone resuming reads the head from `git log -1`, never from a line in this file. `bd3706e` is
**docs-only** — no code changed, no stage moved, no test result changed. `main` untouched at **`dfbcb30`**,
working tree clean, remote agrees.

**The suite was not re-executed** — no engineering has moved since 31 December evening — so **1041 PASS / 1 FAIL
across 53 python suites** stands as the current record.

**Every item on the 2 January list is still open.** All five of ours are carried. **Nothing was moved toward any
of them on 2 January.**

### A26 is on its fourth carried day, and promoting it to first did not move it

A26 was promoted to first on 2 January precisely because cheaper items kept being taken ahead of it. It was then
**not attempted**. On four of the five bridges P8.3 cannot produce a design until it is settled, so it stays
first. What would close it is unchanged: **two independent routes to the same transfer stress on one girder**.
What must not close it is unchanged: **adjusting the limit, the k interpolation or f'cp so the built girders
pass.**

### T36 — re-verified in the repository this morning, still only the record entry

`projects/B12452/B12452.bridge.0.2.json` still carries `design.girder_options` with **`rows` only and no
`aggregate_size` key at all** — checked today, not taken from yesterday's note. ADR-128 and register item **S-7**
are committed; the Missing — Flagged entry against drawing 0700 (which names **TfNSW D&C B80**, not a number) is
not. Shear and torsion stay **not evaluated** on every design candidate until the designer answers S-7.

### Today's list — 2027-01-03 (dashboard `today` v64)

**Five are ours, one line is his.** Unchanged in order from 2 January, because nothing moved: **A26** (half a
day, the critical path, fourth day) · **T36** (20 min, third day) · **T34** (1 h, before T33 because T33 re-runs
writers) · **T33** (3–4 h, third day) · **T37** (1 day) · **S-ALL** (his register line, S-1 to S-7).

The list as issued is committed at `docs/gap_register/today_2027-01-03.csv`.

### `actions` and `stages` needed no regeneration

`docs/gap_register/actions.csv` is unchanged at **27 rows** and agrees with the dashboard `actions` dataset. No
stage moved, so `stages` stands as published on 31 December. **No engineering number was changed today, nothing
was accepted, no description was written, and no number was read out of a standard.**

---

## Superseded — the 2 January header. ITS HEAD CLAIM OF `884d3cc` IS THE HEAD IT WAS WRITTEN AGAINST; the head on 2 January evening was `bd3706e`

## 2027-01-02 — nothing has moved since 1 January; the head claimed below was two commits stale and is corrected here; A26 is now FIRST on the list

**Repository checked before the list was written, as the notes below demand — and this time the check found an
error.** Branch `p4-verification` head is **`884d3cc`** (`docs/AGENT_TEAM_START_PROMPT.md`, committed 1 January
07:21), **not `31f7c01`** as the 1 January header below and `CURRENT_STATUS.md` both claim. Both intervening
commits — `f7783c9` (the 1 January daily position) and `884d3cc` — are **docs-only**: **no code changed, no stage
moved, and no test result changes.** `main` untouched at **`dfbcb30`**, working tree clean, remote agrees. Both
files are corrected today. *The 1 January header made exactly the mistake its own predecessor warned about —
quoting a head from a line written before the day's last commit. Check the head with `git log -1`, never from a
line in this file.*

**The suite was not re-executed** — no engineering has moved since 31 December evening — so **1041 PASS / 1 FAIL
across 53 python suites** stands as the current record.

**Every item on the 1 January list is still open.** All five of ours are carried. **Nothing was moved toward any
of them on 1 January.**

### The one real change today: A26 is first, not second

A26 has now been carried **three days** with nothing moved toward it, while cheaper items were taken ahead of it
each day. On four of the five bridges P8.3 cannot produce a design until it is settled, so it is not a side
question that waits behind a 20-minute record entry. **Start with A26.**

### T36 — the measurement is committed; only the record entry is left (about 20 minutes)

ADR-128 and register item **S-7** landed on 1 January. What did **not** land was the B12452 entry, and that was
checked in the repository this morning rather than taken from yesterday's note:
`projects/B12452/B12452.bridge.0.2.json` still carries `design.girder_options` with **`rows` only and no
`aggregate_size` key at all** — not even a flag — on the one bridge the first design run was made on. Record it
as **Missing — Flagged** with the 0700 provenance (0700 names **TfNSW D&C B80**, not a number), so the design
artefact's query points at a sheet rather than at nothing. No number is read out of a standard, and B12626's
14 mm and BR13A's 20 mm are not copied across. Shear and torsion stay **not evaluated** on every design
candidate until the designer answers S-7.

### Today's list — 2027-01-02 (dashboard `today` v63)

**Five are ours, one line is his.** In order: **A26** (half a day, the critical path) · **T36** (20 min) ·
**T34** (1 h, before T33 because T33 re-runs writers) · **T33** (3–4 h) · **T37** (1 day) · **S-ALL** (his
register line, S-1 to S-7).

### The `actions` dataset now has a committed source — that complaint is discharged

`docs/GAP_REGISTER_ADDENDUM.md` had asked since 31 December for `actions` to be **generated from a source
committed in this repository, so that a stale row is a diff rather than a note.** That source now exists at
**`docs/gap_register/actions.csv`** (27 rows) and the dashboard dataset is regenerated from it. The addendum's
three outstanding corrections are applied in it: **A26 added**, **A27 added**, and **A14 corrected** after eight
days to *Needs the designer* / *Open — bounded exhaustively. Waiting on the designer*. A08, A18 and A23 now name
their standing-register items (S-3, S-5, S-2). **No engineering number was changed in the regeneration**: every
figure in every row is the figure that was there, and the new rows carry figures read out of committed records.

---

## Superseded — the 1 January header, kept as the record of what was issued. ITS HEAD CLAIM OF `31f7c01` IS WRONG; the head on 1 January evening was `884d3cc`

## 2027-01-01 — nothing has moved since 31 December evening; T36 was re-framed by measurement and is now S-7

**Repository checked before the list was written, as the notes below demand.** Branch `p4-verification` head is
**`31f7c01`** (the 31 Dec evening suite-count fix), `main` untouched at **`dfbcb30`**, working tree clean, remote
agrees. **Nothing has moved since 31 December evening**, so the 31 December header below is accurate as written
and **no correction was needed to it or to `CURRENT_STATUS.md`**. The suite was **not** re-executed today — no
engineering changed — so **1041 PASS / 1 FAIL across 53 python suites** stands as the current record.

**Every item on the 31 December list is still open.** All five of ours are carried. **One is re-framed, and it is
the one that was called the cheapest on the whole list.**

### T36 — the aggregate size is not on the drawings (ADR-128, now S-7)

T36 read *"one Direct value from the drawings, 30 minutes."* All nine committed descriptions were read:

- **B12459-S1, B12459-S2, B12460-S1, S2, S3, S4** — `design.girder_options.aggregate_size` **Missing — Flagged**,
  drawing 0700 naming **TfNSW D&C B80** in place of a number.
- **B12452 (SB01)** — **no entry at all**, not even a flag, on the bridge the first design run was made on.
- **B12626** 14 mm Direct and **BR13A** 20 mm Assumed — other bridges; neither transfers.

So the extraction is exhausted. Reading a size out of B80 and calling it extracted, or copying the 14 mm across,
are both forbidden and neither was done. **Moved to the standing register as S-7**; **shear and torsion stay
*not evaluated* on every design candidate of every design run** until he answers, stated on every output. About
20 minutes stays ours: record B12452's absent entry as Missing — Flagged against 0700, so the design artefact's
query points at a sheet rather than at nothing. **No engineering number moved.**

### Today's list — 2027-01-01 (dashboard `today` v62)

**Five are ours, one line is his.** In order: **T36** (20 min, above) · **A26** (the critical path, untouched on
31 December) · **T34** (1 h, before T33 because T33 re-runs writers) · **T33** (3–4 h) · **T37** (1 day) ·
**S-ALL** (his register line, now carrying S-7).

**Start with A26 once T36's 20 minutes is done.** Nothing was moved toward A26 on 31 December and until it is
settled P8.3 returns an empty feasible set on four of the five bridges.

### Known stale and deliberately not refreshed

The dashboard's **`actions`** dataset still has **no A26 or A27 row** and still reads kind *Ours — can run now*
for **A14**, seventh day. The repository has not moved, so no refresh was due under the standing rule, and
`docs/GAP_REGISTER_ADDENDUM.md` stays **authoritative** for those three. The real fix is still the one that file
names: **generate `actions` from a source committed in this repository**, so a stale row is a diff and not a note.

---

## Superseded — the 31 December evening header, kept as the record of what was issued

## 2026-12-31 evening — P8.3 AND P9.4 ARE BUILT AND HAVE RUN. Start from the finding, not from the stage list

**Last updated:** 2026-12-31 evening, after ADR-125, ADR-126 and ADR-127. `main` untouched at **`dfbcb30`**;
branch `p4-verification`; tree clean. **Check the head with `git log -1`, not from this line** — yesterday's
header claimed a head that was already one commit stale and that is why this sentence is written this way.
**Run `git fetch --unshallow` and `./build.sh` before the suite in a fresh clone.**

**Suite 1041 PASS / 1 FAIL across 53 python suites**, every JS suite green — 992 plus exactly the 49 new
assertions, so nothing regressed; the one failure is still the font-blocked `mct writer P3b`. One engine
assertion is cache-gated on `P83_SECTIONS_PICKLE` and prints SKIP without it, so a fresh clone reads 23 there.

### Do not start by looking for the block. There isn't one any more.

P8.3 was held by ADR-114 behind one sentence from the owner. On 31 December he instructed: *close all items and
move on the agents.* **ADR-125 restated P8.3's acceptance test provisionally** — *no less conservative than the
engineers' on every check the platform can evaluate*, in place of membership — because it is the only option of
the three that relaxes nothing. **P8.3 and P9.4 are built on it, tested, and have run on SB01 at tier 2.**
T32's register entry **stays open**: confirming the restatement is still his, and every output says so.

Three previous "close all items" instructions were honoured by closing a **queue** and building nothing. That was
the circle. It is fixed in two places: the stage was unblocked, and `docs/STANDING_DESIGNER_REGISTER.md`
(ADR-127) now holds the items only he can settle so the daily list stops re-issuing them.

### THE ONE THING TO READ BEFORE ANYTHING ELSE — A26

**The first real design run returned an EMPTY feasible set, and the reason is a single check.** On SB01 G01-01's
as-drawn 48 strands, **transfer compression u = 1.090 is the only failure**: SLS stress 0.679, SLS with thermal
0.079, ULS bending 0.887, cover 0.836, minimum strength ok, debonding ok, development ok, shear not evaluated.

The same check exceeds on **40 of 45 girders across four of the five bridges** — SB01 1.09, SB02 1.10, SB41 WB
**1.23**, SB41 EB 1.07, SB42 0.97 — where every statement of this for five days said *two of the five* and named
SB41 EB, which is the mildest of the four. **SB41 WB at 1.23 has never appeared in any decision record.**

A check a whole fleet of built girders fails, while every other check on those girders passes, is far more likely
to be a **platform-side modelling or input question** than a fleet of overstressed girders. Candidates, none
tested, none adopted: the f'cp used at transfer against the drawing's own; the k interpolation between 0.5 and
0.6 on the face-stress ratio; the transfer support positions; ADR-110's +2 % capacity overstatement.

**A26 is the highest-value engineering item on the platform's side and it needs nobody.** Nothing has been moved
toward it.

## What is genuinely next, in order

1. **A26 — why the transfer compression check exceeds on 40 of 45 built girders.** Above. Needs nobody. Until it
   is settled, P8.3 cannot produce a design on four of the five bridges, so this is the stage's critical path and
   not a side question.
2. **`aggregate_size` — one Direct value from the drawings.** Shear is **not evaluated** on every candidate
   because `design.girder_options.aggregate_size` is absent, so a design that passes everything else still has an
   unchecked check and 11 queries on its artefact. This is the cheapest item on the whole list.
3. **P8.3 v2 — design the debonding with the strand count (ADR-126 finding 2).** Measured, not guessed: **no
   prefix of the fill order is detailable on SB01 G01-01**, because the drawing's debonding is attached to
   particular positions, and the sweep is non-monotone in five checks as a result. A prefix sweep cannot be
   expected to contain a feasible design on a girder whose drawn scheme debonds. Note a bisection over strand
   count was **considered and rejected** — it assumes the monotonicity the data contradicts.
4. **T33 (A27) — the stale SB41 WB SLS soffit row**, published 9.72 MPa / +217.8 % against 7.23 / +136.3 % from
   the current code. **Not attempted on 31 December**: isolating which of the bars, the development-length cap or
   ADR-115 moved it needs the comparison re-run at three commits, which is three envelopes.
5. **T34 — the writers destroy the record when re-run in place** (32 lines against the committed 196). Not
   attempted. Worth doing **before** item 4, which re-runs writers.
6. **NOT P8.4 or P8.5.** P8.4 mines the catalogue for rules and P8.5 optimises; both rest on P8.3 producing a
   design, and on four of the five bridges it cannot until A26 is settled.

## What was settled on 31 December, so nobody re-opens it

- **ADR-125: P8.3's acceptance test is conservatism, provisionally.** Membership was not merely hard — it was
  unmeetable on four bridges, not two. The restatement relaxes nothing: a candidate failing any evaluated check
  is still never feasible, and `conservatism()` returns verdicts that do fail.
- **ADR-125 finding 1, and this is the one to understand before touching the engine: the test is GAMEABLE on
  tier 1.** Every tier-1 check improves as prestress is removed, so the cheapest tier-1-feasible candidate on
  SB01 G01-01 is **8 of the drawing's 48 strands** and beats the engineer on all four compared checks while
  failing serviceability and strength unevaluated. `conservatism()` refuses at tier 1 and `designer.design()`
  refuses the artefact. **Do not "fix" either refusal.** Three assertions pin it.
- **ADR-126: P9.4 is a Role, not a framework.** Its allowlist names the engine and nothing else — no solver, no
  `combined_actions`, no `new_description`, no `query_register`. The frozen actions set is an input it is handed.
- **ADR-127: the standing register.** Items only the designer can settle live in one file with their
  measurements. The platform does not block on any of them.
- **A full step-2 sweep is ~800 s against the 600 s ceiling.** `DESIGNER_CEILING_S` stays at 600; raise it per
  run, explicitly, as ADR-113 requires.

## How to run it

```bash
# 1. the envelope, once per bridge (622 s on SB01) - the engine does NOT run one
python3 tools/combined_actions.py projects/B12452/B12452.bridge.0.2.json --allow-proposed --out /tmp/ca.md

# 2. the sweep, tier 1 (no actions): prints the candidates and REFUSES to give a verdict
python3 tools/design_engine.py projects/B12452/B12452.bridge.0.2.json --girder G01-01 --allow-proposed \
    --sections /tmp/S_B12452.pkl

# 3. the agent, tier 2: writes the artefact and the run record
python3 tools/designer.py projects/B12452/B12452.bridge.0.2.json --girder G01-01 \
    --actions /tmp/ca.pkl --sections /tmp/S_B12452.pkl --project B12452 --allow-proposed
```

`build_sections` is 63 s and **invariant to the strand pattern**, so cache it. `combined_actions` is tens of
minutes and also invariant to it — that is why the engine takes a frozen set rather than rebuilding one per
candidate.

---

## Superseded — the 31 December morning header and list, kept as the record of what was issued


## CORRECTION AND POSITION, 2026-12-31 morning — read this before the 30 Dec header below

**The 30 December header below is one commit stale and says so of itself.** It reads *"Branch `p4-verification`
head is the commit that carries these notes"*, which is **`8787cb6`** (T29, ADR-124). The actual head is
**`0c6bcb2`**, which adds `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` and nothing else. **No code changed, no stage
moved, and no test result changes.** `main` untouched at **`dfbcb30`**; working tree clean; remote agrees. The
dashboard's `stages`, `actions` and `today` notes carried the same stale head and were corrected this morning.

**The suite was NOT re-executed today**, because nothing in the engineering has moved since T29/T30/T31. The 30 Dec
record — **992 PASS / 1 FAIL across 51 python suites**, every JS suite green, the one failure the deliberately
unfixed font-blocked `mct writer P3b` — stands as the current one. A fresh clone still needs
`git fetch --unshallow` and `./build.sh`. Check the head with `git log -1`, not from any line in this file.

## Today's list — 2026-12-31 (dashboard `today` v60)

**Two are ours and need nobody; four are the designer's.** That split is the state of the branch, not a short list.
T29, T30 and T31 closed on 30 December and are off the list.

**Ours, in order:**

1. **T33 (A08) — isolate what moved the SB41 WB SLS soffit row.** Published table and preamble both read
   **9.72 MPa (+217.8 %)**; the current code on the current description gives **7.23 (+136.3 %)** — same girder,
   same combination row, same unchanged Ms\* 7,036 kNm. That is 2.49 MPa and 81 percentage points on a **published**
   row. Three candidates, no evidence yet which: the A17 girder bars, the development-length cap, or ADR-115's
   selection fix. The outcome is an **attribution**, then a corrected row with its cause named — no number is
   changed to suit anything. ADR-124 finding 1.
2. **T34 (A10) — stop the writers destroying the record, before T33's re-runs rather than after them.** Re-running
   any of the five comparison writers in place leaves **32 lines against the committed 196** on B12459, every
   appended update section gone. Emit the generated table to its own file and have the record reference it. **No
   engineering number moves.** ADR-124 finding 3.

**The designer's:**

3. **T32 — one sentence, second day, and still the only thing blocking the design half.** Restate P8.3's acceptance
   test; the three options of 30 December stand unchanged. **ADR-114 holds.**
4. **T35 — NEW, about five minutes, and the highest-value step left on the agent work.** P9.3 is built, is a Role on
   the existing harness, tested **40/40**, and **has never been run on a drawing**: `reader.py` needs an
   `ANTHROPIC_API_KEY` and at least one GA sheet, and **no PDF is in this repository**. Needed: one GA sheet of a
   bridge **that already has a committed hand description** (so the score has something to measure against), plus a
   key. Whether `BR13A_GA_Rev02.pdf` in the project folder is such a bridge is itself part of the question.
5. **T5 (A23) — about two minutes, second day, still the best value per minute.** Shared or worst-pile at the pier.
6. **T7 (A08) — twelfth day**, and the whole SB42 SLS row still rests on it alone.

**Held over again, not dropped: T27** (A05/A01, record only, about ten minutes — the two benchmark rows' decision
cross-reference, which alone closes 7 of P9.2's scope flags, **now 23 and not 12** after T30, plus ADR-120's unnamed
40 mm `edge_flange_setback` in the five D-1 preambles). No figure moves.

---

## Superseded — the 30 December evening header and list, kept whole as the record of what was issued


**Last updated:** 2026-12-30 evening, after T29, T30 and T31. Branch `p4-verification` head is **the commit that
carries these notes**; `main` untouched at **`dfbcb30`**; tree clean. **Suite 992 PASS / 1 FAIL across 51 python
suites**, every JS suite green — 930 plus exactly the 62 new assertions, so nothing regressed; the one failure is
still the font-blocked `mct writer P3b`. **Run `git fetch --unshallow` and `./build.sh` before the suite in a
fresh clone.** Check the head with `git log -1`, not from this line.

## ALL THREE OF OUR ITEMS ARE DONE. WHAT IS LEFT ON THIS BRANCH IS THE DESIGNER'S, AND ONE OF IT BLOCKS P9.4

**Do not start by looking for work of ours that is waiting.** T29, T30 and T31 closed on 30 December
(ADR-124, ADR-122, ADR-123). **T5, T7 and T32 are Masoud's, were put to him on 30 December, and were not
answered.** No AI will answer them — `tools/query_register.py` refuses AI acceptance and ADR-101 is the evidence
for why that gate exists.

**T32 is the one that matters most and it is one sentence.** P9.4, the design agent, sits behind P8.3, whose
acceptance test reads *the engineers' own design must land inside the feasible set on each Super-T bridge* and
**cannot be met as written**: after ADR-110 the engineers' own girders fail a platform check on two of the five.
Until he restates it, a design run would either declare the built bridges infeasible or be relaxed until it
accepts them, and relaxing is the one thing the design engine must never do (ADR-090). **ADR-114 holds.**

## What is genuinely next on our side, in order

1. **The first REAL Extractor score (P9.3, ADR-123).** The role, the harness wiring, the score and the artefact
   are built and tested 40/40, and **it has never been run on a drawing**: `pdf2bim/extract/reader.py` needs an
   `ANTHROPIC_API_KEY` and the drawing PDFs, and **no PDF is in this repository**. What has run is a replay off
   the hand description, and its 6.1 % recall is a property of that fixture — **never quote it as a result.**
   Getting one GA sheet and a key in front of this role is the single highest-value next step on the agent work.
2. **The SB41 WB SLS soffit row (ADR-124 finding 1).** The published row says **9.72 MPa (+217.8 %)**; the current
   code and the current description give **7.23 (+136.3 %)**, same girder, same combination row, same unchanged
   Ms\*. The φMu row beside it was re-run and recorded by hand and the re-run reproduces that exactly, so the
   change reached the record for capacity and not for the stress. **Which input moved it has not been isolated** —
   bars, development-length cap or ADR-115 — and that isolation is ours and needs nobody.
3. **The writers own a file that is half hand-written (ADR-124 finding 3).** Re-running any of the five
   regenerates the table and **deletes every appended update section** — 32 lines against 196 on B12459. ADR-115
   made them emit the right figure, not the right report. The honest fix is to stop having a generated table and a
   hand-written record in one file; not attempted, and worth doing before the next re-run.
4. **NOT P8.3 and NOT P9.4.** ADR-114 holds both, for the reason above.

## What T29, T30 and T31 settled, so nobody re-opens them

- **T29 (ADR-124): the fixed writers reproduce the published pile rows EXACTLY.** 10 of 10 piles to the kilonewton
  on B12459, all six comparison rows identical with their governing combination names, and the head-to-toe
  difference constant per abutment at a ULS/SLS ratio of **exactly 1.200**. **The ADR-115 caveat is closed** — it
  is no longer pinned on synthetic input only, and every pile row read from now on rests on a fix a real bridge
  has exercised. T29 closed no gap and verified no engineering quantity; that was always what it was for.
- **T30 (ADR-122): P9.2 missed BOTH its acceptance decisions on the records as written, and two wording defects
  were why.** `as above` notes carried no scope; a preamble clause naming no subject reached no row. Fixed in the
  reading, no threshold touched. **P9.2's "12 open scope flags" was 23.** Fixture 3 passed **15/15 with the defect
  present** and is now pinned by source. **All five seeded fixtures are now run.**
- **T31 (ADR-123): P9.3 exists as a Role, not a framework.** The one design decision to know: **a quoted value
  that disagrees with the hand extraction is a disagreement, not an invention.** `tools/new_description.py` is
  deliberately off its allowlist — proposing is not writing, and that is a gap in the allowlist rather than a
  convention.

## Superseded — the 30 December morning header and list, kept as the record of what was issued

**Last updated:** 2026-12-30 morning, position verified against the repository before anything was written.
Branch `p4-verification` head is **`3aa69d9` (T28, ADR-121)**, which is the commit carrying the 29 Dec notes;
`main` untouched at **`dfbcb30`**; working tree clean; remote agrees; **no commits on 30 December** before the
one carrying this entry. Nothing in the engineering has moved since T28, so the suite was **not** re-executed and
T28's **930 PASS / 1 FAIL** record stands as the current one. **Run `git fetch --unshallow` and `./build.sh`
before the suite in a fresh clone.** Check the head with `git log -1`, not from this line.

## Today's list — 2026-12-30 (dashboard `today` v58), issued and not yet worked

**All six are carried over: the 29 Dec list was issued late and none of it was worked.** Three are mine and need
nobody; three are Masoud's.

**Mine, in order:**

1. **T29 (A10) — first for the fourth session running.** Re-run **one** bridge end to end on the fixed pile-row
   reading and check its abutment rows against `docs/A10_SHARED_ABUTMENT_GROUP.md` **before any row is read or
   quoted**. ADR-115's fix is pinned at unit level on synthetic input only and **no bridge has been re-run**, so
   every pile row read from today onward rests on it. 10 to 50 minutes of compute. Closes no gap.
2. **T31 (P9.3, the Extractor) — the agent half of what starts now, and it needs nobody.** Verified in the tree
   this morning rather than taken from these notes: `pdf2bim/agents/` holds `harness.py`, `checker.py` and
   `auditor.py` and **no extractor**, so it is genuinely unbuilt and genuinely unblocked. A new `Role` on the
   existing P9.0 harness; acceptance test already written — **recall of Direct values, zero invented values,
   every silence raised as a query**.
3. **T30 (A23, A05)** — the three remaining seeded-defect fixtures: per-pile-versus-shared (ADR-094 → ADR-101),
   the wrong critical member (ADR-092), then `age_deck_cast` (ADR-097). P9.2 re-derives the first two classes
   unprompted, so the only form of the test that can fail is the **seeded** one.

**Masoud's:**

4. **T32 — one sentence, and it gates the design half.** Restate P8.3's acceptance test: as written (*the
   engineers' own design must land inside the feasible set on each Super-T bridge*) it **cannot be met**, because
   after ADR-110 the engineers' own girders fail a platform check on two of the five. ADR-114 holds P8.3 and
   therefore P9.4 until he restates it. No AI will do this and no platform number moves.
5. **T5 (A23) — about two minutes, still the best value.** Shared or worst-pile at the pier. Shared gives
   **5,883–6,731 kN** against the drawing's **6,223** (−5.5 to +8.2 %); worst-pile **8,543–9,307** (+37 to +50 %).
6. **T7 (A08) — tenth day, and the whole SB42 SLS row rests on it alone.** Exceedance **3.966 MPa** with every
   modelling candidate measured and exhausted. After T28 this row can **never** be checked independently, because
   `tools/sls_stress_split.py` reproduces the platform's own figure exactly.

**Held over, not dropped: T27** (A05/A01, record only, about ten minutes — the two benchmark rows' decision
cross-reference, which alone closes 7 of P9.2's 12 scope flags, and ADR-120's unnamed 40 mm
`edge_flange_setback` in the five D-1 preambles). Off today's six only to keep the list short; no figure moves.


## READ THIS FIRST IF YOU ARE STARTING THE AGENT / DESIGN APPROACH

The owner's stated next step is **agents that work on and design the bridge**. Four things are already true and
will shape that whole session, so start from them rather than rediscovering them.

**1. You are not starting from nothing. The harness exists.** `pdf2bim/agents/harness.py` (P9.0, ADR-113): a
**role** is a tool allowlist + a forbidden-output contract + a required artefact, and a **run** is the only way a
role calls anything. Two roles are built on it and both have met their acceptance test — **P9.1 the Checker**
(ADR-111 / ADR-112) and **P9.2 the Auditor** (ADR-117). A new agent is a new `Role`, not a new framework.

**2. A DESIGN agent is the one thing that is blocked, and the block is real, not administrative.** P9.4 is gated
behind **P8.3**, which **ADR-114 holds**. P8.3's acceptance test reads *the engineers' own design must land
inside the feasible set on each Super-T bridge* — and after ADR-110 **the engineers' own girders fail a platform
check on two of the five**: SB41 EB 41A-S3-04 transfer compression **u = 1.07** on drawing 0700's own f'cp 35,
and SB42 42-S1-05 SLS soffit tension **7.13** against the **3.16 MPa** limit. A design run would therefore either
**declare the built bridges infeasible** or be **relaxed until it accepts them**, and relaxing a check to make a
benchmark pass is the one thing the design engine must never do (ADR-090). **Restating that acceptance test is
the owner's and no AI will do it.**

**3. Nothing an agent designs can carry a compliance claim.** Gate 1 is closed as permanently unanswered
(ADR-114): no shipped standards entry is approved or checked, pinned by four assertions in
`tests/standards/test_standards.py`. **No compliance claim is possible about any of the five bridges or about
any decision the P8.2 constraint model binds**, and that applies to anything a design agent produces.

**4. The agent that is NOT blocked and needs nobody is P9.3, the Extractor** — run it on a bridge already
extracted by hand and score it against that. Its acceptance test is already written in the plan: **recall of
Direct values, ZERO invented values, every silence raised as a query.** That is the natural next role, and it
sits squarely in what this project is for.

Two harness facts worth knowing before designing any role: **acceptance is unreachable to every role by
construction** — no role may even *name* `accept_decision`, refused at `Role` construction — and the **600 s
ceiling will not admit an envelope run**, so an unattended agent cannot start one by itself. Both are deliberate
(ADR-113) and neither should be loosened to make an agent more capable.

## Superseded — the 29 Dec header, kept whole as the record of what was issued

**Last updated:** 2026-12-29, after T28. Branch `p4-verification` head is **the commit that carries these
notes**; `main` untouched at `dfbcb30`; tree clean. **Run `git fetch --unshallow` and `./build.sh` before the
suite in a fresh clone.** Check the head with `git log -1`, not from this line.

## T28 is done, and its plan was wrong in an instructive way (ADR-121)

**The plan was a route for the bearing reactions. There are three bearing rows and all three are SLS envelopes**,
which include live load and need a model the ceiling will not admit. Recorded as wrong rather than quietly
swapped.

**What that established, and it bounds the whole sweep:** of the 67 distinct comparison-row items, almost
everything still unswept is an **envelope** — girder M\*/V\*, pile N, bearing N — so it is out of reach **by
construction, not by omission**. The SLS soffit stress is different: `tools/sls_stress_split.py` reproduces the
platform's figure *exactly*, so it is not independent of it and never will be.

**What was reachable and was checked: the pier-stack weight**, whose derivation the reports write out in full
(*P1 blade wall 1.650 × 10.700 × 5.178 m → 2,286 kN → 762 kN per pile*). **3 of 3 consistent**, columns counted,
divisions reproduced. It belongs to **A12**, which added that stack to every pier pile row and moved every one
**further** from drawing 0201 — so a slip would have read as an engineering finding. **Not an independent
route**: the dimensions come from the row, only the density from the description. Tests 16/16, and the half that
matters is the **seeded slips** — wrong density, wrong division, wrong pile count, mistyped total, each planted
and each caught.

## Next on our side, and nothing here is blocked

1. **T29 — re-run ONE bridge on the fixed pile-row reading and check its abutment rows against
   `docs/A10_SHARED_ABUTMENT_GROUP.md` before any row is read or quoted.** Added by this morning's list and it is
   right to put it first: ADR-115's fix is pinned at **unit level on synthetic input only**, no bridge has been
   re-run, and the caveat is now in its third session. The bulk sweep's 28-of-28 agreement checked the
   **hand-issued** figures, not what the fixed code now emits. 10 to 50 minutes of compute for one bridge. It
   closes no gap — it confirms the platform can reproduce its own published pile rows.
2. **P9.3, the Extractor** — see item 4 of the briefing above. The natural next role and it needs nobody.
3. **The three remaining seeded-defect fixtures** — `age_deck_cast` (ADR-097), the wrong critical member
   (ADR-092), the per-pile-versus-shared comparison (ADR-094 → ADR-101). The last two now have an auditor that
   re-derives them, so the open question is whether a **seeded** version is still caught. This morning's list
   carries them as **T30**.
4. **NOT P8.3 and NOT P9.4.** ADR-114 holds both, for the reason in item 2 of the briefing above.

**Carried forward and still true: no bridge has been re-run** against ADR-115's pile-row reading fix. The first
run that regenerates any of the five comparison reports must have its pile rows checked against
`docs/A10_SHARED_ABUTMENT_GROUP.md` before they are read or quoted.

## Superseded — this morning's header and list, kept whole as the record of what was issued

*Its position statement was correct when written and its two corrections to the 28 Dec header stand. Its T28 entry is struck through below, because that item is now done and its premise was wrong.*

**Last updated:** 2026-12-29 morning, position verified against the repository before anything was written.
Branch `p4-verification` head is **`6ae68d4` (T26, 28 Dec 12:13)**, which is the commit that carries the 28 Dec
notes — **two corrections to the 28 Dec header, which is kept below only as the record of what it claimed:** its
chain ended `… → `2ad76e0` → `<T26>` → this`, with an unresolved placeholder, and it implied the notes sat on a
commit *after* T26. They do not: **T26 and the notes are the same commit**, and the chain is `115f5b4` →
`05858e0` (T20 + T21 + P9.2) → `3722929` → `9905ca7` → `8713ac9` (T24 + T25) → `a055c2d` → `2ad76e0` (the
owner's queue closed) → **`6ae68d4`** (T26 + these notes) → this. `main` untouched at `dfbcb30`. Tree clean,
remote agrees, **no commits were made on 29 December before this one**. The suite was **not** re-executed this
morning because no code has changed since 28 Dec, so that **914 PASS / 1 FAIL** record stands as the current one.
**Run `git fetch --unshallow` and `./build.sh` before the suite in a fresh clone.** Check the head with
`git log -1`, not from this line.

## Today's list — 2026-12-29 (dashboard `today` v56), issued and not yet worked

**Three are mine and need nobody. Three are Masoud's, and all three were closed in the queue on 28 December
(ADR-119) — closed, not resolved.** They are listed so the cost of each closure stays visible, and each reopens
on one word.

**Mine, in order:**

1. **T29 (A10) — NEW, and at the top because it is the oldest carried-forward risk on this branch.** Re-run
   **one** bridge end to end on the fixed pile-row reading and check its abutment rows against
   `docs/A10_SHARED_ABUTMENT_GROUP.md` **before any row is read or quoted**. ADR-115 fixed the five comparison
   writers that would otherwise have silently regenerated ADR-100's toe-reading defect under the re-issue note,
   with no test failing — but **the fix is pinned at unit level on synthetic input only and no bridge has been
   re-run**, so what a re-run now produces for a pile row is still not confirmed against the A10 runs. This
   caveat has now been carried through three sessions. The 28 committed rows are right **only because a human
   re-issued them by hand** (ADR-103), and the bulk sweep's 28-of-28 agreement checked **those hand-issued
   figures, not what the fixed code now emits**. About 10 to 50 minutes of compute for one bridge. It closes no
   gap: it confirms the platform can reproduce its own published pile rows.
2. ~~**T28 (P9) — carried over from 28 December unchanged.** An independent route for the **bearing
   reactions**.~~ **DONE, and this entry's premise was wrong (ADR-121, above).** It said the bearing reactions
   *"come from tributary areas and Direct deck geometry with no solver — the same shape as the pile shaft route
   that worked"*. They do not: the three bearing rows are all **SLS envelopes**, so tributary areas reach only
   their permanent part and no permanent bearing figure is recorded to check against. The list was right that
   the bearings were the next thing to try and wrong about why they would work. The **pier-stack arithmetic**
   was checked instead — 3 of 3 consistent.
3. **T30 (A23, A05)** — the **per-pile-versus-shared** seeded fixture (ADR-094 → ADR-101), then the **wrong
   critical member** (ADR-092). P9.2 now re-derives both classes from the record unprompted, so the open question
   is whether a **seeded** instance is still caught, which is the only form of the test that can fail. Two of the
   five fixtures are done; `age_deck_cast` (ADR-097) is the third.

**Masoud's, all three closed in the queue on 28 December and unanswered:**

4. **T5 (A23), about two minutes, and still the best value on the list.** One word on whether drawing 0201
   table 1 is per-pile at the **pier** too. On a shared reading the permanent 5,096 plus a shared live part gives
   **5,883 to 6,731 kN against the drawing's 6,223** (−5.5 to +8.2 %); on worst-pile, **8,543 to 9,307**
   (+37 to +50 %). The rows stay on the conservative worst-pile reading until he says. **A shared answer makes
   the pier pile overshoot ours to fix.** P9.2 has since reached the same question independently from the record,
   on five pier rows across three bridges.
5. **T7 (A08) — Q4b, ninth day, and the whole SB42 SLS row rests on it alone.** Every modelling candidate is
   measured and exhausted; the exceedance is **3.966 MPa** with nothing left to carry it, while every other row
   on the bridge agrees within a few per cent. Either A08 has been comparing the wrong quantity throughout, or
   the gap has no explanation at all. **No platform number changes either way.**
6. **T27 (A05, A01) — record only, no figure moves, about ten minutes, two amendments.** The two published
   benchmark rows' decision cross-reference, which alone closes **7 of P9.2's 12 open scope flags**; and, new
   from T26 (ADR-120), that **none of the five comparison reports names the 40 mm `edge_flange_setback` in its
   D-1 list** though no run could have been built without it — **incomplete, not wrong**, and the setback is
   worth +0.14 % to −0.22 % on the soffit section modulus, so it explains none of the open gaps.

**One dataset correction made this morning, not new work.** The `actions` dataset still carried **A14** as
*Ours — can run now / Part done*. It is neither: **A14 left our side on 25 December** (ADR-104,
`docs/A14_HOG_BAND.md`, `test_hog_stack_bound.py` 15/15), bounded **exhaustively** at 432 runs per girder, and
the question left is which creep and shrinkage model the drawing's 60 mm was computed on. The row was simply
never rebuilt after 25 Dec; the dataset note now governs it.

## T26 is settled, and the answer has two halves (ADR-120)

**Yes, every benchmarked run rests on an unapproved 40 mm `edge_flange_setback` — and it is worth almost
nothing.** Do not report either half without the other.

- **The dependence is measured, not inferred.** The field is **Missing-Flagged on all eleven benchmark
  descriptions**, each carrying a **proposed, AI-authored, unapproved 40 mm (tag Assumed, decision D-1)**. With
  `allow_proposed=False`, `build_geometry` **raises** on it: **the geometry cannot be built at all without it.**
  So every run used it, and an edge girder's outer flange, composite section and φMu rest on it — and **four of
  the six benchmarked capacity rows are edge girders**.
- **What it is worth** (`tools/edge_flange_sensitivity.py`, SB42 42-S1-05 mid-span, varied at source over
  0 / 40 / 100 mm, nothing adopted): **Zb +0.14 % to −0.22 %**, Ix +0.48 % to −0.73 %, outer half-width +2.3 % to
  −3.4 %. Against SB42's **3.97 MPa** SLS exceedance and the set's **13–16 %** capacity differences it **explains
  nothing** and does not undermine the four rows. **This is recorded so nobody spends a day on it again.**
- **The finding that remains is about the RECORD.** All five comparison reports declare their D-1 dependence as
  *"soil springs, bearing elastomer, temperatures, wind, losses"* — and **not one names the edge flange
  setback**, though no run could have started without it. **Incomplete, not wrong.** Amending a published
  preamble is the owner's, like T27, and changes no number.
- **Not done deliberately:** the band is on **SB42 42-S1-05 only**; the other three edge girders are unmeasured.
  0.14 % makes a material difference unlikely, and **unlikely is not measured**.

## Next on our side, and nothing here is blocked

1. **Routes for the quantities still unswept** — girder M\*, V\*, SLS stresses, bearing reactions, pile moments.
   M\* and V\* need a model, which the 600 s ceiling will not admit by design; `tools/sls_stress_split.py`
   reproduces the platform's SLS figure exactly and so is **not** independent of it. **The bearing reactions are
   the most likely next reachable one.**
2. **The three remaining seeded-defect fixtures** — `age_deck_cast` (ADR-097), the wrong critical member
   (ADR-092), the per-pile-versus-shared comparison (ADR-094 → ADR-101). The last two now have an auditor that
   re-derives them, so the fixture question is whether a **seeded** version is still caught.
3. **The other three edge girders' setback bands**, if ever worth it — 2 minutes per point per girder, and the
   SB42 result says it almost certainly is not.
4. **NOT P8.3 and NOT P9.4.** ADR-114 holds both. Unchanged.

**Carried forward and still true: no bridge has been re-run** against ADR-115's pile-row reading fix. The first
run that regenerates any of the five comparison reports must have its pile rows checked against
`docs/A10_SHARED_ABUTMENT_GROUP.md` before they are read or quoted.

## The owner's four items are CLOSED AS A QUEUE (2026-12-28, ADR-119) — read what that did

On *"Close all of mine"* all four were closed as a **queue, not as engineering**. **Nothing is waiting on anyone,
and nothing is resolved.**

- **T27 is DECLINED BY DEFAULT, not done.** It was a question *asking his permission*, and **an instruction to
  close a question is not an answer to it** — reading it as a "yes" would turn a closure into an approval, which
  is the failure ADR-005 exists to prevent. The two published benchmark rows are **untouched** and **7 of the 12
  open scope flags stay open**, as a record inconsistency rather than an engineering gap. One word reopens it;
  10 minutes' work.
- **T23: the query letter STAYS UNSENT, and the platform cannot send it** — correspondence to an external
  designer is not an agent's to send, whatever the queue says. All six queries stay closed unanswered. **Q6 alone
  still decides whether SB01 has a residual gap at all.**
- **T6 and T17 unchanged from ADR-114.** No compliance claim is possible about any of the five bridges; P8.3 is
  HELD and P9.4 stays behind it.

**Do not treat any of the four as settled.** Each reopens on one sentence, and the engineering did not move: §6's
design gate is met on no bridge in this set, SB41 EB u = 1.07 and SB42 SLS 7.13 against 3.16 MPa still do not
pass with no test corresponding to either, and no bridge has been re-run against ADR-115's pile-row fix.

**Carried forward from the first session and still true: no bridge has been re-run** against the pile-row reading
fix. The first run that regenerates any of the five comparison reports must have its pile rows checked against
`docs/A10_SHARED_ABUTMENT_GROUP.md` before they are read or quoted.

## What happened on 28 December, and the one thing to read if you read nothing else

**The sweep found nothing wrong with the figures and a live defect in what produces them.** Both halves matter.

**T20, the sweep (ADR-115, `docs/T20_SWEEP_2026-12-28.md`).** `tools/checker_sweep.py` put every re-issued pile
row of every committed comparison report to the Checker through the harness, **nobody choosing the rows** — which
is the gap NEXT_SESSION carried as the residual risk. **28 of 28 AGREE**, worst 0.23 %, all 28 internally
consistent to the kilonewton. Expected, and still the first bulk check of any published comparison row.

**Then it looked at what produced them, and this is the result of the day.**
`pdf2bim.model.combinations.schedule` recorded **only** the whole-pile maximum — at the **toe** under gravity.
**No head reading existed in the schedule at all**, so none of the five `projects/*/compare_report.py` writers
could select one, and **all five still read the toe figure**. The 28 committed rows are right **only because a
human re-issued them by hand** (ADR-103). **Re-running any writer would have silently regenerated ADR-100's
defect under the re-issue note, and no test would have failed** — no test runs those writers, and the unit tests
on `pile_head_axial` and `head_element` pin functions they never call. **This is ADR-096's shape: the defect at
the selection no test asserts, while the arithmetic several tests do assert stays right.** It is the second time
this month that the thing nobody checked was the thing that was wrong.

**Fixed, and no published number moves:** pile element node levels recorded in `responses.py`; `schedule` carries
**both** readings (`max` unchanged, plus `head_max` / `head_z` / `head_gmax` / `head_element`) and leaves the head
reading **absent** rather than defaulting; `tools/pile_row_reading.py` is the one place the choice is made and
**refuses** rather than falling back. Tests 13/13 and 17/17 with a **repository-level guard** that no writer reads
`["N"]["max"]` for a pile row again.

**DO NOT read a re-run's pile rows without checking them first.** No bridge was re-run today. The fix is pinned
at unit level on synthetic input only, and **what a re-run now produces for a pile row is not confirmed against
the A10 runs**. The first run that regenerates one of those reports must be checked against
`docs/A10_SHARED_ABUTMENT_GROUP.md` before its rows are read or quoted.

**T21 (ADR-116).** §5 item 3's second fixture, the head-versus-toe reading, via the new route
`pile_reading_difference_arithmetic`: against a recorded zero it DISAGREES by the whole shaft weight, against the
correct difference it AGREES. **Correction recorded:** seeding it in `pile_head_axial` *today* would fail two
suites written after ADR-100, so the class is invisible only at a consumer's selection — and a **live** instance
was found rather than a seeded one. **Two of five fixtures done**; the `age_deck_cast` trap (ADR-097), the wrong
critical member (ADR-092) and the per-pile-versus-shared comparison (ADR-094 → ADR-101) are not.

**T22, P9.2 (ADR-117).** The like-for-like auditor, **acceptance test MET**: ADR-092 and ADR-094 both re-derived
from the record without being told the answer, ADR-100's class found unprompted on 20 rows. It states **no
engineering number of its own** (two tests pin it) and its harness allowlist is the narrowest in the platform. A
control and a negative make the test failable and **the control caught the first version**, which flagged every
row of SB01 until the preamble was read clause by clause. **39 of 86 rows carry a scope flag.**

## Next on our side, and nothing here is blocked

1. **Extend the sweep beyond pile reading differences.** It covers one quantity. Girder M\*, V\*, φMu, SLS
   stresses, bearing reactions and pile moments are untouched and **each needs its own independent route**. The
   girder rows are the obvious next set, because P9.2 has just flagged 12 of them for population and 2 for member.
2. **The three remaining seeded-defect fixtures** — `age_deck_cast` (ADR-097), the wrong critical member
   (ADR-092), the per-pile-versus-shared comparison (ADR-094 → ADR-101). The last two now have an auditor that
   re-derives them, so the fixture question is whether a **seeded** version is still caught.
3. **Act on P9.2's own output.** 39 flagged rows are a worklist, not a result: each one needs a person or a run to
   say whether the comparison can be made like for like. The 12 `population` flags on SB01 / SB02 girders are
   A05's own question and may close it.
4. **NOT P8.3 and NOT P9.4.** ADR-114 holds both. Unchanged.

**Still nobody's but the owner's, and only by his own choice:** the AS 5100 folder, the geotechnical report,
P8.3's acceptance test, and **sending the query letter, still UNSENT**. All four reopen on one sentence.

## What happened on 27 December, and what it does and does not mean

**The owner's instruction was:** *"Do yours after that close all of mine at assume conservative approach and close
and move on."* All three of his items are closed and all three of ours are done. **Nothing is now waiting on
anyone.** That is a statement about the QUEUE. The engineering is a different matter and §6's design gate is still
met on **no bridge in this set**.

**P9.1's acceptance test is MET (ADR-112), and the seeded-defect run is why.** ADR-096's barrier-factor bug was
re-introduced on a scratch branch (`scratch/seeded-defect-adr096`, **deleted after the run, never pushed**) with
`checker.py` and its tests byte-identical to this branch. The defective tool reported `DLb` **2.0**; the Checker,
handed that one figure and nothing else, reached **1.4** and returned **DISAGREE −30.0 %**. The control is what
makes it mean something: the same route against the correct 1.4 **AGREES**. And **the tests did not catch it** —
`test_engineer_basis` 16/16 and `test_barrier_part` 24/24 both green with the defect present, because it sits at
the *selection* no test asserts and not in the arithmetic several do. Full record:
`docs/P9_SEEDED_DEFECT_RUN_2026-12-27.md`.

**Three known results are now reproduced from outside the producing tool:** SB01 A01-11 407 → 407.104 kN,
SB01 B01-11 465 → 464.903 kN, and the new one, **SB42 A-03 307 → 306.953 kN**, where ADR-100's 307 was the
*difference between two solver readings* and was never computed as a weight at all.

**What the Checker is NOT verified as, and this is the residual risk — carry it forward.** It was **pointed at the
quantity, not at the bug**. It does not sweep the repository, and **a wrong figure nobody puts to it is still
missed**. Which claims get checked is the harness's job, and the harness constrains *what a role may call*, not
*what is worth checking*. **No sweep of the platform's recorded figures has been run and none is claimed.** Both
routes also lean on the same `code-extracted-unverified` standards entry, so if that entry is wrong both are wrong
together. One of §5 item 3's five fixtures is done — the head-versus-toe pile reading, which the plan calls the
best of the set, is not.

**P9.0 is built (ADR-113).** A role is a tool allowlist + a forbidden-output contract + a required artefact; a run
is the only way a role calls anything. §4's test is met on a tool that really exists (`tools/girder_checks.py`):
it fails **and** the attempt is recorded. Acceptance is **unreachable rather than refused** — no role may even
*name* `accept_decision`, refused at `Role` construction. §7's two open items taken conservatively, both settings
and neither an engineering value: **ceiling 600 s**, deliberately too small for an SB42 envelope so an unattended
run cannot start one by itself, and **a scratch branch per run, deleted after, never pushed**.
`tools/checker.py` routes every check through the harness by construction.

## The owner's three items: closed as a QUEUE, and what each closure actually did (ADR-114)

**A reader who takes "closed" to mean "resolved" will get all three wrong.**

| Item | Closed as | What it actually means |
|---|---|---|
| **T17** P8.3's acceptance test | **HELD** | **P8.3 is still blocked and is NOT started.** Holding is the only conservative direction when the alternative relaxes a check to admit designs that fail one (ADR-090). **P9.4 stays gated behind it.** An AI did not restate the test. One sentence from the owner reopens it. |
| **T6** gate 1, the AS 5100 folder | **Permanently unanswered** | No conservative default substitutes for a verified clause, so the **limitation is now load-bearing**: no shipped entry is approved or checked, none names an authorised source, and **no compliance claim is possible about any of the five bridges** or any decision P8.2 binds. Now **mechanical**: four assertions in `tests/standards/test_standards.py` pin it, and they are what must be revisited the day a person reviews an entry. |
| **T18** A13, the geotechnical report | **On the 17 Dec approval** | Springs stay **D-1 placeholders**, every pile moment stays **Missing — Flagged**, and the **−44 to −53 %** differences are **not carried as a platform gap**. `docs/QUERY_LETTER_2026-12-26.md` is still **UNSENT** and all six designer queries reopen the moment he answers — **Q6 alone decides whether SB01 has a residual gap at all.** |

## The two checks that still do not pass — unchanged by anything today

- **SB41 EB 41A-S3-04 transfer compression u = 1.07**, FAILS on drawing 0700's own f'cp 35.
- **SB42 42-S1-05 SLS soffit tension 7.13 MPa** against the 3.16 MPa limit, unexplained, every modelling candidate
  exhausted.

**No test failure corresponds to either**, and a green suite says nothing about them. A **+2 % flexural capacity
overstatement** is recorded on every capacity comparison (ADR-110, the strand property) rather than corrected,
because changing a two-source Direct value to match an undocumented one is forbidden.

## Next on our side, and nothing here is blocked

1. **The rest of the seeded-defect library** — §5 item 3 lists five fixtures and one is done. The
   **head-versus-toe pile reading (ADR-100)** is the plan's own pick for best of the set, because no test fails
   when it is present. Then the `age_deck_cast` trap (ADR-097), the wrong critical member (ADR-092) and the
   per-pile-versus-shared comparison (ADR-094 → ADR-101). Each needs a route the Checker does not yet have.
2. **A sweep, which is the thing that would reduce the residual risk above.** The Checker is verified for claims
   put to it; nothing has put the platform's own recorded figures to it in bulk. The pile rows are the obvious
   first set — 66 piles across nine runs, all within the 600 s ceiling because the shaft route builds no model.
3. **P9.2, the like-for-like auditor.** Its gate is P9.0, which now exists. Its acceptance test — re-derive
   ADR-092 and ADR-094 from the record without being told the answer — needs nobody, and evidence row 3 says most
   apparent gaps are scope rather than accuracy.
4. **NOT P8.3 and NOT P9.4.** ADR-114 holds both. Do not start either on the strength of "the queue is clear".

**Still nobody's but the owner's, and only by his own choice:** the AS 5100 folder, the geotechnical report,
P8.3's acceptance test, and sending the query letter. All four are closed in the queue and all four reopen on one
sentence.

## Suite reds in a fresh clone are the ENVIRONMENT, not the code (run down in full, 2026-12-22)

A fresh container shows roughly seventeen reds, **two of them in the design path**, and not one is a code defect.
All four causes were traced today and three are fixed. This matters beyond tidiness: false reds in the design suites
are exactly what trains a reader — or an agent — to stop looking at reds.

| Red | Cause | State |
|---|---|---|
| `format 0.2` — "BR13A 0.1 file unchanged … commit 0d36579" | The check shells out to `git diff <commit>`, and a **shallow clone** (`--depth 1`, how a scheduled run fetches) does not hold that commit. `git` exits non-zero for a missing object exactly as for a changed file. | **Fixed to be legible.** It now reports `CANNOT EVALUATE: commit … is not in this clone (shallow?) — run: git fetch --unshallow`. Still a FAIL, because a check that cannot be evaluated must not claim to pass. **48/48** with full history. |
| `standards data` — "committed data files equal a fresh extraction" | One entry's `implementation.used_by` line-number pointer was stale: `traffic.py:249` → `:255` after the 21 Dec load-layer work. **No value, status, clause or review field differed on any of the 66 entries** — checked entry by entry, not assumed. | **Fixed** by re-running `standards/extract_from_code.py`. One line changed in one file. **30/30**. |
| `girder shear P4.5` (0 PASS / 0 FAIL), `girder SLS P4.5` (rc=1 after 6 passes), and the whole `*_t` JS block | **`dist/BR13A_grillage_dashboard.html` is build output and is not committed** — `dist/` holds only a README. Every test that evals JS out of the built dashboard dies on a missing file, and the two design suites die *silently*: one reports no failures at all, the other stops mid-run. | **Fixed by `./build.sh`.** Then girder shear **5/5**, girder SLS **11/11**, and every `*_t` green. **Run `./build.sh` before the suite in any fresh clone.** |
| `mct writer P3b` — "dashboard parser ran" | The only genuinely environmental one: `tools/viewer/head.html` loads **fonts.googleapis.com**, and where the sandbox allowlist refuses that host the page never fires `load`, so the Playwright wait times out. `run_suite.py` already labels this "external resource blocked by sandbox". | **Open, NOT fixed, deliberately.** Self-hosting the font or waiting on `domcontentloaded` would clear it, but neither is validated as sufficient for those parsers and masking a genuine load failure is worse than a labelled false red. |

Net, and worth remembering: **`git fetch --unshallow` and `./build.sh`, then the suite is green except the one
font-blocked check.** A correction worth recording too — the `*_t` and design reds were *first* attributed here to
the blocked font, on the strength of the proxy log, before `dist/` was checked. The proxy log was real and the
attribution was wrong; it took looking at the actual missing file. The same mistake as T6's and this is the second
time this month.

**Do not repeat:** the A10 group runs, the SB41 EB / SB01 envelope runs, and the a6bdf3f control run are all done
and their output is committed under `docs/`. Each is 10 to 50 minutes of compute. The control run already proved the
code did not move the pile numbers — do not re-litigate that.

**Standing rule (owner, 2026-11-17):** update every rule in both the repository and the Project knowledge in the same session (`DEVELOPMENT_PRINCIPLES.md` §5 item 8; index: `docs/project_knowledge/README_PROJECT_INDEX.md`).

## Where the SLS gap stands (2026-12-21, after T1)

Four candidates have now been measured on 42-S1-05 and three are ruled out:

| Candidate | Measured | Worth at the soffit | Verdict |
|---|---|---|---|
| The limit | Cl 8.6.2.1, 0.5√min(f'c 60, f'cp 40) = 3.162 MPa | — | Settled, tests 12/12 |
| The combination | His PE + Transient + 0.7 Thermal = 98.9 % of our envelope | — | Ruled out |
| The prestress losses | A09 band 1,083.8–1,125.7 MPa | 0.894 MPa | Ruled out |
| **The total depth** | **His 1,745 vs our 1,800 (same 1,515 mm girder)** | **+0.67 to +0.76 MPa, WRONG WAY** | **Ruled out, T1** |
| **The staging split** | **Composite Zb +43.3 % on the girder's own** | **5.144 MPa** | **Open — Q4, his to settle** |

The exceedance is **3.966 MPa**. Only the staging split is large enough, and it is a definition, so the platform
will not change it on its own. `tools/sls_depth_band.py` + `tests/design/test_sls_depth_band.py` 10/10 closed the
depth: a shallower section has a smaller lever arm, so adopting his 1,745 mm makes the exceedance **worse**
(4.63–4.72 MPa), on all three readings of how the 230 mm overlay splits between deck and haunch (band only
0.088 MPa wide). **Nothing on our side is left on A08.**

## Where the SB42 girder ULS gap stands (2026-12-21, after T2)

Compared case by case on the engineer's basis rather than envelope against envelope (`tools/engineer_load_basis.py`,
`tests/model/test_engineer_basis.py` 11/11; full ladder in ADR-099):

| Step | M* vs his 15,089 kNm | V* vs his 1,923.8 kN |
|---|---|---|
| Platform, governing ULS row | +8.4 % | +24.9 % |
| HLP400 alone, platform factors | −5.9 % | −9.4 % |
| + his HLP factor 1.98 (was 1.5) | +8.7 % | +2.9 % |
| + haunch at 1.2 (ADR-089) | +6.1 % | **+0.1 %** |
| + barriers at 1.2 (ADR-098) = his basis | **+4.9 %** | **−1.2 %** |

The largest single difference is the **live-load model**: his girder ULS live load is HLP400 alone at 1.98, where
the platform envelopes M1600 / S1600 / HLP400 / A160 / W80 and carries HLP at 1.5. The S4 figures above are the
**corrected** ones — as first published they read +1.4 % and −5.2 %, from a barrier-factor bug found by the
full-envelope run (ADR-096). His basis explains **42 %** of the M* gap and a **+4.9 % residual is unexplained**, so
A20 does not close on its own.

**The full envelope re-run is DONE on SB42** (`tools/switches_envelope.py`, ADR-096): with both switches on the
governing row and response are unchanged, so the ladder was measuring the right row, and the two routes agree
exactly (−577.0 kNm, −78.1 kN). Still not done on the other bridges. Nothing adopted; neither switch is on.

## The SB42 SLS row after Q4 (2026-12-21) — every modelling candidate is now exhausted

| Candidate | Measured | Worth at the soffit | Verdict |
|---|---|---|---|
| The limit | Cl 8.6.2.1, 0.5√min(f'c 60, f'cp 40) = 3.162 MPa | — | Settled, tests 12/12 |
| The combination | His PE + Transient + 0.7 Thermal = 98.9 % of ours | — | Ruled out |
| The prestress losses | A09 band 1,083.8–1,125.7 MPa | 0.894 MPa | Ruled out |
| The total depth | His 1,745 vs our 1,800, same 1,515 mm girder | +0.67 to +0.76, WRONG WAY | Ruled out, T1 |
| **The staging split** | **Owner 2026-12-21: transfer non-composite, ULS composite** | **was 5.144 MPa** | **WITHDRAWN — his convention is ours** |

Exceedance 3.966 MPa, and nothing is left to carry it, while every other row on the bridge agrees within a few per
cent. **Q4b** is the one question left: his wording calls table 4-28 a *steel stress increment, SLS at transfer*
and the text before 4-30 *ULS*, yet the platform reads 3.15 MPa from 4-30 as a concrete soffit tensile stress
against a 3.16 = 0.5√40 serviceability limit. Either A08 has been comparing the wrong quantity throughout, or the
gap has no explanation at all. His to state. No platform number changes either way.

## A05 settled for the SB01/SB02/SB03 set (2026-12-21, ADR-092)

| Bridge | Critical girder | M* (kNm) | vs report 15,924 |
|---|---|---|---|
| SB01 (B12452), 14 girders | G01-01 | 15,588 | −2.1 % |
| SB02 (B12453), 4 girders | G02-01 | 14,281 | −10.3 % — **withdrawn, not the set's critical bridge** |

SB01's girder-to-girder spread is **+17.3 %**, so naming the member matters more than most of the gaps being
chased. `tools/report_critical_girder.py`, `tests/design/test_critical_girder.py` 10/10.

## Superseded — today's list (2026-12-25, dashboard `today` v44)

**Mine, in order, none needs anyone else — all three carried over unchanged for the third day:** **T1** re-issue the
28 marked pile rows on the HEAD reading (A10 / ADR-100) — one full re-run per bridge, about ten minutes each, and it
makes every abutment under-read *worse* by one pile self weight, which is the honest like-for-like number and not a
regression; **T2** finish **A14**, the creep / age-at-loading band beside B12626's drawing hog of 60 mm (simplified
method already 94 mm, transfer at 3 d 100 mm) — still the only part-done gap action needing nobody; **T3** start
**P8.2**, the constraint model, the execution plan's next stage. **P9.0 / P9.1 are deliberately not on the list** —
building the Checker before P8.3 is the P9 plan's §3 *provisional* proposal and awaits the owner.

**Reference corrected:** earlier lists tied the P8.2 row to action **A17**, which reads *Done*. P8.2 is a platform
stage and the `actions` dataset holds no gap action for it, so the row now references `docs/EXECUTION_PLAN.md`
instead of a closed gap.

**Masoud's, all three carried over unchanged:** **T5** one word on whether 0201 table 1 is per-pile at the *pier*
too (A23) — 2 min, still the best value on the list and still ahead of Q4b, because a yes makes the pier piles'
+37 to +50 % ours to fix; **T7** Q4b (A08, sixth day; the whole SLS row rests on it); **T6** the AS 5100 folder
coupled to the SB41 EB transfer f'cp pass/fail, plus the fpb 1,695 / E 205 provenance (A17). **It is Christmas Day,
so none of his is expected today.**

## Superseded — today's list (2026-12-23, dashboard `today` v42)

**Mine, in order, none needs anyone else:** **T1** re-issue the 28 marked pile rows on the HEAD reading (ADR-100) —
one full re-run per bridge, about ten minutes each, and it makes every abutment under-read *worse* by one pile self
weight; **T2** finish **A14**, the creep / age-at-loading band beside B12626's drawing hog of 60 mm (simplified
method already 94 mm, transfer at 3 d 100 mm) — the last part-done gap action needing nobody; **T3** start **P8.2**,
the constraint model, the execution plan's next stage. **P9.0 / P9.1 are deliberately not on the list** — building
the Checker before P8.3 is the P9 plan's §3 *provisional* proposal and awaits the owner.

**Masoud's, all three carried over unchanged:** **T7** Q4b (fourth day; the whole SLS row now rests on it),
**T5** one word on whether 0201 table 1 is per-pile at the *pier* too — 2 min, and the best value on the list,
because a yes makes the pier piles' +37 to +50 % ours to fix — and **T6** the AS 5100 folder, coupled to the
SB41 EB transfer f'cp pass/fail, plus the fpb 1,695 / E 205 provenance.

## Superseded — today's list (2026-12-21, dashboard `today` v37)

**T1, T2 and T3 are all DONE, and T4 (Q4) came back answered.** Left with the owner: **Q4b** (new, raised from
his own answer — which table carries the in-service SLS concrete soffit stress), **T5** (shared or worst pile)
and **T6** (accept D-4 / D-5, the AS 5100 folder, the fpb provenance). On our side the largest unfinished piece
is the **A20 full envelope re-run with the switches on**.

**Ours, in order — none of these needs anyone else:**
1. ~~**T1 (A08)**~~ — **DONE 2026-12-21.** The 55 mm of overlay is worth +0.668 to +0.755 MPa and moves the gap
   the wrong way, so it is ruled out. `tools/sls_depth_band.py`, `tests/design/test_sls_depth_band.py` 10/10.
2. ~~**T2 (A20, carries A07)**~~ — **DONE 2026-12-21**, figures **corrected** the same day: M* +8.4 % → **+4.9 %**
   and V* +24.9 % → **−1.2 %** on his basis (as first published they read +1.4 % and −5.2 %, from a
   barrier-factor bug found by the full-envelope run — ADR-096). ADR-098 (barrier switch) and ADR-099 (the
   measurement). A07 is effectively closed: it was the live-load model. **A20 is not** — a +4.9 % residual on
   M* is unexplained, so his basis accounts for 42 % of that gap, not all of it. The full envelope re-run is
   done for SB42; not for the other bridges.
3. ~~**T3 (A05)**~~ — **DONE 2026-12-21** (ADR-092). SB02's −10.3 % withdrawn as a gap: SB01's G01-01 is the
   set's critical girder at −2.1 %. SB01's girder spread is +17.3 %.

**Owner's (Masoud's), all carried over:**
4. ~~**T4 (A08 / Q4)**~~ — **ANSWERED 2026-12-21**, and it withdrew the staging candidate rather than
   confirming it (ADR-093). Replaced by **Q4b**: which table carries the in-service SLS concrete soffit stress.
   Superseded text below.
4. **T4 (A08 / Q4)** — the one that matters most on the SLS row: at what stage does the deck act compositely in the
   SLS stress check behind tables 4-28 / 4-30, and what total depth and section properties were used at mid-span.
   The staging split is a definition, so the platform will not change it on its own.
5. **T5 (A23)** — **PARTLY answered 2026-12-21** (ADR-094): the table is at the pile head (confirmed, pinned,
   no number moved) and is a soft benchmark, possibly stale and only "close". Still open, one word: SHARED
   pier-line reaction or WORST-pile value? His "should be close" fits shared (−5.5 % to +8.2 %) and not
   worst-pile (+37 % to +50 %), but that is our inference, not his definition.
6. **T6 (A17, with A18)** — **D-4 / D-5 ACCEPTED by the owner 2026-12-21** (ADR-095): SB02 has zero proposed
   records and φMu 15,988 / −6.3 % is verified unchanged. Note the correction: this did NOT remove the need for
   `--allow-proposed`, which is gated by 155 Missing-Flagged records, not by these decisions. Still open:
   accept decisions D-4 / D-5 on SB02 (`schema/accept_decision.py` refuses the AI by
   design, ADR-005), and the licensed AS 5100 folder (gate 1), the SB41 EB transfer f'cp and the fpb 1,695 / E 205
   provenance.

## Plan of record (2026-12-17)

**`docs/EXECUTION_PLAN.md`** sequences the work from here: P8.1 the decision catalogue first (no owner input, no
unverified check, critical path), then A14, then the A05 / A10 scope comparisons, then P8.2 the constraint model —
while the owner's nine items run in parallel. P8.3 / P8.4 / P8.5 and P9 stay gated, and P9 starts as **two** agents
(design engineer + independent checker), not seven. Reason the team waits: of 12 open gap actions only 2 are ours to
run, so the bottleneck is answers, not effort — and a checker agent has nothing to check until P8.3 exists.

## Latest (2026-12-17, work done)
- **E5 / E7 — the pier pile gap is now attributed, not guessed.** Permanent load at SB41 WB P2-04 is 5,096 kN
  (−18.1 % vs drawing 0201's 6,223): the load path is sound. M1600 governs the live part at 1,723.5 kN per span, and
  two loaded lanes already give 94 % of it, so the lane count is ruled out. What is left is how the pier reaction was
  distributed to the piles — the platform takes the worst pile under the worst position. **Next: the concurrent live
  reaction on all four piles at the position governing P2-04, against four times the single-pile envelope.**
  Tools: `tools/pier_pile_breakdown.py`, `tools/pier_pile_traffic.py`, `tools/pier_line_share.py`.
  **E9 settled it (commit `76d224b`):** under the state governing P2-04 the four piles carry −167 / 346 / 1,246 /
  1,724 kN (total 3,149) while their separate envelopes sum to 7,042 — so the per-pile envelope is an upper bound by
  construction. With a SHARED live part the pile reads 5,883 to 6,731 against the drawing's 6,223 (−5.5 % to
  +8.2 %); worst-pile readings give +37 to +50 %. The gap is a scope difference, and the only thing left is a yes/no
  from the designer on which quantity his table 1 holds. **A23 is closed on our side; nothing further to run.**
- **A09 done (commit `f785b4d`):** loss inputs bounded with `tools/loss_sensitivity.py`. SB01 baseline 1,025.5 MPa,
  band 999.8-1,055.0, his 1,011 inside it (+1.4 %) — the assumed inputs are NOT a material part of the SLS gap, so
  that gap is the SLS definition (Q3). SB41 EB baseline 1,022.1, band 994.2-1,052.2, his 1,144.7 **outside** it
  (−10.7 %) — a real difference; candidates are his strand basis (A18) and the age his figure is quoted at.
  **Both of its open findings are now closed (E11 / A24, commit `934515e`):** chi is the AEMM ageing coefficient and
  the detailed method has no AEMM to age, so its null effect is by formulation, not a defect — `tests/design/
  test_loss_chi.py` 8/8 pins it (and records that the simplified method's hog moves 51 % over chi 0.5 to 1.0). Long
  term: SB01 reads +1.4 % at 130 d and −4.4 % at 10,000 d against his 1,011, so it agrees either way; SB41 EB is
  above ours at EVERY age, so the difference is not a time basis. **Next question is his, not ours:** on identical
  strand and jacking (1,393 MPa at the jack) his SB01 figure is 27 % loss and his SB41 EB 18 % — his two bridges
  differ from each other more than either differs from us.
- **Owner-task report** written up as a Claude Doc for the owner (bridge by bridge, with why each item matters and
  what it unblocks): artifact `7fe26610-2320-4def-8316-98048d12fdda`.
- **E1 / A12 done:** `tools/pier_weight.py` + `tests/model/test_pier_weight.py` 14/14; wired into the SB41 EB and WB
  comparison scripts. The pier above the modelled sill is now in — and it WIDENS every pier pile row (EB P1 +47.8 →
  +68.7 %, P2 +69.1 → +87.2 %, P3 +64.5 → +73.1 %, WB P1 +52.6 → +68.9 % at SLS). A12 is a completeness fix; the pier
  pile gap is **A11** (two span envelopes added with independent traffic maxima). Commit `9e51b30`.
- **E2 / A04 done (ADR-089):** `analysis.haunch_as_dead_load`, opt-in, default off; `tests/model/test_haunch_part.py`
  19/19, and test_loads 25/25 / test_combinations 35/35 / test_continuous 12/12 unchanged. Exact shift via
  `tools/haunch_factor_shift.py`: SB42 −395.5 kNm (+7.8 → +5.2 %), SB41 EB −103.6 (+13.7 → +12.6 %), SB01 −151.7
  (−2.1 → −3.1 %). Commit `df897c2`.
- **E3 / A08 done:** `docs/DESIGNER_QUERIES.md` trimmed — Q1 closed, outstanding pack is Q2 + Q3. Commit `51088fd`.
- **NEXT (E5): A11** — run the pier with both spans joined (ADR-082) and compare the pier piles again. It is the only
  candidate left for the +48 to +94 %.
- Owner's items on the dashboard `today`: E4 (settle Q2 / Q3 himself, his 2026-12-16 decision), D4 (42-S1-05 load
  factors screenshot), D5 (drawing 0655 for SB02, and the 0404 headstock length for SB41 EB P3).

## Superseded (2026-12-17, morning list)
- Today's list (dashboard `today`, v21): E1 pier wall / column weight on SB41 EB + WB then re-run the pier pile comparison (A12); E2 haunch-as-dead-load switch, opt-in, default off, then re-run M* on SB42 / SB41 EB / SB01 (A04); E3 trim `DESIGNER_QUERIES.md` (Q1 answered, see A01); then the owner's items — E4 send Q2 and Q3, D4 the 42-S1-05 load-factor screenshot (A20), D5 drawing 0655 for SB02 (A17).
- Head checked against the remote this morning: both `b63aefc`, tree clean. No code was changed in this session.

## Latest (2026-12-16, design actions step)
- A20 / A21: see `docs/DESIGN_ACTIONS_COMPARISON.md`. Span is not the cause. Blocked on his program's load factors and live-load distribution for 42-S1-05 (one screenshot). SB41 EB is parked at the owner's request.
- D5: SB41 WB bottom bars in (see CURRENT_STATUS 2026-12-16); continuous run done. WB M* sagging is −18.4 % at the peak (no engine change, earlier −21.2 % was a misreading). SB02 waits on a DRG-0655 crop from the owner.
- D3 done (see CURRENT_STATUS 2026-12-16). Next: D5 (SB02 / SB41 WB bars: check whether drawings 0654 / 410766 cover them), D4 waits on the owner's screenshot. Long runs: poll inside the turn, do not rely on a background job after the reply.
- D1 done (A16 bounded: arc offset 0 to 82 mm, 42-S1-05 unaffected, not the cause of V* +40 %). Next: D3 (long background re-run of girder_checks with `setsid nohup`; regenerate COMPARISON_REPORT.md and girder_checks.md).

## Working mode and goal (owner 2026-12-15)

**Goal.** Run the example bridges through analysis and design, compare against the engineers' results, and close the
gaps by engineering means only. A gap closes one of four ways: the comparison is made like for like, a real input
replaces a development placeholder, the designer settles a definition, or a modelling idealisation is corrected.
**Never by changing a number to suit.** Nothing is tuned to hit a report figure.

**How the owner wants it run.** He is on another project and has no time for long text. So:
- the status dashboard is the deliverable, not prose: plan, progress and gaps as diagrams
  (artifact `ed27ff3b-83d9-4947-9f95-56ab32d07c67`, https://claude.ai/artifact/WHXxHKVHBZY75WtBaVeevA);
- the gap-closure plan lives in the dashboard's `actions` dataset, one or more actions per recurring gap, each
  labelled by who it sits with: ours to run / like-for-like scope / needs the designer / blocked on data;
- each working day starts with a short to-do list (the dashboard's `today` dataset, rewritten each session) and we
  go through it together;
- chat replies stay short and point at the diagram.

**Cross-bridge roll-up of the gaps:** `claude/BENCHMARK_SUMMARY.md` in the claude.ai project knowledge.

**Queries out to the design engineer:** written up 2026-12-15 in `docs/DESIGNER_QUERIES.md` (commit `ad0d16b`) and **not yet sent** — carried to the owner's list for 2026-12-17 (item E4). **Q1 (capacity basis) is now answered** from the engineer's own SB01 program output: the report column is phiMu (0.8 x 21,518.3 = 17,214.7), see action A01 — so Q1 comes out of the pack before it is sent (item E3). What goes out is Q2 (SB42 shear and the curved abutment A) and Q3 (the SLS combination and the 3.16 MPa basis), plus the five lower-priority items. Q3 gates the SLS soffit-stress gap on all five bridges.

**The open question with the largest effect** is the capacity basis: against the platform's phiMu the report reads
12-18 % low on all five bridges, but against the platform's nominal Muo on the same girders it reads +2.6 to +9.6 %
(SB02 17,503 vs 17,057; SB42 16,660 vs 15,726; SB41 EB 14,877 vs 13,725; SB41 WB 18,936 vs 17,720). Both are measured.
If the report's table is the nominal Mu, most of that gap is a definition, not an error. SB01's Muo has never been
computed - do that before putting the question to the designer.

## Work queue (owner 2026-11-20: items that need no owner input first, in this order)

**A. No owner input — do in order**
1. ~~SB01 (B12452) HLP positions~~ — checked 2026-11-20: lane widths not in the set → `custom.hlp_lane_lines` Missing - Flagged, moved to B (owner).
2. ~~SB41 WB continuous re-run~~ — done 2026-11-20 (comparison refreshed; HLP does not govern). HLP state export sped up (one response's lines only): combined actions 36 min (was > 100).
3. **Plank decks (14c)**: stages 1 / 1b (sections) 2a (grillage on bearings) and 2b (integral abutments, `supports[].abutment_spring`) done, 3a (RC plank flexure sag / hog + SLS bar stress, `pdf2bim/design/plank_design.py`) done, 3b (shear / torsion, interface shear demand) done; test_plank_design 9/9, test_plank_model 12/12; 3c-1 (girder_checks tool + app read plank results) done; 3c-2 (prestressed planks: losses + staged SLS / ULS) done; plank stage 3 complete; stage 4a SB43 survey done (`projects/B12468/extraction/SURVEY.md`, `plank_supports.json`); stage 4b-1 radial geometry (test_radial 7/7) and 4b-2 radial grillage (`pdf2bim/model/radial.py`, test_radial_model 6/6) and 4b-3 substructure on curved supports (test_radial_model 9/9) done; 4b-4 combined actions and 4b-5 plank design on the radial model (test_radial_model 14/14, girder_checks tool run) done — the radial path is complete end to end; next: the SB43 description (blocked on the owner: MCH0 alignment, geotech k* / pile springs, strand-count query, jacking ratio / ages, design lanes) (ADR-086: `members[].setout` from Table 1, polyline support lines through the sill / deck-end / backfill code), then the SB43 description and the SB41 / SB42 lanes on it; owner: k* backfill + pile springs (geotech report), the 24 vs 22 strand query, jacking ratio / ages; owner: interface shear capacity clause; plan ADR-085 — stage 1 plank sections → 2 side-by-side grillage (bearings or integral) → 3 plank design → 4 SB43 (needs PD6694 soil stiffness from the owner for the integral abutments).
4. **Independent FEA cross-checks (owner approved 2026-11-23, ADR-087)** — verification only, never inside the product:
   - (a) ~~PyNite~~ — done 2026-11-23: superstructure grillage agrees within 0.01 % (test_pynite_crosscheck 6/6); integrated BR13A model added 2026-11-23 (0.05 %, 8/8); frequencies (9/9) and integral (rotational) links (radial integral model, test_radial_model 15/15) added; PyNite item complete. Was: re-solve the closed-form and BR13A / SB41 WB grillages (reactions, girder M / V, first frequencies) and compare with `pdf2bim/model/solver.py` in a test (`tests/verification/test_pynite_crosscheck.py`); dev / test dependency only.
   - (b) ~~**OpenSeesPy** stages 1-3a~~ — done 2026-12-15 (`tests/verification/opensees_model.py`, `test_opensees_crosscheck.py` 32/32, commits on `p4-verification`): closed forms incl. shear and rigid offsets; BR13A grillage Euler to 6e-9 and as built to 1.8e-5 (first independent check of Asy / Asz); integrated model to 1.3e-10 m with pile toes and 148 spring forces below 0.0001 kN; modes to 7.9e-6 / 6.0e-5 once both engines use the same torsional inertia. Two OpenSees limitations pinned by tests (`ElasticTimoshenkoBeam` drops `-jntOffset`'s rigid arms; consistent mass is not consistent with `-jntOffset`). **Next: stage 3b** — the response spectrum, and lumped-at-nodes against consistent-at-centroids, which is the open question behind the up-to-24 % girder EQ moment difference with MIDAS. Still dev / test only, never shipped.
   - (c) **XC** (GPL-3, Docker): watch only — reference if staged construction or fibre sections are added; no code.
5. Optional Studio extras from the dashboard inventory (ADR-068/069): N–M interaction diagram (D-10), section designer (D-13), barrier bolts (D-12), more export formats (D-15).

**B. Waiting on the owner (do not start)**
- **SB43 (ADR-086):** the MCH0 horizontal alignment (IP / radius table, road design drawings — not in the bridge set). (Owner 2026-11-23: build the generalisation now, alignment later.)
- BR13A D-49: HLP400 alone or with half SM1600 (cover sheet silent).
- SB01: travel-lane widths for the HLP lane-line positions (000101 diagram; not dimensioned in the set).
- SB41 WB: stress bar UTS (not on the drawings); span-2 hogging u up to 1.90 at 3.5–10 m from the pier vs the report's envelope; deck bars in single-span girder capacity (would shift benchmarks).
- Older benchmark queries: table 4-29 Mu or φMu; SLS combination / limit; transfer-stress basis (SB42); f'cp in table 4-32 (SB41 EB); MC80 bearing typo; SB01 drawing items.
- MIDAS moving-load export: one native .mct with a moving load (never guess the syntax).
- 4a / 4b clause-referenced design: the location of the licensed codes.
- Pile soil springs (geotechnical appendix); Revit conventions; hosted app with log-in; merge `p4-verification` to main.

**Done since the 2026-11-16 list** (details in `DECISIONS.md` / `CHANGELOG.md`): Tier 1 prestress checks (ADR-072–074); SB41 EB / WB verification; Tier 2 app items (ADR-067, 076); Tier 3 Studio parity (ADR-068, 069, 077–081); continuous spans stages 1–7 (ADR-082); Studio HLP400 (ADR-083); HLP from the cover sheets (ADR-084).
- Known (pre-existing): tests/model/test_mct.py 21/22 — 'dashboard parser ran' fails inside the external BR13A dashboard's AN.parseMCT (`M.mats[e.mat]` undefined); our writer's round trip passes.
- Do not run `git stash` while a chain runs (it swaps the shared code under the running process).

**Rule:** read this file first, then `CURRENT_STATUS.md`. Then:
1. `git fetch`;
2. compare the branch heads below with the remote;
3. check for uncommitted work;
4. resume from the last verified checkpoint.

If this file and the repository disagree, the repository wins: fix this file. **Working mode:** autonomous (ADR-018). Ask the owner only about safety, validity, licensing or irreversible actions.

## 1. Last verified checkpoint

**2026-11-17 stop point:** Studio 3D frame finished and published (ADR-071). Commands run: `node studio/tests/test_engines.js` 47/47, `node studio/tests/test_core.js` 12/12, `SUB=0 node studio/tests/regress_dump.js new.json` compared with the three-freedom baseline (4.6e-11; the baseline JSON was a scratch file, regenerate from commit before the frame work if needed), browser check of every tab with no errors. Follow-ups, not started: more modes or a static correction so the earthquake captures 90 % of the mass; substructure in the 3D view; piers of multi-span bridges as members. Deflection animation added to the 3D page (`studio/src/ui3d.js`, UI only; browser-checked every source, 0 errors; girder-alone mid-span 37.6 mm equals 5wL⁴/384EI). Limits: no prestress camber/creep in the dead-load shape; truck is wheel loads only (no lane UDL, no DLA), lane against the left kerb. Next task: Tier 1 item 1 (platform prestress checks).

| Item | Value | Verified by |
|---|---|---|
| Working branch | `p4-verification` (from `p3-model` @ `c378d73`); `p3-model` is closed (fixes only) | `git branch -vv` |
| Head | `git log -1 origin/p4-verification`; must equal the local HEAD | `git ls-remote` |
| Tests (executed 2026-10-26) | full suite, tree = `fd8c85a`: 53 scripts, 586 / 586 assertions PASS (35 asserting scripts); 18 print-only ran; test_mct rerun on `0147d4b` 16 / 16 | `baseline/BR13A/test_run.md` |
| Dashboard build | unchanged since v45 (sha256 `710b259d2c7117d0…`) | no `src` / `base` change |
| Full suite record | `baseline/BR13A/test_run.md` (tree `fd8c85a`) | executed 2026-10-26 |

**Branch stack (none merged; the owner controls `main`):** `main` 8a60b74 → `step-b2-br13a` 42dcec7 → `docs/p0-architecture` 7d00263 → `p0.1-baseline` 0d36579 → `p0.2-format` f1fdc7a → `p0.3-standards` ff93af7 → `p1-geometry` 5e91a8f → `p2-sections` e476e99 → `p3-model` c378d73 → `p4-verification`.

## 2. Stage status

- **P0, P0.1:** done; awaiting owner review (non-blocking, ADR-018).
- **P0.2 format 0.2:** DONE (ADR-017).
- **P0.3 standards framework:** DONE (ADR-019). **Content is NOT approved:** 63 entries `code-extracted-unverified`.
- **P1 geometry:** DONE (`P1_GEOMETRY_METHOD.md`, ADR-020). **BR13A geometry is PROVISIONAL** (uses the proposed D-34).
- **P2 sections:** DONE (`P2_SECTIONS_METHOD.md`, ADR-021). **PROVISIONAL** (uses D-35 / D-36).
- **P3a model + solver:** DONE (`P3_MODEL_METHOD.md`, ADR-022). BR13A model PROVISIONAL (D-34…D-38).
- **P3b stage 1–2 integrated model:** DONE (`P3_MODEL_METHOD.md` §5, ADR-023). BR13A PROVISIONAL (D-34…D-41). Findings F-5, F-6.
- **P3b stages 3–5:** SDL, MIDAS .mct writer, modes — DONE (`P3_MODEL_METHOD.md` §6, ADR-024). The .mct awaits the engineer import test.
- **P3c stage 1 traffic:** DONE (`P3_MODEL_METHOD.md` §7, ADR-025). Findings H-4, H-5.
- **P3c stages 2–5:** thermal, horizontal, wind, earthquake — DONE (`P3_MODEL_METHOD.md` §8, ADR-026).
- **P3c AS 5100.2 combinations:** DONE (`P3_MODEL_METHOD.md` §9, ADR-027). Findings M-4, H-8.
- **P3c close-out:** girder and sill responses, combined-action schedule — DONE (§9.1, ADR-028).
- **P4:** plan drafted (`docs/P4_PLAN.md`, owner review non-blocking). **P4.1 concurrent traffic actions: DONE** (§1, ADR-029). **P4.2 concurrent combinations: DONE** (§2, ADR-030). **P4.3 signed earthquake / pile resultants: DONE** (§3, ADR-031 — method for the engineer to confirm). **P4.5 stage 1 flexure: DONE** (§4, ADR-032). **P4.5 stage 2 SLS + N–M: DONE** (§5). **P4.5 stage 3 shear / torsion: DONE** (§6). **P4.5 stage 4a benchmark + stations: DONE** (§7, ADR-033). **P4.5 stage 5 losses / inputs / ULS flexure: DONE** (§8, ADR-034, D-42). **P4.5 stage 6 staged SLS / minimum strength: DONE** (§9, ADR-035). **P4.5 stage 7 SLS free strains: DONE** (§10). Shear at stations waits for fitments.

## 3. Next actions

**Start here (2026-10-26 handover):**

- **Transverse section fixes DONE** (`cac0e3f`): slab J = b·d³/6, VALUE; cross girder offset CC.
- **P4-6 grillage torsion DONE** (`376a58d`, ADR-041): `girder_J_factor` = 1.0 (Assumed). See ADR-041.
- **P4-7 solid-end shear DONE** (`f1b3532`): `solid_end_geometry()` + `checks_along()` solid branch + reporting guards.
- **Awaiting owner re-import** of `BR13A.integrated.mct` with BNDR-GROUP fix (`d135add`+`cac0e3f`).
- **Moment releases at rigid-arm ends DONE** (`35b3719`, ADR-042): Iy release at W1/W2 ends; `*BEAMEND` UNVERIFIED in MCT.

0. **Owner instruction 2026-10-26 (ADR-040):** BR13A is for software development; assume reasonable code / practice values where the drawings are silent, keep them changeable (Assumed + replace_with, Query Register). D-34 … D-46 accepted; no proposed decisions; tools run without `--allow-proposed`.
1. **Fitments (D-1, D-45):** current peak u=2.79 governed by uV from torsion; solid-end stations now checked (low u). Awaiting actual fitment schedule from drawings (D-45 is Assumed N12 2L @ 100/200; D-1 Assumed).
2. **Moment releases at rigid-arm ends:** DONE (`35b3719`, ADR-042).
3. **Viewer / dashboard refresh DONE** (`13d46ef`): girder_checks regenerated; viewer rebuilt via new `build_viewer.py`.
4. **P6:** a second single-span Super-T from its PDFs (owner to supply).
5. Keep the generality guard green. Full suite ≈ 80 min.

## 4. Do not

- Do not mark any standards value `checked` / `approved`. Only the owner or the reviewers they nominate may, with an authorised copy (ADR-009).
- Do not copy clause text from the Standards. Store clause references and the minimum numbers only.
- Do not change dashboard engine code without re-running the baseline (T1 exact).
- Do not merge, force-push or delete branches.

## 5. Open items for the owner (non-blocking)

- **D-3:** girder end region (uB 1.17, uL 3.97 at x = 0.75 m; no solid-end zone defined).
- **BR13A 0.2 migration:**
  - the unit of D-6's original 34950 (probably mm);
  - significance levels for high-impact values.
- **H-2:** plots drawn with NaN coordinates (fix now or later).
- **D-34 … D-38:**
  - accept the BR13A support-line bearing (44.029166°), the 13 Super-T shape rows (incl. ttf 90) and the cross girder 800 × 1065;
  - replace the haunch (Assumed 0 mm);
  - confirm the 2000 END DIAPHRAGM reading (Task B-1).

- **D-39 … D-41** (P3b): sill setout, elastomer layer 12 mm (Assumed), bearing seat RLs (girder assignment by order).
- **F-5:** bearing positions — abutment drawings vs GA girder setout, 50–530 mm apart. Which is right?
- **F-6:** seat-to-soffit gap 100–127 mm vs the Assumed 150 mm bearing height.
- **MIDAS import test** of `projects/BR13A/model/BR13A.integrated.mct` (checklist `.mct.md`); a native export with one nodal load, one point spring and one elastic link would remove the unverified syntax (X-2).
- **H-3:** the dashboard's modal / earthquake mass double-counts the deck strips (+9.8 %): fix in the dashboard now, or leave it until P3c replaces that analysis?
- **H-4 / H-5 (traffic, dashboard):**
  - the default lane layout is never swept (G4 M ×1.33, outer bearings up to ×3.15);
  - the one-node bearing "lines" overstate inner-bearing reactions (up to +44 %) and understate girder moments (1–6 %).

  Were any dashboard traffic results already used outside the platform?
- **M-3:** temperature / shrinkage restraint forces at the fixed abutment are sensitive to the bearing idealisation. The restraint-block / dowel detail would settle the bearing model.
- **M-4:** combined minimum at bearing A-G4 is uplift on the P3b model (ULS −162 kN, SLS −37 kN), mostly from the Assumed shrinkage (300e-6) through the fixed-abutment restraint. Check in MIDAS / with the bearing detail.
- **Earth-pressure fill category** (controlled fill SOc or other SOo): not in the description; the combinations use SOo (provisional).
- **E-1:** the reference spreadsheet behind the dashboard's dgBench (2.4 m composite trough, 120 strands) — to confirm the benchmark and the add-in's dn / dv definitions.
- **BR13A design inputs:** strand MBL / fpb, fitments, deck bars (drawings); the strand / bar layout is an Assumed placeholder (D-1).
- **ADR-031:** earthquake concurrency (CQC most probable values) and the pile response-ellipse resultant with linear 100 / 30 — confirm the method before design use.

  Once these are settled, geometry, sections and the model are no longer provisional.

## 6. Setup (cloud workspace)

```bash
git clone https://github.com/Masoud140/pdf2bim-platform.git && cd pdf2bim-platform
git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' && git fetch origin && git checkout p3-model
./build.sh && sha256sum dist/BR13A_grillage_dashboard.html      # 710b259d2c7117d0...
export NODE_PATH=/opt/npm-tools/node_modules
python3 tests/schema/test_schema.py && python3 tests/schema/test_format_0_2.py && python3 tests/standards/test_standards.py && python3 tests/geometry/test_geometry.py && python3 tests/sections/test_sections.py && python3 tests/model/test_solver.py && python3 tests/model/test_builder.py && python3 tests/baseline/test_baseline.py
```
