# Current status — 2027-01-03

## 2027-01-03 — nothing moved on 2 January; the head-recording method is fixed rather than corrected again; A26 on its fourth carried day

- **Repository state verified.** Branch `p4-verification` head at the start of today was **`bd3706e`** (the
  2 January daily position, 2 Jan 07:09). The 2 January entry below records **`884d3cc`** because it was written
  before the commit carrying it — the **third consecutive day** of that error. **From today a daily entry records
  the head as the commit that carries it**, and the head is read from `git log -1`, never from a line in this
  file. `bd3706e` is **docs-only** — no code changed, no stage moved, no test result changed. `main` untouched at
  **`dfbcb30`**, tree clean, remote agrees. **Suite not re-executed** — no engineering changed — so **1041 PASS /
  1 FAIL across 53 python suites** stands.
- **A26 stays first and is on its fourth carried day.** Promoting it to first on 2 January did not move it.
  Transfer compression exceeds on **40 of 45 built girders**; on SB01 G01-01 it is the only failing check, and
  until it is settled P8.3 returns an empty feasible set on four of the five bridges.
- **T36's record entry is still open and was re-verified in the repository, not taken from the note.**
  `projects/B12452/B12452.bridge.0.2.json` carries `design.girder_options` with `rows` only — **no
  `aggregate_size` key at all**. ADR-128 and S-7 are committed; the Missing — Flagged entry is not. Shear and
  torsion stay *not evaluated* on every design candidate.
- **`actions` and `stages` needed no regeneration.** `docs/gap_register/actions.csv` unchanged at **27 rows** and
  in agreement with the dashboard. Today's list as issued is committed at
  `docs/gap_register/today_2027-01-03.csv`. **No engineering number changed.**

---

## Superseded — the 2 January entry, kept as the record of what was issued. ITS HEAD CLAIM OF `884d3cc` WAS THE HEAD IT WAS WRITTEN AGAINST; the head on 2 January evening was `bd3706e`

## 2027-01-02 — nothing moved on 1 January; the recorded head was two commits stale and is corrected; A26 promoted to first

- **Repository state verified and a note CORRECTED.** Branch `p4-verification` head is **`884d3cc`**
  (`docs/AGENT_TEAM_START_PROMPT.md`, 1 Jan 07:21), **not `31f7c01`** as the 1 January entry below claims. Both
  intervening commits are **docs-only** — no code changed, no stage moved, no test result changes. `main`
  untouched at **`dfbcb30`**, tree clean, remote agrees. **Suite not re-executed** — no engineering changed — so
  **1041 PASS / 1 FAIL across 53 python suites** stands.
- **A26 is now first on the daily list.** Third day carried, nothing moved toward it, and until it is settled
  P8.3 returns an empty feasible set on four of the five bridges. Transfer compression exceeds on **40 of 45
  built girders**; on SB01 G01-01 it is the only failing check.
- **T36's record entry is still open and was verified in the repository, not taken from the note.**
  `projects/B12452/B12452.bridge.0.2.json` carries `design.girder_options` with `rows` only — **no
  `aggregate_size` key at all**. ADR-128 and S-7 are committed; the Missing — Flagged entry is not. Shear and
  torsion stay *not evaluated* on every design candidate.
- **The `actions` register now has a committed source**, `docs/gap_register/actions.csv` (27 rows), which is what
  `docs/GAP_REGISTER_ADDENDUM.md` had asked for since 31 December. **A26 added, A27 added, A14 corrected** after
  eight days to *Needs the designer*. **No engineering number changed.**

---

## 2027-01-01 — nothing moved overnight; T36 re-framed by measurement and parked as S-7 (ADR-128)

- **Repository state verified, notes found accurate.** Branch `p4-verification` head **`31f7c01`**, `main`
  untouched at **`dfbcb30`**, tree clean, remote agrees. Nothing has moved since 31 December evening, so neither
  this file's 31 December entry nor `NEXT_SESSION.md` needed correcting. **Suite not re-executed** — no
  engineering changed — so **1041 PASS / 1 FAIL across 53 python suites** stands.
- **T36 is not an extraction item (ADR-128).** `design.girder_options.aggregate_size` is **Missing — Flagged**
  on the five SB bridges with drawing 0700 naming TfNSW D&C B80 instead of a number, **absent entirely on
  B12452 (SB01)**, and present only on two other bridges that do not transfer. Moved to the standing register as
  **S-7**. **Shear and torsion stay *not evaluated* on every design candidate until the designer answers**, which
  is now stated on every output. No number was read out of a standard and none was copied between bridges.
- **A26 remains the critical path and is untouched.** Transfer compression exceeds on **40 of 45 built girders**
  across four of the five bridges, and on SB01 G01-01 it is the only failing check. Until it is settled P8.3
  returns an empty feasible set on four of the five bridges.

---

## 2026-12-31 (evening) — P8.3 AND P9.4 ARE BUILT AND HAVE RUN ON A REAL BRIDGE. The circle is closed by changing how it worked, not by closing items as a queue (ADR-125, ADR-126, ADR-127)

**Owner instruction:** *"I want to close all items and move to next step which is creating agents for design as we
talk before. I am tired of repeating same circle. Write everything on repository and move on the agents."*

- **Suite re-executed in full: 1041 PASS / 1 FAIL across 53 python suites**, every JS suite green. That is 992
  plus exactly the 49 new assertions (24 design engine + 25 designer), so **nothing regressed**. The single
  failure is still the deliberately unfixed font-blocked `mct writer P3b`. Both new suites are registered in
  `tools/run_suite.py`.
- **One defect in the new tests, found by the suite and fixed before this entry was written.** They were first
  written as `unittest` files, which the suite reported as **0 PASS / 0 FAIL** — they ran, but the runner counts
  `^PASS` / `^FAIL` lines and saw none, so a future failure would have shown only as a non-zero exit. *A test the
  suite does not run is the defect class this project keeps finding, and a test the suite runs but does not
  count is the same defect wearing a different hat.* Both files now emit the repository's PASS/FAIL convention.
  **One assertion in the engine suite is cache-gated** (`P83_SECTIONS_PICKLE`) because `build_sections` is 63 s;
  without the cache it prints SKIP and the suite reads 23, not 24.

**Read this first: the three previous attempts at "close all items" closed them as a QUEUE and built nothing
(ADR-114 is explicit that it *"confirms P8.3 is blocked"*). That is the circle. This time the block itself was
removed.**

- **P8.3 is built** — `pdf2bim/design/engine.py`, the forward design engine v1, on an acceptance test **restated
  provisionally** by ADR-125: *the platform's design must be no less conservative than the engineers' on every
  check the platform can evaluate*, in place of membership of the feasible set. Chosen because it is the only one
  of the three recorded options that **relaxes nothing** — a candidate failing any evaluated check is still never
  feasible. **T32's register entry stays open**; confirming or replacing the restatement is still one sentence
  from the owner, and every output says so. Tests `tests/design/test_engine.py` **24/24**.
- **P9.4 is built** — `pdf2bim/agents/designer.py`, the Design engineer as a `Role` on the existing P9.0 harness.
  No new framework. It produces **no engineering number**: every figure in its artefact is read out of the engine,
  which reads each one out of the existing tested checks. `tools/new_description.py` and `tools/query_register.py`
  are **absent from its allowlist**, so it cannot write a description or clear a query, and `accept_decision` is
  refused at construction. Tests `tests/agents/test_designer.py` **25/25**.
- **It has RUN, on a real bridge, at tier 2** — SB01 (B12452) G01-01, frozen actions from a real
  `combined_actions` (622 s), 9 candidates in **220.9 s**. Artefact
  `projects/B12452/check/2026-12-31_design_G01-01.md`, run record under `projects/B12452/agent_runs/`.
  **This is the first design run in the project's history and it did not have to be a replay.**
- **The run returned a FINDING, not a design: the feasible set is EMPTY (`no_selection`).** That is the honest
  outcome and the one ADR-125 anticipated — *no feasible candidate is a finding about the checks or the
  constraints, and neither is fixed by moving a number.* The engine had exactly one way to produce a design here,
  relaxing the check the candidates fail, and it does not have that move.

### The three findings that came out of building it, and the second one is the important one

1. **The restated test is GAMEABLE on tier 1, found before it was ever quoted (ADR-125 finding 1).** Every
   tier-1 check (transfer, debonding, development, cover) *improves as prestress is removed*, so a conservatism
   test run on them alone is passed by **under-designing**: on SB01 G01-01 the cheapest tier-1-feasible candidate
   is **8 of the drawing's 48 strands**, beating the engineer on all four compared checks while failing
   serviceability and strength unevaluated. That is the ADR-090 defect with the sign flipped. `conservatism()`
   now **refuses at tier 1** and `designer.design()` refuses the artefact — doubled deliberately, pinned by three
   assertions.
2. **"Two of the five" understated it: the transfer compression check exceeds on FOUR bridges and 40 of 45
   girders (ADR-125 finding 2).** For five days every statement of T32 said the engineers' own girders fail a
   platform check on *two*, naming SB41 EB at u = 1.07. The **committed** `girder_checks` records give SB01
   **1.09** (14/14), SB02 **1.10** (4/4), SB41 WB **1.23** (18/18), SB41 EB **1.07** (4/4), SB42 0.97 (0/5).
   **SB41 EB is the mildest of the four and is the one that was named; SB41 WB at 1.23 is the worst and has never
   appeared in any decision record.** No number was moved to produce that table — it is read out of the committed
   files, and the engine reproduces SB01's 1.0901 against the committed 1.09 independently.
3. **A full step-2 sweep does not fit the ADR-113 ceiling (ADR-126 finding 3).** `checks_along` is 32 s per
   candidate, so 25 candidates is ~800 s against the 600 s default. The run used step 6 and an explicitly raised
   ceiling; `DESIGNER_CEILING_S` **stays at 600 s**. A bisection over strand count was considered and **rejected**
   — it assumes a monotonicity the data contradicts (finding below).

### What the run says about where the engineering problem actually is

On the as-drawn 48 strands, **transfer compression 1.090 is the ONLY failure.** Beside it: SLS stress **0.679**,
SLS with thermal **0.079**, ULS bending **0.887**, cover **0.836**, minimum strength **ok**, debonding **ok**,
development **ok**; shear **not evaluated** (`aggregate_size` missing) and therefore not counted as passed.

A check that **40 of 45 built girders fail while every other check on those girders passes** is far more likely a
platform-side modelling or input question than a fleet of overstressed girders. **That is now A26 and it is the
highest-value engineering item on the platform's side.** It is not settled, and nothing was moved toward it. The
conservatism test is deliberately insensitive to it: it compares platform against engineer on the *same* check, so
a common-mode error there cancels.

**Also measured: no prefix of the fill order is detailable on this girder** (ADR-126 finding 2). The sweep is
non-monotone in five checks because the drawing's debonding is attached to particular positions. So the window is
empty *for the search order*, which is not the same as empty for the design — and the consequence is that
**debonding is a design variable and P8.3 v2 must design it with the strand count**, not inherit it position by
position.

### The circle itself, fixed rather than complained about (ADR-127)

`docs/STANDING_DESIGNER_REGISTER.md` now holds the items only the designer can settle, with every measurement
needed to answer each in one place. The daily list carries **one line pointing at it** instead of restating three
items for the twelfth consecutive day. Nothing is assumed, every affected row stays on its conservative reading,
and the register gate is untouched. **The platform no longer blocks on any of them:** a stage either proceeds on a
provisional restatement that relaxes nothing, or carries its limitation in full on every output.

### Still open and honestly not done

- **T33 — the stale SB41 WB SLS soffit row** (published 9.72 MPa / +217.8 % against 7.23 / +136.3 % from the
  current code). **Not attempted today.** Isolating which of the bars, the development-length cap or ADR-115
  moved it needs the comparison re-run at three commits, which is three envelopes — hours, not minutes. Carried as
  **A27**.
- **T34 — the writers destroying the record on re-run** (32 lines against the committed 196). **Not attempted.**
- **Shear is unevaluated on every candidate** because `design.girder_options.aggregate_size` is absent. One
  Direct value from the drawings would close it and it is the cheapest thing on this list.


## 2026-12-31 (morning) — position verified, one stale head corrected, today's list issued; no engineering moved

- **Head correction.** `p4-verification` head is **`0c6bcb2`**, not `8787cb6` as yesterday's `NEXT_SESSION.md`
  header and the dashboard's `stages` / `actions` / `today` notes all said. `0c6bcb2` adds
  `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` and nothing else — **no code changed, no stage moved, no test result
  changes.** `main` untouched at **`dfbcb30`**; tree clean; remote agrees. All four notes corrected this morning.
- **Suite not re-executed**, because nothing in the engineering has moved since T29/T30/T31. The 30 Dec record —
  **992 PASS / 1 FAIL across 51 python suites**, every JS suite green, the single failure the deliberately unfixed
  font-blocked `mct writer P3b` — stands as the current one.
- **Today's six (dashboard `today` v60): two are ours, four are the designer's.** Ours: **T33** isolates what moved
  the SB41 WB SLS soffit row (published 9.72 MPa / +217.8 % against 7.23 / +136.3 % from the current code, same
  girder, same combination row, same unchanged Ms\*; cause not attributed between the A17 bars, the
  development-length cap and ADR-115) and **T34** stops the five comparison writers destroying the record when
  re-run in place, which is worth doing **before** T33's re-runs. The designer's: **T32** (one sentence, 2nd day,
  blocks P9.4), **T35** (new — one GA sheet of an already hand-extracted bridge plus an API key, without which
  P9.3 stays built, 40/40 and never run on a drawing), **T5** (2 min, 2nd day), **T7** (12th day). **T27** held
  over again.
- **Nothing was assumed, and no figure was changed to suit a report figure.** No Query Register entry was accepted;
  `tools/query_register.py` refuses AI acceptance and that gate stands.

## 2026-12-30

## 2026-12-30 — all three of mine are DONE; the three that are the designer's are untouched and still his (ADR-122, ADR-123, ADR-124)

- **Suite: 992 PASS / 1 FAIL across 51 python suites**, every JS suite green. That is 930 plus exactly the 62 new
  assertions (18 seeded-scope + 40 extractor + 1 auditor + 3 hog), so **nothing regressed**. The single failure is
  still the deliberately unfixed font-blocked `mct writer P3b`. The two new agent suites are registered in
  `tools/run_suite.py`, because a test the suite does not run is the defect class this project keeps finding.
- **T29 done (ADR-124) — the oldest carried risk on this branch is closed.** B12459 (SB41 WB) re-run end to end on
  the current code, abutment rows checked against `docs/A10_SHARED_ABUTMENT_GROUP.md` before any was read.
  **10 of 10 piles reproduce the published figure to the kilonewton** (largest difference on twenty figures:
  0.5 kN) and **all six published comparison rows come back identical, governing combination names included.** A
  confirmation nobody looked for fell out of the same run: whole-pile minus head is constant per abutment
  (294.2 / 321.3 / 334.3 kN) and its ULS-to-SLS ratio is **exactly 1.200** on every pile — the two readings differ
  by precisely what the published notes say they differ by.
- **T30 done (ADR-122) — and it found two real defects, which is what a seeded fixture is for.** On the records as
  the defects were actually written (`337523d`, `662861d`), P9.2 missed **both** decisions its acceptance test
  names: `as above` notes carried no scope, so three pier ULS rows were silent while their SLS twins flagged; and
  a preamble clause naming no subject reached no row, so **0 of 13 rows flagged on the record ADR-092 was raised
  against**. SB01 flagged and SB02 did not, on wording alone. Both fixed in the *reading*, no threshold touched.
  **Effect on the live record: P9.2's "12 open scope flags" was 23** — eleven were missed, each verified by hand
  before the fix was kept. **No published number moves.** Fixture 3 (`age_deck_cast`) passed **15/15 with the
  defect present** — ADR-096's shape again — and is now pinned.
- **T31 done (ADR-123) — P9.3, the Extractor, built as a Role on the existing harness.** The extraction pipeline
  was already the right shape (reader proposes, verify decides); what was missing was a **deterministic score**,
  and without one "the extractor did well" is an opinion. Recorded design decision: **a quoted value that
  disagrees with the hand extraction is a disagreement, not an invention** — counting it as one would make the
  score reward agreeing with the hand extraction, the same defect as rewarding agreement with a design report
  (ADR-090), and the hand side has been wrong three times here. **NOT run on a drawing**: `reader.py` needs an API
  key and the PDFs, and no PDF is in this repository. What ran is a replay off the hand description; its 6.1 %
  recall is a property of the fixture and **is not a result**.
- **THREE FINDINGS FROM T29 THAT WERE NOT ASKED FOR**, set out in full in ADR-124:
  1. **The SB41 WB SLS soffit row is stale.** Committed table and preamble both say **9.72 MPa (+217.8 %)**; the
     re-run gives **7.23 (+136.3 %)** on the same girder, same combination row, same unchanged Ms\*. The φMu row on
     that same girder *was* re-run and recorded by hand, and the re-run reproduces that hand figure exactly — so
     the change was carried into the record for capacity and not for the SLS stress beside it. **Cause not
     attributed**: which of the bars, the development-length cap or ADR-115 moves it has not been isolated.
  2. **The two pier pile rows were never re-issued on the head reading** — ADR-103 covered the 28 abutment rows
     only. The re-run puts them on the head with the A12 wall in the table and the arithmetic reconciles to the
     kilonewton (8,660.3 + 1,013.0 = 9,674; 13,043.1 + 1,215.6 = 14,259) against the committed 9,498 / 14,132.
     Whether they should be re-issued is **A23's question and the designer's** (T5, open). No row changed.
  3. **Re-running a writer in place DESTROYS the record** — 32 lines against the committed 196, every hand-added
     update section gone. **ADR-115 made the writers emit the right figure; it did not make them emit the right
     report**, and nothing said so. The committed file was restored immediately and the re-run kept outside the
     repository. **No published row was changed by this run.**
- **MASOUD'S THREE ARE UNTOUCHED AND REMAIN HIS.** T5, T7 and T32 were put to him in this session and no answer was
  given. **No AI answered them and none will**: `tools/query_register.py` refuses AI acceptance, and ADR-101 is the
  evidence for why that gate exists — an inference that looked reasonable was later shown to be the opposite, and
  adopting it would have made three bridges of pile rows wrong invisibly. **T32 is the one that blocks the design
  half of the agent work**: P9.4 sits behind P8.3, whose acceptance test cannot be met as written, and restating it
  is one sentence from him.

## 2026-12-30 (morning) — position verified against the repository, today's list issued, three dashboard notes refreshed

- **Nothing in the engineering has moved since T28.** `p4-verification` head is **`3aa69d9`** (T28, ADR-121),
  which is the commit carrying the 29 Dec notes; `main` untouched at **`dfbcb30`**; working tree clean; remote
  agrees; **no commits on 30 Dec** before the one carrying this entry. The suite was **not** re-executed because
  no code has changed, so T28's **930 PASS / 1 FAIL** across 49 python suites with every JS suite green stands as
  the current record — the single failure still the deliberately unfixed font-blocked `mct writer P3b`. A fresh
  clone still needs `git fetch --unshallow` and `./build.sh` first.
- **Today's list (dashboard `today` v58) — all six carried over, because the 29 Dec list was issued late and none
  of it was worked.** Mine, none needing anyone: **T29** re-run one bridge on the fixed pile-row reading and check
  its rows against `docs/A10_SHARED_ABUTMENT_GROUP.md` before any is read — **first for the fourth session
  running**; **T31** P9.3 the Extractor; **T30** the three remaining seeded-defect fixtures. His: **T32** restate
  P8.3's acceptance test (one sentence, gates P9.4), **T5** (two minutes, still the best value), **T7** (Q4b,
  tenth day, carries the whole SB42 SLS row). **T27 held over, not dropped.**
- **One thing verified in the tree rather than read from the notes:** `pdf2bim/agents/` holds `harness.py`,
  `checker.py` and `auditor.py` and **no extractor**. P9.3 is therefore genuinely unbuilt and genuinely
  unblocked, and it is the one piece of the owner's agent direction that needs nobody. **T29 still sits ahead of
  it**: ADR-115's pile-row fix is pinned on synthetic input only, so any pile row read today rests on a fix no
  bridge has exercised.
- **Three dashboard notes refreshed, no row data changed.** `stages` carried head **`6ae68d4`**, one commit
  stale — corrected to `3aa69d9`, and T28's envelope bound added. `actions` re-checked: **no gap action has
  moved**, A14's 29 Dec correction still governs as the one stale row, and T28's bound is now recorded there too
  — of the 67 distinct comparison-row items almost everything still unswept is an **SLS envelope**, out of reach
  **by construction** under the 600 s ceiling, and **A08 can never be checked independently of the platform**
  because `tools/sls_stress_split.py` reproduces its own soffit figure exactly. That is why T7 has reached a tenth
  day and why no further independent route appears on today's list.

## 2026-12-29 — T28 done, and its plan was wrong in an instructive way (ADR-121)

- **T28's plan was a route for the bearing reactions; there are three bearing rows and all three are SLS
  envelopes**, which include live load and need a model the 600 s ceiling will not admit. Recorded as wrong
  rather than quietly swapped.
- **That bounds the whole sweep:** of the 67 distinct comparison-row items, almost everything still unswept is an
  **envelope** — girder M\*/V\*, pile N, bearing N — out of reach **by construction, not by omission**. The SLS
  soffit stress is different: `tools/sls_stress_split.py` reproduces the platform's figure *exactly*, so it is
  not independent of it and never will be.
- **What was reachable and was checked: the pier-stack weight**, whose derivation the reports write out in full.
  **3 of 3 consistent** — P1 2,285.4 vs 2,286; P2 2,249.3 vs 2,249; P3 941.2 vs 941 with its two Ø1.200 columns
  counted — and all three divisions reproduce the stated per-pile figures. It belongs to **A12**, which added that
  stack to every pier pile row and moved every one **further** from drawing 0201, so a slip would have read as an
  engineering finding rather than a mistake.
- **Not an independent route and not reported as one:** the dimensions come from the row, only the concrete
  density from the description. **Tests 16/16**, and the half that matters is the **seeded slips** — wrong
  density, wrong division, wrong pile count, mistyped total, each planted and each caught, because a checker that
  only ever says "consistent" is worth nothing.
- **For the agent / design approach the owner starts next:** the harness already exists (P9.0) with two roles on
  it that have met their acceptance tests; **a design agent (P9.4) is blocked behind P8.3, which ADR-114 holds for
  a substantive reason** — the engineers' own girders fail a platform check on two of five bridges, so a design
  run would either declare the built bridges infeasible or be relaxed until it accepts them; **nothing an agent
  designs can carry a compliance claim** while gate 1 stands; and **P9.3, the Extractor, is the agent that is not
  blocked and needs nobody.** Set out in full at the top of `docs/NEXT_SESSION.md`.
- **A correction to this morning's list, which issued T28 as *"the bearing reactions come from tributary areas
  and Direct deck geometry with no solver — the same shape as the pile shaft route that worked"*. That premise
  was wrong.** The bearing rows are **envelopes**, so tributary areas reach only their permanent part, and no
  permanent bearing figure is recorded in any row to check against. The list was right that the bearings were the
  next thing to try and wrong about why they would work; recorded here rather than quietly swapped.

## 2026-12-29 (morning) — position verified against the repository, today's list issued, one stale dataset row corrected

- **Nothing has moved since 28 Dec.** `p4-verification` head is **`6ae68d4`** (T26, 28 Dec 12:13), which is also
  the commit carrying the 28 Dec notes; `main` untouched at **`dfbcb30`**; working tree clean; remote agrees;
  **no commits on 29 Dec** before the one carrying this entry. The **914 PASS / 1 FAIL** record of 28 Dec
  therefore stands as the current one — the suite was **not** re-executed because no code has changed, and the
  single failure is still the deliberately unfixed font-blocked `mct writer P3b`. A fresh clone still needs
  `git fetch --unshallow` and `./build.sh` first.
- **Two corrections to `NEXT_SESSION.md`'s header.** It carried an unresolved placeholder, `<T26>`, in its commit
  chain, and implied the notes sat on a commit *after* T26. **T26 and the notes are the same commit, `6ae68d4`.**
  The body of the notes was correct; only the header was wrong. It now states the verified position and when it
  was verified.
- **One stale dashboard row corrected, and it is not new work.** The `actions` dataset still read **A14** as
  *Ours — can run now / Part done*. **A14 left our side on 25 December** (ADR-104, `docs/A14_HOG_BAND.md`,
  `tests/design/test_hog_stack_bound.py` 15/15): after the single-input band (ADR-097) the combined bound was
  measured **exhaustively**, 432 runs per girder, and the unknown inputs **cannot reach drawing 109201 Table 1's
  hog even all at once** — baseline transfer 48.4 against 41 mm (+17.9 %), 28 d 89.5 against 53 (+68.8 %), 90 d
  106.5 against 60 (+77.5 %). The row should read *Needs the designer*, and the question left is which creep and
  shrinkage model his 60 mm was computed on. The dataset row was never rebuilt after 25 Dec; its note now
  governs.
- **Today's list (dashboard `today` v56), issued and not yet worked — three mine, three his.** Mine, none needing
  anyone: **T29** re-run one bridge on the fixed pile-row reading and check its rows against
  `docs/A10_SHARED_ABUTMENT_GROUP.md` before any is read — **new, and first, because no bridge has been re-run
  against ADR-115 and that caveat is now in its third session**; **T28** the bearing-reaction route, carried over
  unchanged; **T30** the per-pile-versus-shared and wrong-critical-member seeded fixtures. His, all three closed
  in the queue on 28 Dec (ADR-119) and unanswered, listed so the cost of each closure stays visible: **T5** (A23,
  two minutes, still the best value), **T7** (Q4b, ninth day, carries the whole SB42 SLS row), **T27** (record
  only, now also carrying ADR-120's unnamed `edge_flange_setback` in the five D-1 preambles).
- **The engineering is where 28 Dec left it, and nothing below was touched today.** §6's design gate is met on
  **no bridge in this set**; **SB41 EB u = 1.07** and **SB42 SLS 7.13 against 3.16 MPa** still do not pass with
  **no test corresponding to either**; ADR-110's **+2 %** capacity overstatement still stands on every capacity
  comparison; gate 1 still means **no compliance claim is possible** about any of the five bridges; and **no gap
  action is runnable on our side** without a drawing, a clause, a report figure or a definition. **Nothing was
  adopted, no description changed, no value accepted, and no engineering number moved to suit a report.**


## 2026-12-28 (fourth) — T26 settled: the runs DO rest on an unapproved 40 mm, and it is worth almost nothing (ADR-120)

- **Answer: yes, and it is immaterial.** Both halves matter and neither should be reported without the other.
- **That the runs rest on it is measured, not inferred.** `edge_flange_setback` is **Missing-Flagged on all
  eleven benchmark descriptions**, each carrying a **proposed, AI-authored, unapproved 40 mm, tag Assumed,
  decision D-1**. With `allow_proposed=False` `build_geometry` **raises** on that field — **the geometry cannot be
  built at all without it**. So every benchmarked run used it, and an edge girder's outer flange, composite
  section and φMu rest on it. Four of the six benchmarked capacity rows are edge girders.
- **What it is worth** (`tools/edge_flange_sensitivity.py`, SB42 42-S1-05 mid-span, varied at source over
  0 / 40 / 100 mm, nothing adopted): the soffit section modulus **Zb moves +0.14 % to −0.22 %**; Ix +0.48 % to
  −0.73 %; the outer deck half-width +2.3 % to −3.4 %. **Against SB42's 3.97 MPa SLS exceedance and the set's
  13–16 % capacity differences it explains nothing**, and it does not undermine the four edge-girder rows.
  **Recorded so nobody spends a day on it again.**
- **What IS a finding, about the record rather than the engineering:** the comparison reports declare their D-1
  dependence as *"soil springs, bearing elastomer, temperatures, wind, losses"* — and **none of the five names
  the edge flange setback**, though no run could have started without it. The list is **incomplete, not wrong**.
  Amending a published preamble is the owner's, exactly as T27 is, and no number changes either way.
- **Not done deliberately:** the band is measured on **SB42 42-S1-05 only**. The other three edge girders are not
  measured; 0.14 % makes a material difference unlikely, but **unlikely is not measured**.
- **Tests: 8/8** on the tool, pinning that it never touches the description on disk and never varies anything but
  a **proposed** override — an approved one is a decided value and is refused.

## 2026-12-28 (third) — the owner's four items closed as a QUEUE (ADR-119)

- **Owner instruction:** *"Close all of mine."* All four are closed **as a queue, not as engineering**, following
  ADR-110 and ADR-114. **A reader who takes "closed" to mean "resolved" will get all four wrong.**
- **T27 — DECLINED BY DEFAULT, not done.** T27 was a question *from the platform asking the owner's permission*.
  **An instruction to close a question is not an answer to it**, and reading it as a "yes" would turn a queue
  closure into an approval — the exact failure ADR-005 exists to prevent. So the two published benchmark rows are
  **untouched**: SB01's ULS M\* row still cites no decision while SB02's cites ADR-092, and the SB41 WB row still
  carries its answer in the report body rather than on the row. **7 of P9.2's 12 open scope flags stay open**, as
  a record inconsistency rather than an engineering gap. One word reopens it; it is 10 minutes' work.
- **T23 — the query letter STAYS UNSENT.** The platform **cannot** send it: it is correspondence to an external
  designer, not an action an agent takes on the owner's behalf, whatever the queue says. All six designer queries
  stay **closed unanswered** and reopen the moment he answers. **Q6 alone still decides whether SB01 has a
  residual gap at all.** Q1 is now reached independently by P9.2 from the record, on five pier rows across three
  bridges (ADR-118), and is still unanswered.
- **T6 and T17 — already closed by ADR-114; unchanged.** Gate 1's limitation is permanent and load-bearing, so
  **no compliance claim is possible about any of the five bridges**; two more places it bites were found this
  week and both stand (the pile sweep's DLc factor and the girder route's Cl 8.1.8 coefficients are both the
  platform's own unverified transcription, so on either route a disagreement could be the transcription rather
  than the engine). P8.3 stays **HELD** and P9.4 stays gated behind it.
- **The engineering is untouched by all four closures.** §6's design gate is met on **no bridge in this set**;
  SB41 EB **u = 1.07** and SB42 SLS **7.13** against **3.16 MPa** still do not pass, with **no test corresponding
  to either**; ADR-110's **+2 %** capacity overstatement still stands on every capacity comparison; **no bridge
  has been re-run** against ADR-115's pile-row reading fix.
- **Nothing is waiting on anyone — a statement about the queue, not the work.** On our side **T26** is open and
  needs nobody: establish whether the recorded φMu of the four benchmarked **edge** girders rests on a proposed
  `edge_flange_setback`.

## 2026-12-28 (second session) — the sweep extended to the girder rows, and P9.2's 39 flags reduced to 12 (ADR-118)

- **Owner instruction:** *"Do it"* — extend the sweep to the girder rows. Done, together with T25, acting on
  P9.2's own output.
- **State:** `p4-verification` advanced `9905ca7` → this commit, **pushed**; `main` untouched at `dfbcb30`; tree
  clean. **Suite executed on the finished work: 906 PASS / 1 FAIL across 47 python suites, every `*_t` JS suite
  green — 879 plus exactly the 27 new assertions (checker 57 → 73, auditor 24 → 35), so nothing regressed. The
  one failure is still the font-blocked `mct writer P3b`.**
- **T24 — a fourth independent route, and the verdict is WITHHELD on every row it reaches.**
  `phimu_approximate_method` reaches φMu by AS 5100.5 Cl 8.1.8's **approximate method** against the platform's
  strain-compatibility figure, importing no section library and building no model. **Two different METHODS are
  being compared, not one quantity reproduced, so the claim carries no agreement band:** the difference is
  computed and printed and **no AGREE or DISAGREE is stated**, because what counts as agreement between two
  methods is an engineering judgement (ADR-005; `VERIFICATION_STRATEGY.md` §4). Choosing a band so that a check
  passes is the same defect as changing a number to suit a report. A band set by a person still works as before.
- **Result: 1 of 6 recorded girder capacities is reachable at all, and the refusals are the finding.** SB01
  **G01-02: platform 14,486, approximate method 14,793 kNm, +2.12 %**, no verdict. The other five refuse — SB02
  G02-02 records no haunch, and **41B-S1-09, 41A-S3-04 and 42-S1-05 are each the EDGE girder of their bridge**,
  whose effective flange needs `edge_flange_setback`, Missing-Flagged on all five bridges. **Four of the six
  benchmarked girders are edge girders.**
- **What that does NOT say:** it does not say the platform's φMu for those four is wrong. The platform builds an
  edge girder's flange from the deck edge geometry in P1, a different path from this route's. **Whether that path
  rests on a proposed value for `edge_flange_setback` is a separate question this sweep does not answer** — it is
  the named next step, not a finding.
- **T25 — P9.2's output made actionable: 39 flags → 12 open, 23 resolved in the record.** Two refinements, each
  with a negative test so neither becomes a rubber stamp: a row whose note states what was done **and cites a
  decision by number** is classified resolved (never suppressed, and **"raised with the designer" does not count
  — being asked is not being answered**); and a preamble exception the row satisfies cancels the flag (SB02's
  *"unless marked per abutment"*, whose pile rows are marked per abutment — flagging them was crying wolf).
- **The 12 open flags are three questions, not twelve.** Five SB01 rows on the set-wide population, where
  **ADR-092 already settled the ULS M\* one** but SB01's rows cite no decision while SB02's does; two SB41 WB
  rows where the benchmark names 41B-S1-09 and the platform row is 41B-S1-01, answered in the report **body** but
  not on the row; and five pier rows, which are **Q1 / A23** and already question 1 of the unsent query letter.
- **No comparison report was changed.** Two of the three groups would close with a cross-reference on a published
  row; editing a published benchmark row is a deliberate act, so it is left as **the one recommendation for the
  engineer**. It would change no number.
- **Fixed in passing:** B12459's two comparison reports wrote their audits to the same filename, so the second
  silently replaced the first. The report's own name is now in the artefact filename.
- **Unchanged:** §6's design gate is met on **no bridge in this set**; SB41 EB **u = 1.07** and SB42 SLS **7.13**
  against **3.16 MPa** still do not pass with **no test corresponding to either**; gate 1 means **no compliance
  claim** is possible; the query letter is still **UNSENT**.

## 2026-12-28 (first session) — T20's sweep found a LIVE ADR-100-class defect in what produces the pile rows; T21 and P9.2 done (ADR-115, ADR-116, ADR-117)

- **Owner instruction, 2026-12-28:** *"Do all."* All three of ours — T20, T21, T22 — are done. T23 (send the
  query letter), T6 (the AS 5100 folder) and T17 (P8.3) are his and remain open; none of them is ours to do.
- **State:** `p4-verification` advanced `40e83f7` → `115f5b4` (notes corrected) → `05858e0` (the work) → this
  commit, **pushed**; `main` untouched at `dfbcb30`; tree clean. **Suite executed on the finished work after
  `git fetch --unshallow` and `./build.sh`: 879 PASS / 1 FAIL across 47 python suites, every `*_t` JS suite
  green — that is 812 plus exactly the 67 new assertions (checker 44 → 57, pile schedule head 13, pile row
  reading 17, auditor 24), so nothing regressed. The one failure is still the deliberately unfixed font-blocked
  `mct writer P3b`.**
- **T20 — THE SWEEP IS RUN, AND ON THE FIGURES IT FOUND NOTHING (ADR-115).** `tools/checker_sweep.py` harvests
  every re-issued pile row from every committed comparison report and puts each recorded difference to the
  Checker through the harness, **with nobody choosing which rows**. **28 of 28 AGREE**, worst 0.23 %, and all 28
  are internally consistent to the kilonewton. The re-issue's arithmetic holds on every row of every bridge,
  reached without a model. That was the expected outcome and it is the first bulk check of any published
  comparison row.
- **AND THEN IT FOUND A DEFECT, WHICH IS THE RESULT OF THE DAY.** Having checked the rows, the sweep looked at
  what produced them. `pdf2bim.model.combinations.schedule` recorded **only** `piles[<id>][<ls>]["N"]["max"]` —
  the whole-pile maximum, which under gravity is at the **toe**. **There was no head reading in the schedule at
  all**, so not one of the five `projects/*/compare_report.py` writers *could* select one, and **every one of
  them still read it**. The 28 committed rows are right **only because a human re-issued them by hand** on
  25 December (ADR-103). **Re-running any of those five writers would have silently regenerated ADR-100's
  defect** — the toe figure, printed under the re-issue note saying the row is on the head reading — **and no
  test would have failed**, because no test runs them and the unit tests on `pile_head_axial` and `head_element`
  pin functions the writers never call. ADR-096's shape exactly: the defect at the **selection** no test asserts.
- **Fixed by engineering means, and no published number changes.** `responses.py` records each pile element's
  node levels; `schedule` records **both** readings side by side (`max` unchanged, plus `head_max`, `head_z`,
  `head_gmax`, `head_element`) and leaves the head reading **absent** rather than defaulting where no level
  exists; `tools/pile_row_reading.py` is the one place the choice is made and **refuses** rather than falling
  back on a pre-fix run. All five writers go through it. **Tests 13/13 and 17/17, including a repository-level
  guard that no writer reads `["N"]["max"]` for a pile row again** — the guard is the part that would have caught
  this a month ago.
- **NOT VERIFIED, and carry this forward: no bridge was re-run.** The fix is pinned at unit level on synthetic
  input. The committed reports are untouched, so nothing published moves. **What a re-run now produces for a pile
  row is not confirmed against the A10 runs** — the first run that regenerates one of those reports must be
  checked against `docs/A10_SHARED_ABUTMENT_GROUP.md` before its rows are read.
- **T21 — §5 item 3's second fixture, and a correction to how it was expected to run (ADR-116).** The new route
  `pile_reading_difference_arithmetic` reaches the difference the two readings must differ by, from Direct values
  and the registry's DLc factor, building no model. Against a recorded **zero** — what a tool that reports the
  toe for both readings produces — it **DISAGREES by the whole shaft weight**; against the correct difference on
  the same description it **AGREES**. **The correction:** seeding this in `pile_head_axial` today *would* fail
  two suites written after ADR-100, so the class is invisible only at a **consumer's selection** — and a **live**
  instance was found instead of a seeded one, which is stronger evidence. **Two of five fixtures done.**
- **T22 — P9.2 BUILT AND §4's ACCEPTANCE TEST MET (ADR-117).** The like-for-like auditor re-derives **ADR-092**
  (SB01 / SB02 girder rows: the benchmark is the critical element over three bridges, the platform side is one
  run) and **ADR-094** (pier rows: the platform side declares an upper bound and the record never states what the
  benchmark aggregates) **from the record, without being told the answer**, and finds ADR-100's class unprompted
  on 20 rows. **It states no engineering number of its own** and every flag quotes the record verbatim; two tests
  pin that. A control and a negative make the test failable and **the first version did fail the control** — it
  flagged every row of SB01 until the preamble was read clause by clause. **39 of 86 rows carry a scope flag**
  (location 20, population 12, aggregation 7, member 2). A flag is **not** a statement that the platform is right
  or that a gap is not real.
- **Unchanged by any of this:** §6's design gate is met on **no bridge in this set**; SB41 EB 41A-S3-04 transfer
  compression **u = 1.07** still FAILS on drawing 0700's own f'cp 35; SB42 42-S1-05 SLS soffit tension **7.13**
  against **3.16 MPa** is still unexplained; **no test failure corresponds to either**; gate 1 means **no
  compliance claim is possible** about any of the five bridges; the query letter is still **UNSENT**.

## 2026-12-27

## 2026-12-27 — P9.1's acceptance test MET, P9.0 built, and the owner's three items closed as a queue (ADR-112, ADR-113, ADR-114)

- **Owner instruction, 2026-12-27:** *"Do yours after that close all of mine at assume conservative approach and
  close and move on."* All three of ours are done and all three of his are closed. **Nothing is waiting on anyone.
  That is a statement about the queue, not about the engineering** — §6's design gate is met on **no bridge in this
  set** and the two failing checks are untouched.
- **State:** `p4-verification` advanced `a60a2a3` → `9da0ce2` → `ea93e64` → `a393771` → this commit; `main`
  untouched at `dfbcb30`; tree clean. **Suite executed on the finished work: **812 PASS / 1 FAIL** across 44 python suites, every `*_t` JS suite green — 752 plus exactly the 60 new assertions (harness 43, Checker 31 → 44, standards 30 → 34), so nothing regressed; the one failure is still the deliberately unfixed font-blocked `mct writer P3b`.**
- **T14 — a third known result and a second independent route (`9da0ce2`).** SB42 A-03: ADR-100 recorded **307 kN**
  as the *difference between two solver readings* (whole-pile 3,175 minus head 2,868); the Checker reached
  **306.953 kN** from Direct values, **−0.015 %**. A different bridge, a different ADR, and a figure the platform
  never computed as a weight — so the two routes share neither code nor method. The second route,
  `barrier_uls_factor_from_description`, reaches which ULS factor a barrier is carried at from the description's
  own tags; it never builds a case and never imports the load layer, which a test enforces, so it has no path to
  the thing ADR-096 got wrong. `tools/engineer_load_basis.py --actions-only` reads that selection for 30 s
  instead of an envelope's tens of minutes.
- **T15 — THE SEEDED-DEFECT RUN, and it is the result of the day (ADR-112,** `ea93e64`**).** ADR-096's
  barrier-factor bug re-introduced on `scratch/seeded-defect-adr096`, **deleted after the run and never pushed**,
  with `checker.py` and its tests **byte-identical** to this branch on it. The defective tool reported `DLb`
  **2.0**; the Checker, handed that one figure, reached **1.4** and returned **DISAGREE −30.0 %**. Control: the
  same route against the correct 1.4 **AGREES**, which is what makes the result mean anything.
- **And the tests did not catch it.** With the defect present, `test_engineer_basis` **16/16** and
  `test_barrier_part` **24/24**, both green — the historic condition exactly, because the defect sits at the
  **selection** no test asserts and not in the arithmetic several do. Record:
  `docs/P9_SEEDED_DEFECT_RUN_2026-12-27.md`.
- **What the Checker is NOT verified as, and this is the residual risk.** It was **pointed at the quantity, not at
  the bug**: it does not sweep the repository, and **a wrong figure nobody puts to it is still missed**. The
  envelope was not re-run, so the selection error is reproduced and its historic 532 kNm blast radius is not. Both
  routes lean on the same `code-extracted-unverified` standards entry, so if that entry is wrong both are wrong
  together. **One of §5 item 3's five fixtures is done**, and the head-versus-toe pile reading — the plan's own
  pick for best of the set — is not.
- **T16 — P9.0, the harness (ADR-113,** `a393771`**).** §4's acceptance test met on a tool that really exists: a
  role attempting a forbidden tool **fails and the attempt is recorded**. The allowlist is a whitelist, so a role
  gains no reach when a new tool lands. **Acceptance is unreachable rather than refused** — no role may even
  *name* `accept_decision`, refused at `Role` construction, which is §5 item 2's "impossible, not merely refused".
  Every run is recorded pass, refusal or stop, with content hashes, repo-relative paths and an append-only
  filename rule; a run without its artefact is `incomplete`, not `done`. `tools/checker.py` now routes every check
  through it by construction — three real runs under `projects/B12461-S1/agent_runs/`.
- **§7's two open items taken conservatively, both settings and neither an engineering value:** ceiling **600 s**,
  deliberately too small for an SB42 envelope so an unattended run cannot start one by itself; **a scratch branch
  per run, deleted after, never pushed** (plan §2 row 5 — two sessions on one branch produced two ADR-090s).
- **The owner's three items, closed as a QUEUE and not as engineering (ADR-114).** A reader who takes "closed" to
  mean "resolved" will get all three wrong:
  - **T17 — P8.3 HELD.** Of the two recorded options, holding the stage is the only conservative direction, because
    the alternative admits into the feasible set designs that fail a platform check, and ADR-090 already calls
    cheaper-because-a-check-was-relaxed a defect. **This closure does not unblock P8.3; it confirms P8.3 is
    blocked, and P9.4 stays gated behind it.** No AI restated the acceptance test.
  - **T6 — gate 1 closed as permanently unanswered**, because no conservative default substitutes for a verified
    clause. The limitation is now **load-bearing and mechanical**: four assertions in
    `tests/standards/test_standards.py` pin that no shipped entry is approved or checked, that none names an
    authorised source, and that any result using one is `UNVERIFIED`. **No compliance claim is possible about any
    of the five bridges** or any decision P8.2 binds.
  - **T18 — A13 closed on the owner's 17 Dec approval.** Springs stay **D-1 placeholders**, every pile moment stays
    **Missing — Flagged**, and the **−44 to −53 %** differences are **not carried as a platform gap**.
    `docs/QUERY_LETTER_2026-12-26.md` is still **UNSENT**; all six designer queries reopen the moment he answers,
    and **Q6 alone decides whether SB01 has a residual gap at all.**
- **Unchanged and still true:** SB41 EB 41A-S3-04 transfer compression **u = 1.07** FAILS on drawing 0700's own
  f'cp 35; SB42 42-S1-05 SLS soffit tension **7.13** against **3.16 MPa**, unexplained. **No test failure
  corresponds to either**, and a green suite says nothing about them. The **+2 %** flexural capacity overstatement
  from the strand property stands recorded rather than corrected.
- **Nothing adopted:** no description written, no value accepted, no comparison row changed, no Query Register
  entry cleared; `tools/query_register.py` still refuses AI acceptance, and the harness has no method that could.

## 2026-12-26 (later still) — P9.1 stage 1 built: the Checker exists and demonstrably disagrees (ADR-111)

- **State:** `p4-verification` advanced `af6b7f5` → this commit; `main` untouched at `dfbcb30`; tree clean.
  **Suite executed on the finished work: 752 PASS / 1 FAIL** — 721 plus exactly the 31 assertions of the new
  suite, so nothing regressed; the one failure is still the deliberately unfixed font-blocked `mct writer P3b`.
- **Why the Checker and not P8.3.** The owner asked to move to the next stage. **P8.3 could not be started
  honestly:** ADR-110 broke its acceptance test, because the engineers' own girders now fail a platform check on
  SB41 EB and exceed at SLS on SB42, so a P8.3 run would either declare the built bridges infeasible or be
  relaxed until it accepts them — and relaxing a check to make a benchmark pass is the one thing the design engine
  must never do. **Restating an acceptance test is the owner's decision, so P8.3 was left alone**, recorded, and
  the proposed departure in §3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` taken instead. P9.1 needs no clause, no
  drawing and no answer from anyone.
- **What exists now:** `pdf2bim/agents/checker.py` and `tools/checker.py`. Input is a description plus **one
  recorded figure**; the Checker reaches the same quantity by an **independent route** and reports AGREE /
  DISAGREE / CANNOT EVALUATE with both figures attached and the arithmetic printed, at
  `projects/<id>/check/<date>_<quantity>.md`.
- **Two parts of the contract are enforced by the code rather than by discipline**, because a checker that can be
  talked into agreeing is worse than none: a route is handed the description and the subject **only, never the
  claim**, so it cannot read the answer it is meant to reach independently; and every figure carries provenance
  (`own` / `recorded`), with `check()` **rejecting outright** a route that returns the recorded figure as its own.
- **First route — `shaft_self_weight_arithmetic`:** π/4 · D² · (rl_top − rl_toe) · γ from the pile's Direct
  diameter, levels and the pile concrete density. **No model is built, no section library consulted and no solver
  run**, so it shares no code with the engine that produced the figure under test. It **refuses rather than
  assumes**: a missing diameter, level or density, a pile absent from the description, or a toe above the head
  each produce no figure and a stated reason.
- **Executed against two known ADR-103 results and reproduced both from outside the producing tool:** SB01
  **A01-11 recorded 407 kN → 407.104 kN (+0.025 %)** and **B01-11 recorded 465 kN → 464.903 kN (−0.021 %)**.
  ADR-103 had verified this on all 66 piles *with* the producing tool; this is the first time it has been reached
  from outside it.
- **It disagrees when it should, which is the property that matters.** The same route against a deliberately wrong
  520 kN for the same pile returns **DISAGREE at −21.7 %**, and a figure 2 % out fails a 1 % tolerance. A
  disagreement is reported as **a finding, not a correction** — both figures stated, neither changed.
- **What agreement is worth, printed in the report itself:** two routes concurring is evidence about the recorded
  figure and **not the same as the quantity being correct** — both can share a wrong input, and inputs the route
  depends on may themselves be Assumed. The report prints the density it used and its source drawing for exactly
  that reason.
- **Stage 1 only, and the acceptance test is NOT met.** §3 requires three known results reproduced **and**
  independent rediscovery of a deliberately re-introduced selection error (the barrier-factor bug the obvious
  fixture). Two are reproduced; no seeded-defect run has been attempted. **The Checker is not yet a verified
  checker and nothing may be inferred from its agreement beyond this.** P9.0, the harness that would run it
  unattended, is not started.
- **Still the owner's, and unchanged by any of today's work:** gate 1 (the licensed AS 5100 folder), A13 (the
  geotechnical report), **P8.3's acceptance test**, and §7's two open items on agent runs — the per-run compute
  ceiling and the branch policy.
- **Nothing adopted:** no description written, no value accepted, no comparison row changed, no Query Register
  entry cleared. The module cannot do any of those and a test pins that it cannot.

## 2026-12-26 (later) — the six designer queries closed UNANSWERED; the queue is clear and the engineering is not (ADR-110)

- **Owner instruction:** *"Don't have access to the designer in this time, close the questions for this bridge."*
  Done, and the distinction is kept everywhere: **closed as a queue, not as engineering.** Not one query has been
  answered. Each was closed on **the reading the platform already carried**, which is why it cost nothing —
  in five of six that reading is already the conservative one. **Nothing adopted:** no value accepted, no
  description written, no comparison row changed, `tools/query_register.py` still refuses AI acceptance.
- **State:** `p4-verification` advanced to `cafecd9` (the query letter) then this commit; `main` untouched at
  `dfbcb30`; tree clean. **Documentation only — no code changed**, so the suite stands at **721 PASS / 1 FAIL**
  from this morning; the two guards that read documentation were re-run (ADR ids **8/8**, Query Register **8/8**).
- **The exception, stated rather than buried:** on the strand property the carried reading is the **less**
  conservative one. Our fpb 1,860 / Ep 195,000 is Direct from report table 2-3 *and* the drawings; the engineer's
  1,695 / 205 is undocumented, and changing a two-source Direct value to match an undocumented one is forbidden.
  So a **+2 % flexural capacity overstatement** is now recorded on every capacity comparison in this set rather
  than corrected.
- **Two checks that do not pass are now standing findings:**
  - **SB41 EB 41A-S3-04 — transfer compression u = 1.07, FAILS** on DRG-0700's own f'cp 35 MPa (it would pass at
    0.936 on the report's implied 40; which applies is unanswered). Already reported as EXCEEDS in
    `projects/B12460/model/B12460-S3.girder_checks.md`.
  - **SB42 42-S1-05 — SLS soffit tension 7.13 MPa against the 3.16 MPa limit**, exceedance 3.97 MPa, every
    modelling candidate measured and ruled out. **The platform does not claim this girder satisfies SLS.**
- **No test failure corresponds to either, and that is the point.** The suite is 721 PASS / 1 FAIL and is
  irrelevant to them. Software tests passing says nothing about whether these structures are safe or compliant,
  and with gate 1 open the platform cannot say either way. **§6's design gate in `VERIFICATION_STRATEGY.md` is met
  on no bridge in this set**; *"preliminary — not for construction"* is load-bearing on all five.
- **Not closable by any reading, and the designer's absence is irrelevant to both:** **gate 1**, the licensed
  AS 5100 folder (63 code-extracted-unverified entries — no compliance claim is possible about any of these
  bridges or about any decision the P8.2 constraint model binds), and **A13**, the geotechnical report (every pile
  moment, −44 to −53 %, stays outside comparison). Both the owner's to supply.
- **Reversal is cheap and should be taken:** every query reopens the moment the designer answers, and
  `docs/QUERY_LETTER_2026-12-26.md` is kept ready to send. Closing was a scheduling decision, not a finding.
- **Flagged for the owner, recorded and NOT decided — it gates the next stage.** P8.3's acceptance test is *the
  engineers' own design must land inside the feasible set on each Super-T bridge*. That assumed these differences
  would close as resolved. Closed as unresolved, it breaks specifically: on SB41 EB the engineers' own girder
  **fails** a platform check and on SB42 it exceeds at SLS, so a P8.3 run would either declare the built bridges
  infeasible or be relaxed until it accepts them — and relaxing a check to make a benchmark pass is the one thing
  the design engine must never do. **P8.3's acceptance test must be restated before P8.3 is built.**
- Full record: `docs/QUERY_CLOSURE_2026-12-26.md`; standing limitations in `docs/VERIFICATION_STRATEGY.md` §7,
  deliberately apart from the software test results in §5.

## 2026-12-26 — T10 and T11 both DONE: SB01's residue is a BENCHMARK question, and the switch caveat is discharged on the whole set (ADR-108, ADR-109)

- **State:** `p4-verification` advanced `03f671c` → `a467314` (morning notes) → `eb74928` (T10 + T11), pushed;
  `main` untouched at `dfbcb30`; tree clean. **Suite re-executed on the finished work: 721 PASS / 1 FAIL**
  (`python3 tools/run_suite.py`, after `git fetch --unshallow` and `./build.sh`; dashboard hash
  `710b259d2c7117d0…` unchanged). That is **701 + exactly the 20 assertions of the new suite**, so nothing
  regressed; the one failure is still the deliberately unfixed font-blocked `mct writer P3b`.
- **Both of the items that needed nobody are closed.** They were the only two on our side of the list.

### T10 / A10 / ADR-108 — SB01's own under-read is in the SLS BENCHMARK, not in an identified model error

- **The question that had not been asked**, and it costs one division: *does the benchmark agree with itself?*
  Table 1 gives an SLS and a ULS design axial for the same abutment; their ratio is a property of the load mix
  and the partial factors, not of the platform. The model's ratio is **independent of any uniform scale error in
  it** — were the platform light by a quarter, both its numbers would be light by a quarter and the ratio
  unchanged. Where the two ratios disagree, the two sides are not describing the same quantity.
- **On SB01 and SB02 — the two bridges with nothing above the sill, where ADR-107 cannot apply — every ULS row
  agrees within 4.2 to 5.5 %**, and the whole of the apparent under-read sits in the SLS rows (−5.5 to −25.0 %).

| Bridge | Abutment | table 1 ratio | platform ratio | ratio diff | SLS row | **ULS row** |
|---|---|---|---|---|---|---|
| SB01 | A1 | **1.206** | 1.530 | **−21.2 %** | −25.0 % | **−4.9 %** |
| SB01 | B1 | 1.508 | 1.529 | −1.3 % | −5.5 % | **−4.2 %** |
| SB02 | A2 | 1.299 | 1.427 | −9.0 % | −13.9 % | **−5.5 %** |
| SB02 | B2 | 1.221 | 1.418 | −13.9 % | −18.3 % | **−5.2 %** |

- **Three things make that hard to read as a model error.** (1) A model error large enough to cost a quarter at
  SLS would have to **vanish at ULS** — one model, the same permanent loads, carried at a *higher* factor in the
  ULS combination. (2) The benchmark is **not self-consistent between SB01's twin abutments**: table 1's ULS value
  is **4,210 kN at both** and its ULS moments differ by 6 kNm, so the drawing treats them as the same structure,
  yet its SLS values differ by **700 kN (25.1 %)**. (3) The platform's **permanent load path at the two abutments
  is symmetric to 0.4 %** — characteristic permanent head N 1,266.4 kN at A01-11 against 1,261.3 kN at B01-11.
- **The second benchmark both descriptions already recorded.** A note against their table 1 rows cites **report
  table 5-5** — SLS 3,573 (SB01 A) / 3,515 (SB01 B) / 3,281 (SB02) — and the tool prints it verbatim rather than
  leaving it in the file. Against those the platform under-reads by **−26.8 / −25.0 / −28.8 / −28.2 %**:
  consistently, at all four abutments. The drawing agrees with the report at SB01 A1 (−2.3 %) and disagrees at the
  other three (−20.6 / −17.3 / −12.1 %), so **B1's apparent −5.5 % agreement is against a drawing value its own
  design report contradicts by a fifth.**
- **It corroborates ADR-107 on evidence that was not an input to it.** Split the 28 re-issued rows by whether the
  abutment has an unmodelled stack and the ULS rows separate cleanly: the six Sydney Gateway abutments (stack 4.96
  to 6.11 m) read **−13.6 % to −38.3 %** at ULS; SB01 and SB02 read **−4.2 % to −5.5 %**. Unmodelled structure is
  permanent weight, so it must show at ULS too — and it shows on exactly the six abutments that have it.
- **What it does NOT establish, and the alternative carries equal weight.** It does not say which SLS value is
  right. The report's values are **higher** than the drawing's at B1 and both SB02 abutments, so **if report table
  5-5 governs, the platform under-reads by 25 to 29 % at all four abutments uniformly and the gap is entirely
  real** — just not asymmetric. The **implied-SLS diagnostic is an arithmetic identity with the ULS row, not
  evidence**, and the tool labels it as one; its only use is to put the inconsistency in kilonewtons (A1: 3,491
  against an implied 2,751, a difference of 740 kN).
- **Nothing adopted; no comparison row changed.** Three questions go to the designer as **Q6** in
  `docs/DESIGNER_QUERIES.md`. Run and reasoning in `docs/T10_SB01_ABUTMENT.md`;
  `tests/model/test_benchmark_ratio_check.py` **20/20**, registered in the suite.
- **What is left on SB01 after this:** nothing we can run. The only unmodelled items its own description flags at
  both abutments — `curtain_wall` ("0302 / 0303 sections not read") and `backfill` — are **Missing — Flagged with
  no dimensions recorded**, so neither can be bounded without drawing 0302. Those are data requests. If table 5-5
  turns out to govern, the curtain wall is the first thing to dimension.

### T11 / A20 / A04 / ADR-109 — the full-envelope switch caveat is discharged across the set

- `tools/switches_envelope.py` run on **SB02 (G02-01)** and **SB41 WB (41B-S1-09)**, the two bridges it had never
  been run on. **Governing row and governing response unchanged on both**, as on the other three.

| Bridge | Girder | ULS responses | M* shift | V* shift | governing row / response |
|---|---|---|---|---|---|
| SB42 (ADR-096) | 42-S1-05 | 710 | −577.0 (−3.53 %) | −78.1 (−3.25 %) | unchanged |
| SB41 EB (ADR-102) | 41A-S3-04 | 1,474 | −213.0 (−2.07 %) | −37.7 (−1.85 %) | unchanged |
| SB01 (ADR-102) | G01-01 | 8,234 | −273.6 (−1.76 %) | −39.3 (−1.72 %) | unchanged |
| **SB02** | G02-01 | 2,246 | **−175.7 (−1.23 %)** | **−23.0 (−1.15 %)** | **unchanged** |
| **SB41 WB** | 41B-S1-09 | 3,862 | **−615.4 (−3.63 %)** | **−75.7 (−3.32 %)** | **unchanged** |

- **Five bridges, 16,526 ULS responses evaluated twice each.** The single-row caveat every A04 and A20 figure has
  carried since ADR-089 is now discharged on the whole example set rather than a subset of it, so those ladders
  stand as like-for-like.
- **Each base run reproduces its own committed comparison row**, a check the runs carry on themselves: SB02 base
  M* 14,280.7 against the report row's 14,281 and V* 2,005.7 against 2,006; SB41 WB base M* 16,940.5 against
  16,941 and V* 2,278.4 against 2,278 — figures produced weeks earlier from the same code path.
- **A caveat closed, not a gap.** No gap-closure action changes state, no comparison row moves, **no switch is on
  in any project**, no description on disk was touched. No code change was needed and none was made.

### Where the queue stands now

- **Nothing on our side is runnable.** T10 and T11 were the last two items that needed nobody. A14 has left our
  side (ADR-104), A10 is attributed in part (ADR-107) and re-framed at SB01 (ADR-108) with its remaining questions
  on the designer's side, A08 rests on Q4b alone, A20's residual waits on the HLP factor answer, and P8.2's next
  stage plus the whole design engine sit behind gate 1.
- **The bottleneck is the owner's questions, now five:** T5 (is table 1 per-pile at the pier — one word), T9/Q5
  (the abutment sill length, the soil wall's fill, what table 1 includes), **T12/Q6 (which SLS value governs at
  SB01 B1 and SB02 — new today)**, T7/Q4b (the SLS soffit stress table, seventh day) and T6 (the AS 5100 folder,
  which gate 1 now needs twice over).
- **Unblocked by none of them, and the next thing worth starting:** P9.0 + P9.1, the agent harness and the
  Checker, which need the owner's acceptance of §3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md` rather than any
  engineering input. That acceptance is the one decision that would put work back on our side.

## 2026-12-26 (morning) — position verified against the repository; no work yet, one stale note corrected

- **Nothing has moved since 25 Dec.** `p4-verification` head is **`03f671c`** (the changelog commit for the
  25 Dec entries), `main` untouched at **`dfbcb30`**, working tree clean, remote agrees, **no commits on
  26 Dec**. The **701 PASS / 1 FAIL** record of 25 Dec therefore stands as the current one; the suite was not
  re-executed this morning because no code changed (a fresh clone still needs `git fetch --unshallow` and
  `./build.sh` first).
- **Correction to `NEXT_SESSION.md`.** Its header named `26b0482` (T3) as the head's predecessor. That was three
  commits stale: the actual chain is `26b0482` → `d597fa4` (the handover notes themselves) → `baf6a87` (ADR-106)
  → `3f6fea4` (ADR-107) → `03f671c` (changelog). The body of the notes already named `baf6a87` and `3f6fea4`
  correctly, so only the header was wrong. It now states the verified position and says when it was verified.
- **The queue as it now stands, and it is the thing to note:** after 25 Dec **only one gap action is still ours
  to run** — T10, SB01's own −25.0 % abutment under-read, which ADR-107 does not touch and which is the smallest
  remaining gap of the set. A14 has left our side (ADR-104, bounded exhaustively), A10 is partly attributed with
  its remaining questions on the designer's side (Q5), A08 rests on Q4b alone, and P8.2's next stage plus the
  whole design engine sit behind gate 1. **The bottleneck is now almost entirely the owner's four questions**
  (T5, T9, T7, T6), of which T5 is one word.
- **Added to today's list as T11, and it needs nobody:** the full-envelope switch confirmation
  (`tools/switches_envelope.py`) has been run on SB42 (ADR-096), SB41 EB and SB01 (ADR-102) but **never on SB02
  or SB41 WB**, so the single-row caveat behind every A04 / A20 statement is still formally open across the set.
  It writes nothing and turns no switch on in any project; it closes a caveat, not a gap.
- **Nothing adopted:** no description changed, no value accepted, no engineering number moved to suit a report.

## 2026-12-25 (later) — T8 started and partly attributed, and the two flagged rows resolved (ADR-106, ADR-107)

- **State:** `p4-verification` advanced `26b0482` → `d597fa4` (handover) → `baf6a87` (ADR-106) → `3f6fea4`
  (ADR-107), all pushed; `main` untouched at `dfbcb30`; tree clean. **Suite re-executed: 701 PASS / 1 FAIL**,
  the one failure still the font-blocked `mct writer P3b`. 676 + 19 (the new abutment suite) + 6 (new
  `drop_field` assertions) = 701 exactly, so nothing regressed.
- **ADR-106 — the two flagged SB41 WB rows are RESOLVED, and confirmed rather than dated.** Removing
  `loads.hlp_positions` and re-running reproduces **both recorded figures exactly**: A-09/A-10 SLS whole pile
  **3,213 kN** and B-05..B-08 **3,945 kN**, to the kilonewton. So those figures were pre-change runs and never a
  discrepancy — the field was added 2026-11-20 (`ef0a283`), two days after the report. It also explains why only
  those two rows moved: the HLP positions shift the vehicle transversely, the ULS rows of the same groups are
  governed by a combination the shift does not move, and the continuous report was run after the field landed.
  Method: `tools/pile_head_reissue.py --drop <dotted.path>`, which labels its own output as not current and
  **refuses outright if the named field is absent**. Flags cleared in the report rows with the evidence in them.
- **ADR-107 — T8: part of the abutment under-read is now attributed, the first time it has been.** At the six
  Sydney Gateway abutments the bearing seats sit **4.96 to 6.11 m above the top of the modelled sill**: five to
  six metres of abutment, in neither the model nor the comparison. **This is the A12 fix, never applied at an
  abutment** — `tools/pier_weight.py` exists because the model carries the sill and nothing above it, and adding
  the pier stack duly widened every pier row.
  **The correlation across the set is the strongest part of it:** SB01's seats are **0.53 m BELOW** its sill top
  and SB02's 0.010 m above, so nothing is unmodelled on either — and those are the two bridges with the smallest
  under-reads. Five metres of unmodelled abutment goes with 28 to 40 %; none goes with 4 to 18 %.
  **Bounded share of the gap** (kN/pile, Direct values): SB42 A ≥ 35.5 %, SB42 B ≥ 85.9 %, SB41 WB A ≥ 44.7 %,
  SB41 WB B ≥ 72.9 %, SB41 EB A ≥ 46.0 %, SB41 EB B ≥ 38.4 %. The **column extensions are certain** (4.3 to
  14.4 % on their own); the fill on the buried sill is the large term, bounded from below by the pile line the
  sill must at least span, from the piles' own Direct coordinates.
- **What ADR-107 does NOT establish, and it matters:** whether fill bears on the buried sill is **conditional on
  the construction detail** — a reinforced soil wall may carry its own fill, and if it does the explained share
  falls back to the column term and T8 is substantially still open. The fill density is **Assumed** (D-1 20
  kN/m³ against the 22 the descriptions' own notes cite). The **abutment sill length is not dimensioned in any
  of the six**, so no total is produced. SB01 keeps an unexplained −25.0 % with no stack at all, so the cause is
  bridge-specific.
- **No comparison row was changed by the T8 analysis**, deliberately: adding a conditional load to the numbers
  would put an unverified assumption into them, which is the opposite of what this week's work was for. Three
  questions go to the designer instead, recorded as **Q5** in `docs/DESIGNER_QUERIES.md`: the abutment sill
  length and section; whether the wall carries its own fill or fill bears on the sill; and whether his table 1
  value includes the abutment above the sill.
- **Where that leaves the queue:** of the gap actions, A14 has moved to the designer, A10 is attributed in part
  with a new owner question, and the owner's three (A23, Q4b, the AS 5100 folder) plus the new Q5 are now the
  whole bottleneck. Nothing adopted anywhere today.

## 2026-12-25 — T1, T2 and T3 all DONE: the three items that needed nobody are closed (ADR-103, ADR-104, ADR-105)

- **The owner said "do yours" and all three were run.** `p4-verification` advanced `75806b0` → `a81dec5`
  (notes) → `071f4b2` (T1) → `5527822` (T2) → `26b0482` (T3), all pushed; `main` untouched at `dfbcb30`.
- **Suite executed on the finished work: 676 PASS / 1 FAIL** (`python3 tools/run_suite.py`, after
  `git fetch --unshallow` and `./build.sh`; dashboard hash `710b259d2c7117d0…` unchanged). The one failure is
  `mct writer P3b`, the deliberately unfixed font-blocked check. The previous record was 625 PASS / 1 FAIL and
  the three new suites add exactly 51 (16 + 15 + 20), so nothing regressed.
- **T1 — A10 / ADR-103: the 28 marked pile rows re-issued on the HEAD reading.** Nine runs (one per model plus
  the joined continuous SB41 WB model) with the new `tools/pile_head_reissue.py`, which prints both readings
  with the shaft self weight from the model the run built, so each row checks itself. **The check held on all
  66 piles**: SLS difference = shaft weight to the kilonewton, ULS = that weight at ×1.200.
  **The finding: before the re-issue six of the 28 rows read ABOVE drawing 0201 table 1** (SB01 A1 ULS +6.7 %,
  B1 SLS +11.1 % / ULS +9.0 %; SB02 A2 SLS +0.9 % / ULS +8.3 %, B2 ULS +10.4 %), so SB01 and SB02 could be read
  as agreeing with the drawing. **On the head reading not one row reads above it** — all 28 fall between
  −4.2 % and −40.0 %. The apparent agreement was the pile's own weight on our side of a benchmark that does not
  include it, and the abutment under-read is **wider** than recorded. Governing pile unchanged in all 28 rows.
  **Two rows flagged, not explained:** the simply supported SB41 WB SLS rows do not reproduce (A-09/A-10 3,213 →
  3,236; B-05..B-08 3,945 → 4,044) while their ULS rows and all six continuous rows reproduce exactly. Dated
  candidate: that report predates `loads.hlp_positions` on the SB41 WB description (`ef0a283`, two days after
  it) and the continuous report postdates it; mechanism not isolated. Table and raw output in
  `docs/A10_SHARED_ABUTMENT_GROUP.md`. Tests `test_pile_head_reissue.py` **16/16**.
- **T2 — A14 / ADR-104: the exhaustive combined bound; A14 leaves our side.** ADR-097 varied each unknown
  alone, which cannot support its own conclusion. `tools/hog_sensitivity.py --stack` now runs the full product
  of age at transfer, age at deck cast, k4, Tav, chi and the creep method — **432 runs per girder, 864 in all**.
  **No combination reaches the drawing's 60 mm**: with every unknown at its most favourable value at once the
  90-day hog is still **84.6 mm, +41.0 %**. The inputs are not independent (stacking buys 9.6 mm beyond the best
  single-input value and the minimising case carries chi 0.9 *with* the simplified method), so a greedy stack
  would have been a guess. Deck ages at or before 90 days stay excluded: they reach 67.1 mm by changing the
  quantity, not the input. **A14 moves from "ours to run" to "needs the designer"** — which creep and shrinkage
  model his 60 mm was computed on. `docs/A14_HOG_BAND.md`; `test_hog_stack_bound.py` **15/15**.
- **T3 — P8.2 stage 1 / ADR-105: the constraint model.** `pdf2bim/design/constraints.py` declares what bounds
  each catalogue decision; `tools/constraint_report.py` writes `docs/CONSTRAINT_MODEL.md`. A clause bound holds
  the **id** of a standards entry and no value of its own, so gate 1 shows through: **15 decisions, 14 code
  entries, 0 verified** — no decision is bounded by a verified clause and `feasible()` returns
  `compliant = None` everywhere, as a verdict and never a boolean. The product library is **observed** from the
  descriptions and labelled not-a-catalogue. **A bug the tests caught on the day:** a decision with no clause
  bound reported "every binding clause is verified" — true and useless; it now reports a gap, not a pass.
  `test_constraints.py` **20/20**. P8.3 stays gated.
- **Masoud's three are untouched and still the bottleneck:** T5 (A23, per-pile at the pier — and T1 has raised
  its value again, because every abutment row now under-reads), T7 (Q4b, sixth day), T6 (the AS 5100 folder
  coupled to the SB41 EB transfer pass/fail, plus the fpb provenance). **With A14 moved across, only ONE gap
  action is still ours to run** (A10's remaining under-read has no identified cause on either fix).
- **Nothing adopted anywhere in this session:** no description changed, no value accepted, no engineering number
  moved to suit a report. Standards entries remain code-extracted-unverified.

## 2026-12-25 — nothing ran yesterday either; notes corrected, today's list issued (no code changed)

- **State, checked not assumed:** `main` `dfbcb30` (the owner-authorised merge of 17 Dec, untouched),
  `p4-verification` head **the commit that carries these notes** (predecessor `75806b0`), working tree clean,
  remote agreeing with both. The hash is deliberately not written out: doing so is what produced the same
  "notes record the previous commit" correction on 19, 20, 23 and 24 Dec, since these notes are always written
  before the commit that carries them. Check with `git log -1`.
- **Nothing ran on 24 Dec.** `75806b0` *is* the 24 Dec morning notes commit and it touched no code; there is no
  commit after it. So **all six items on the 24 Dec list carry over unchanged for the third day** and none is part
  done. No stage changed state and no gap action moved.
- **The pattern, named rather than repeated:** on 23, 24 and 25 Dec the only commit on this branch is the
  morning-notes commit. The list is being issued and not worked. Three items on it need nobody — T1 (A10), T2 (A14)
  and T3 (P8.2) — so the hold is not the answer bottleneck on those three.
- **The suite run record belongs to `0ada284`, not to the head**: 625 PASS / 1 FAIL, 37 python suites plus every
  `*_t` JS suite green. The one failure is `mct writer P3b`, the deliberately unfixed font-blocked check (see
  `docs/NEXT_SESSION.md`). A fresh clone still needs `git fetch --unshallow` and `./build.sh` before the suite.
- **Correction to the notes, fourth time this month.** Both this file and `NEXT_SESSION.md` recorded head
  `321283d` — the commit *before* the one that wrote them, the same slip recorded on 19, 20 and 23 Dec. It is the
  standing failure mode of these notes: each morning's notes are written before the commit that carries them. Both
  now name `75806b0` and attribute the run record to `0ada284`. Nothing else in either file disagreed with the
  repository.
- **Dashboard correction:** the `actions` dataset still shows **A05 as Open**, but it was settled on 21 Dec
  (ADR-092) — SB01's G01-01 is the set's critical girder at −2.1 % and SB02's −10.3 % is withdrawn as a gap. The
  row text is unchanged; the dataset note now carries the correction, and A05 is to be read as Done.
- **Today's list (dashboard `today` v44):** mine — re-issue the 28 marked pile rows on the head reading (A10 /
  ADR-100), finish A14's creep band beside the 60 mm hog, start P8.2 the constraint model. The P8.2 row's reference
  is changed from A17 (which reads Done) to `docs/EXECUTION_PLAN.md`, since no gap action covers a platform stage.
  Masoud's three carry over: the per-pile-at-the-pier word (A23, still ahead of Q4b because two minutes of his buys
  a day of ours), Q4b on its sixth day (A08), and the AS 5100 folder with the SB41 EB transfer pass/fail
  (A17 / A18). It is Christmas Day, so none of his is expected today. Of the open gap actions only three are ours
  to run, so the bottleneck is still answers, not effort.

## 2026-12-24 — nothing ran yesterday; notes corrected, today's list issued (no code changed)

- **State, checked not assumed:** `main` `dfbcb30` (the owner-authorised merge of 17 Dec, untouched),
  `p4-verification` head **`321283d`** (as recorded that morning; the commit carrying those notes was in fact
  `75806b0` — see the 25 Dec entry), working tree clean, remote agreeing with both.
- **Nothing ran on 23 Dec.** `321283d` *is* the 23 Dec morning notes commit and it touched no code; there is no
  commit after it. So **all six items on the 23 Dec list carry over unchanged** and none is part done. No stage
  changed state and no gap action moved.
- **The suite run record belongs to `0ada284`, not to the head**: 625 PASS / 1 FAIL, 37 python suites plus every
  `*_t` JS suite green. The one failure is `mct writer P3b`, the deliberately unfixed font-blocked check (see
  `docs/NEXT_SESSION.md`). A fresh clone still needs `git fetch --unshallow` and `./build.sh` before the suite.
- **Correction to the notes, third time this month.** Both this file and `NEXT_SESSION.md` recorded head
  `0ada284` — the commit *before* the one that wrote them, the same slip recorded on 19 and 20 Dec. Both now name
  `321283d` and attribute the run record to `0ada284`. Nothing else in either file disagreed with the repository.
- **Today's list (dashboard `today` v43):** mine — re-issue the 28 marked pile rows on the head reading (A10 /
  ADR-100), finish A14's creep band beside the 60 mm hog, start P8.2 the constraint model. Masoud's three carry
  over: the per-pile-at-the-pier word (A23, now listed ahead of Q4b because two minutes of his buys a day of ours),
  Q4b on its fifth day (A08), and the AS 5100 folder with the SB41 EB transfer pass/fail (A17 / A18). Of the open
  gap actions only three are ours to run, so the bottleneck is still answers, not effort.

## 2026-12-22 — A10 run, the A20 caveat finished, two pile readings found, and the agent plan

- **A10 run at last (ADR-100, `docs/A10_SHARED_ABUTMENT_GROUP.md`).** `tools/abutment_pile_group.py` had sat on the
  branch unexecuted. Three ranges of drawing 0201 table 1 compared as one group across the models each straddles,
  read at the pile head. **Grouping is real and material but is not the explanation:** SB41 EB's A-09..A-13 row moves
  −40.0 % → **−21.3 %** (SLS) and −36.4 % → **−13.6 %** (ULS); where the governing pile already sits in the reported
  model it changes nothing. Every group still reads **13 to 34 % below** table 1.
- **Bigger finding, and it affects five bridges (ADR-100 finding 2).** The platform has **two readings of pile axial
  force**. `schedule()` — behind every `Pile ... N max` row in every comparison report — takes the maximum over every
  element of the pile, which under gravity is the **toe**. `pile_head_axial` reads the **head**, which is where the
  owner confirmed table 1's values are. On SB42 A-03 SLS the two differ by **307 kN** and the pile's own self weight
  (900 mm dia, RL 2.1 to −17.2, 25 kN/m³) is **307 kN** — to the kilonewton. Code state was ruled out first: the same
  tool at commit a6bdf3f (17 Dec) gives 2,868 kN, identical. **28 rows across six reports are marked in place, not
  rewritten**; re-issuing them needs a full re-run per bridge and is the next A10 action.
- **A23 / T5 leaning REVERSED (ADR-101).** The same runs test table 1 at the abutments, where it is given per pile
  RANGE. A shared or total reading is out by a factor of **2.6 to 4.6** on every range and both limit states; the
  worst-pile reading is the only one of the right order. So at the abutments table 1 can only be **per pile**, the
  opposite of the leaning ADR-094 recorded from "should be close". ADR-094's facts stand; its leaning does not.
  Nothing adopted — the rows stay on the conservative worst-pile reading. T5 is reframed, and it is still one word.
- **A20's full-envelope caveat is now discharged everywhere tested (ADR-102, `docs/A20_SWITCHES_ENVELOPE.md`).**
  SB41 EB M* −213.0 kNm (−2.07 %), V* −37.7 kN (−1.85 %); SB01 M* −273.6 kNm (−1.76 %), V* −39.3 kN (−1.72 %).
  **Governing row and response unchanged on both**, so the single-row ladder measured the right row on every bridge.
  Against the reports: SB41 EB M* +14.20 % → +11.84 %, V* +1.78 % → −0.10 %; SB01 −2.11 % → **−3.83 %**, further
  away, as ADR-089 found. **Not discharged:** the live-model substitution, and A20's +4.9 % M* residual at SB42.
- **T6's f'cp item sharpened to a pass/fail.** 41A-S3-04 transfer compression is 22.46 MPa and does not move with the
  answer; the limit does — 21.00 MPa on drawing 0700's f'cp 35 (**utilisation 1.070, fails**) against 24.00 MPa on
  the report's implied 40 (0.936, passes). The clause factor is itself transcribed-unverified, so this needs the
  AS 5100 folder too: the two T6 items are coupled.
- **ADR ids made unique.** Two decisions were numbered ADR-090 and two ADR-091; the 2026-12-21 pair is now ADR-098
  and ADR-099 and every citation is moved by meaning. `tests/schema/test_adr_ids.py` 8/8 (new).
- **`docs/P9_AGENT_IMPLEMENTATION_PLAN.md`** — how to implement the agent team, at the owner's request. One
  substantive proposal, provisional: build the **Checker first**, before P8.3, because its gate is already open and
  its value is the only one this project has demonstrated. Today's pile-reading finding is its best test fixture:
  no test fails when that defect is present.
- **Tests:** `test_adr_ids.py` 8/8 (new), `test_pile_reading_definitions.py` 7/7 (new), `test_pile_head_axial.py`
  9/9 unchanged. Both new tests registered in `tools/run_suite.py`.
- **Owner items: all three still open and none can be closed here** — Q4b, T5 (reframed), T6 (two coupled items plus
  the fpb provenance). They are definitions and provenance; ADR-005 forbids the platform adopting its own inference.

## 2026-12-21 (6) — A20 full envelope re-run: caveat discharged, and it found a bug in my own T2 tool
- **The confirmation ADR-089 and ADR-099 both recorded as not done is now done.** `tools/switches_envelope.py`
  runs the complete `combined_actions` twice on SB42 from the same code state, both switches off then both on
  (in memory only). **Governing row and governing response are unchanged** on M* and V*, so the single-row
  ladder was measuring the row the envelope governs at. Full-envelope effect: M* 16,354 → 15,777 (−3.53 %),
  V* 2,403.6 → 2,325.5 (−3.25 %).
- **It found a bug, which is the point of running it.** The envelope said the switches are worth −577.0 kNm; my
  ladder's steps said −1,108.1. Cause: `engineer_load_basis.py` read each barrier's original factor from the
  case built **with the barrier switch on**, where every barrier already reports `DLb`, so the SDLs branch was
  unreachable and the barriers were relieved by **0.8 instead of 0.2** — four times too much.
- **So the T2 numbers reported to the owner were wrong and are corrected.** S4 on M* is **+4.9 %**, not +1.4 %;
  on V* **−1.2 %**, not −5.2 %. S1 to S3 unaffected. The conclusion holds in kind, weaker in degree: his load
  basis explains **42 %** of the M* gap, not 84 %, and still brings the shear essentially onto his figure. A
  **+4.9 % residual on M* is unexplained**, so A20 does not close on its own.
- **The two routes now agree exactly** — ladder −577.0 kNm / −78.1 kN, envelope −577.0 kNm / −78.1 kN.
- **Why the tests missed it:** they pinned the re-factoring arithmetic, which was always right, not the
  selection of which factor each item was re-factored from. Four tests added for that class, and the tool is
  restructured so each term names the factor it is carried at, leaving no drop to get wrong.
- **Tests:** `test_engineer_basis.py` **16/16**; `test_barrier_part.py` 24/24, `test_haunch_part.py` 19/19,
  `test_loads.py` 25/25 green.
- **Not done:** the same envelope confirmation on the other bridges; ADR-089's shifts there remain single-row.

## 2026-12-21 (5) — T6: the owner accepted D-4 and D-5 on SB02; SB02 now has no proposed records
- **Accepted by the owner in session, 2026-12-21**, recorded with `schema/accept_decision.py --by "Masoud"`
  (revisions 5 and 6, previous states in `projects/B12453/history/`). D-4: the three dimensioned bottom bar rows
  from his SB02 reinforcement section, Missing-Flagged → Direct. D-5: `deck_bars_in_uls = true`, so SB02 is on
  the same basis as the other three bridges.
- **Effect:** **zero records remain `proposed`** in SB02. Nothing behind its capacity result rests on an AI
  proposal any more — it is drawings plus owner-accepted inputs. SB02's capacity stays a **lower bound**: the web
  and top-flange bar rows are still absent because their heights are not dimensioned in that section.
- **Verified:** `tools/girder_checks.py` re-run gives G02-02 mid-span **φMu 15,988 kNm**, unchanged, so
  **−6.3 % against the report's 17,057 stands**. Measured, not assumed.
- **CORRECTION to what was told to the owner.** The T6 explanation said SB02's capacity "stands only on
  `--allow-proposed` until these are accepted". Wrong attribution: SB02 still carries **155 Missing-Flagged
  records** (the D-1 development inputs, deliberately left open), and an `allow_proposed=False` build still fails
  on the first of them. Acceptance changed the **provenance** of the result, not the flag it runs under. ADR-095.
- **Still outstanding with T6:** the licensed AS 5100 folder (gate 1), the SB41 EB transfer f'cp, and the fpb
  1,695 / E 205 provenance (A18). None of them is affected by the acceptance.

## 2026-12-21 (4) — T5 partly answered: pile head confirmed and pinned; 0201 table 1 downgraded to a soft benchmark
- **Owner, 2026-12-21:** drawing 0201 table 1's loads are *"at the top of the piles"*, and *"there is high chance
  they are not updated based on latest changes but it should be close to the actual results"*.
- **Closed:** the reading location. The platform already reads at the pile head (`pile_head_axial`, topmost
  element by node level, deliberately not the toe). His answer turns that from an implementation choice into a
  stated requirement, so it is now pinned: `tests/model/test_pile_head_axial.py` **9/9** (new). No number moved.
- **Recorded, and it bounds the whole pile programme:** 0201 table 1 is a **soft benchmark** — possibly stale,
  only "close". A10 and A23 therefore cannot be closed tighter than that, and the last few per cent against
  table 1 are not worth chasing. ADR-094.
- **Still open:** shared pier-line reaction or worst-pile value. His "should be close" fits the shared reading
  (−5.5 % to +8.2 %) and not worst-pile (+37 % to +50 %), so it points at *shared* — but that is our inference
  from a qualitative remark, not his definition, and under ADR-005 the platform does not adopt its own
  inferences. The rows stay on the conservative worst-pile reading.
- **Next on our side:** the A20 full envelope re-run with the switches on.

## 2026-12-21 (3) — T3 done, and the owner answered Q4: the SLS candidate list is now EMPTY
- **T3 / A05 done (ADR-092).** `tools/report_critical_girder.py` prints every girder of every bridge given.
  RPT-000001 table 4-6's 15,924 kNm is the critical element over SB01/SB02/SB03; the set's critical girder is
  **SB01 G01-01 at 15,588 (−2.1 %)**, and SB02's G02-01 at 14,281 (−10.3 %) is a smaller member on a bridge that
  is not the set's critical one. **SB02's −10.3 % is withdrawn as a gap** — scope, not accuracy.
- **Worth carrying:** SB01's girder-to-girder M* spread is **+17.3 %** (13,289 to 15,588) against SB02's +3.1 %.
  On a wide bridge, comparing the wrong girder is worth more than most of the differences being chased.
- **Q4 ANSWERED by the owner (ADR-093), and it withdraws the last SLS candidate.** His answer: at transfer means
  the non-composite section, ULS means the composite section; total depth 1,515 + 230 = 1,745 mm. **That staging
  convention is the platform's own**, so the staging split — which carried 5.144 MPa and was the only term left
  large enough — is withdrawn, not confirmed. (b) confirms the depth T1 had already ruled out.
- **So every modelling candidate for the SB42 SLS row is now exhausted:** limit, combination, losses, depth,
  staging. Nothing is left that could carry a 3.97 MPa exceedance, while every other row on the bridge agrees
  within a few per cent. **Q4b raised:** his wording calls table 4-28 a steel stress increment at transfer and the
  text before 4-30 ULS, yet the platform reads 3.15 MPa from 4-30 as a concrete soffit tensile stress against a
  3.16 = 0.5√40 serviceability limit. Either the platform is comparing the wrong quantity throughout A08, or the
  gap has no explanation at all. **His to state; nothing changed either way.**
- **Tests run:** `tests/design/test_critical_girder.py` **10/10** (new, hand-built model: sagging max for M,
  largest magnitude for V, located independently, no leakage between girders, non-girder responses never picked
  up). The T3 analysis run itself took about 25 minutes for the two bridges and was run in the background.
- `projects/B12453/model/COMPARISON_REPORT.md` updated: the −10.3 % row is marked NOT A GAP with the reason.
- **Next: Q4b and T5 are the owner's. On our side, the remaining A20 item** — the full envelope re-run with the
  switches on — is the largest unfinished piece.

## 2026-12-21 (2) — T2: SB42 M* and V* on the engineer's load basis (S4 figures CORRECTED, see entry 6)
- **A20 answered by measurement.** `tools/engineer_load_basis.py` compares the girder ULS demand CASE BY CASE on
  his basis instead of envelope against envelope, walking from the platform's governing ULS row to his one change
  at a time. On 42-S1-05: **M\* +8.4 % → +4.9 %** against the report's 15,089 kNm, and **V\* +24.9 % → +0.1 % at
  S3 / −1.2 % at S4** against his 1,923.8 kN. Full ladder in ADR-099.
  **CORRECTION:** as first published the S4 figures read +1.4 % and −5.2 %. A barrier-factor bug, found the same
  day by the full-envelope run, made them wrong — see entry (6) below and ADR-096. The corrected values are
  above; S1 to S3 are unaffected, and a **+4.9 % residual on M* is unexplained**, so A20 does not close alone.
- **A07 effectively closed** (unchanged by the correction: −1.2 % at S4). The SB42 shear difference, open since A06, is a **live-load basis difference**: his
  girder ULS live load is HLP400 alone at 1.98 where the platform envelopes five models and carries HLP at 1.5.
  The arc offset (A16) and the critical-section reading (A06) were already bounded and ruled out; this is what was
  left, and it is scope, not a model error.
- **New switch, ADR-098:** `analysis.barrier_as_dead_load` (default off, no project uses it), a direct mirror of
  ADR-089's haunch switch, in the load layer and both case builders. **Correction to the A20 register entry:** it
  says the platform puts the barriers in SDLp at 2.0; on SB42 all three barrier items have Calculated weights, so
  ADR-048 already puts them in **SDLs at 1.4**. The drop to his 1.2 is 0.2, not 0.8.
- **Tests run:** `test_barrier_part.py` **24/24** (new), `test_engineer_basis.py` **11/11** (new, pins the
  re-factoring arithmetic the comparison rests on). Regression all green: `test_loads.py` 25/25,
  `test_combinations.py` 35/35, `test_continuous.py` 12/12, `test_haunch_part.py` 19/19,
  `test_sls_depth_band.py` 10/10, `test_sls_stress_split.py` 7/7.
  Three assertions in the new tests were wrong as written and were corrected, not the code: two response-level
  tolerances set at bit-equality where the two sides are different right-hand sides of the same linear solve
  (now a 1e-7 relative tolerance, with the exact LOAD partition asserted separately at 1e-9 kN), and one claim
  that the step "relieves the demand everywhere", which is not true — dropping a downward load raises the
  magnitude wherever the response is hogging. Replaced by the exact property: the step equals minus the factor
  drop times the item's own case.
- **Not done, and it is the honest limit of this:** a full envelope re-run with the switches on (tens of minutes
  per bridge). The ladder asks what his basis gives at the response the platform's envelope governs; another row
  could govern under his factors. Nothing is adopted — no description changed, neither switch on anywhere.
- **Next: T3 (A05)** — the report's own critical girder per bridge.

## 2026-12-21 — T1 done: the total depth is measured and RULED OUT; A08 is now wholly the designer's
- **T1 (A08) closed on our side.** New `tools/sls_depth_band.py` re-lays the overlay on the platform's own
  captured SB42 mid-span station and re-runs the same tested `girder_sls.staged` engine; the baseline reproduces
  the reported +7.129 MPa exactly (difference 0.00e+00). The engineer's 1,745 mm and the platform's 1,800 mm put
  the girder at the same **1,515 mm**, so the whole difference is 55 mm of overlay.
- **His listing gives the total and the overlay but not the deck / haunch split**, so three readings were run to
  bracket it. Composite soffit Zb falls from 437.472 to **413.69–420.23 ×10⁶ mm³** (−3.9 % to −5.4 %), and the
  soffit stress moves **+0.668 to +0.755 MPa** — band width only 0.088 MPa.
- **The sign is the finding: the depth moves the gap the WRONG way.** A shallower section has a smaller lever arm,
  so adopting his depth makes the exceedance worse, 3.966 → 4.634–4.722 MPa. The depth cannot carry the SLS
  difference on any reading of the split. Nothing adopted; the depth stays Missing-Flagged pending Q4.
- **Consequence for A08:** the combination, the losses (A09 band, 0.894 MPa) and now the depth are all measured and
  ruled out. The **staging split (Q4) is the only term left large enough** — 5.144 MPa against a 3.966 MPa
  exceedance — and it is a definition, so A08 has nothing left on our side.
- **Tests run:** `tests/design/test_sls_depth_band.py` **10/10** (new — pins that the girder is untouched by any
  overlay change, that the composite modulus and soffit stress are monotone in the overlay depth, and that the
  haunch carries depth but not concrete). Regression: `test_sls_stress_split.py` 7/7, `test_loss_chi.py` 8/8.
  Two assertions in the new test were written as bit-equality and corrected to a 1e-4 MPa tolerance — stage 1
  iterates the strand prestrain eight times in the shifted y coordinate, so readings differ at 1e-6 MPa. The
  tolerance was wrong, not the code.
- `docs/DESIGNER_QUERIES.md` Q4 updated: part (b) is now measured and ruled out, so (a) the staging split is the
  question. Dashboard: `today` T1 marked done, `actions` A08 re-pointed.
- Still untouched: `main` at `dfbcb30`. Work on `p4-verification`.
- **Next: T2 (A20, carrying A07)** — the SB42 case-by-case comparison on his load basis.

## 2026-12-21 — daily list; no engineering work in this run
- Repository checked: branch `p4-verification`, head **`6340afe`**, working tree clean, local equals remote; `main`
  at `dfbcb30`. **Correction to the notes:** the 20 Dec `NEXT_SESSION.md` header recorded head `d54575a`, its own
  pre-commit state — the 20 Dec note and daily list are committed as `6340afe` (docs only). `d54575a` remains the
  last commit to change any engineering result. Header fixed.
- **Nothing ran overnight of 20-21 Dec**, so all six items carry over unchanged. Dashboard `today` rewritten to
  v34; `stages` (v7) and `actions` (v29) notes re-pointed at `6340afe` with no row state changed.
- Today, ours: T1 the soffit section modulus / total depth on 42-S1-05 (his 1,745 against the platform's 1,800) —
  second day, and the item to start on; T2 the SB42 case-by-case comparison on his load basis (A20, carrying A07's
  1,923.8 kN shear re-read); T3 the report's own critical girder per bridge (A05) — second day.
- Today, owner's: T4 Q4 (the staging stage and section depth behind tables 4-28 / 4-30, now open four days), T5 A23
  shared or worst pile, T6 accept D-4 / D-5 on SB02 plus the AS 5100 folder and the fpb 1,695 / E 205 provenance.
- No test run, no analysis run, no engineering value produced or changed in this session.

## 2026-12-20 — daily list; no engineering work in this run
- Repository checked: branch `p4-verification`, head **`d54575a`**, working tree clean, local equals remote; `main`
  at `dfbcb30`. **Correction to the notes:** the 19 Dec `NEXT_SESSION.md` header recorded head `64a297d`, its own
  pre-commit state — the A09 / staging-split work it describes is committed as `d54575a`. Header fixed.
- **Nothing ran overnight of 19-20 Dec** (`d54575a` is still the latest commit), so H2's remainder and H3 carry over
  and all four of the owner's items are still open. Dashboard `today` rewritten to v33, `stages` and `actions` notes
  re-pointed at `d54575a`.
- Today, ours: T1 the soffit section modulus / total depth on 42-S1-05 (his 1,745 against the platform's 1,800),
  T2 the SB42 case-by-case comparison on his load basis (A20, carrying A07's 1,923.8 kN shear re-read), T3 the
  report's own critical girder per bridge (A05).
- Today, owner's: T4 Q4 (the staging stage and section depth behind tables 4-28 / 4-30), T5 A23 shared or worst
  pile, T6 accept D-4 / D-5 on SB02 plus the AS 5100 folder and the fpb 1,695 / E 205 provenance.
- No test run, no analysis run, no engineering value produced or changed in this session.

## 2026-12-19 — A09 band measured on SB42, and the SLS gap localised to the STAGING SPLIT
- **A09 on 42-S1-05, the one bridge the band was never measured on** (`tools/loss_sensitivity.py`, each unknown
  varied at source, nothing adopted): baseline mean effective strand stress at mid-span **1,101.8 MPa**, band
  **1,083.8 to 1,125.7 MPa** (3.8 %), lowest at k4 = 0.7, highest at age_at_transfer = 3 d. chi moves it not at all
  (the detailed method, as A24 pinned). No engineer figure exists for this girder to compare against.
- **New `tools/sls_stress_split.py`** — the soffit stress decomposed by successive runs of the same tested
  `girder_sls.staged` engine, from the station's real section (`checks_along(..., keep_inputs=True)`, a new opt-in
  that returns the exact staged() arguments). It **reproduces the platform's reported soffit stress exactly**
  (+7.129 MPa, difference 0.00e+00), so the decomposition is of the reported value, not of a re-derivation.
- **42-S1-05 mid-span, SLS sagging** (tension +; limit 3.162 MPa = 0.5 √ min(f'c 60, f'cp 40)):
  | Term | MPa |
  |---|---|
  | prestress alone | −24.081 |
  | + Mnc 3,932.1 kNm on the girder alone | −9.949 |
  | + Ms 7,098.7 kNm on the composite section | +6.278 |
  | + gradient and deck differential shrinkage | **+7.129** |
- **Soffit section modulus: composite Zb is +43.3 % on the girder's own** (437.472 against 305.285 × 10⁶ mm³;
  girder A 708.7 × 10³ mm², I 229.430 × 10⁹; composite A 1,261.9 × 10³, I 510.685 × 10⁹). So the stage that carries
  Mnc dominates: all 11,031 kNm on the composite section gives **+1.134 MPa** (inside the limit), the platform's
  split +6.278, all of it on the girder alone +15.565. The platform sits **5.144 MPa** above the composite-only
  bound against an exceedance of 3.97 MPa.
- **A09 is ruled out as a material cause on SB42 too:** the whole loss band moves the soffit stress by **0.894 MPa**
  (7.513 at the band low, 6.618 at the high). With the combination already ruled out at 98.9 %, the **staging split
  is the only term left large enough** — and it is a definition, so it is now **Q4** in `docs/DESIGNER_QUERIES.md`,
  not something the platform changes. The platform's own treatment (girder self weight + wet deck on the bare
  girder) is conventional and was not altered.
- Second candidate, not yet measured: the section depth behind the modulus — his listing 1,745 mm (230 over the
  girder) against the platform's 200 deck + 85 haunch = 1,800.
- **Tests:** `tests/design/test_sls_stress_split.py` **7/7** (new): the soffit stress is exactly linear in how much
  of the total moment is carried by the girder alone (gradient +1.392 MPa per 1,000 kNm shifted, spread 4.3e-9) and
  exactly linear in the effective prestress, so both bounds and the band conversion are sound; the gradient is
  larger than (1/Zg − 1/Zc) = +0.978 because the bonded strands restrain the shift, and the test records that rather
  than asserting the two are equal. `tests/design/test_girder_sls.py` 11/11 and
  `tests/design/test_sls_tension_limit.py` 12/12 re-run unchanged (the dashboard port test needs `./build.sh` first;
  `dist/` is not in the repository).
- No engineering value was tuned to a report figure and no description was written.

## 2026-12-19 — daily list; no engineering work in this run
- Repository checked: branch `p4-verification`, head `64a297d`, working tree clean, local equals remote; `main` at
  `dfbcb30`. The only commit since the 18 Dec list is that handover note itself, so **nothing from the 18 Dec list
  ran overnight** and all six items carry over (dashboard `today` v31, `stages` note refreshed to the real head).
- Carried over, ours: H1 the A09 loss band on SB42 42-S1-05, H2 the staging split and the soffit section modulus on
  the same girder, H3 the A20 case-by-case SB42 comparison on his basis.
- Carried over, owner's: H4 drawing 0201 table 1 shared or worst-pile (A23), H5 accept D-4 / D-5 on SB02 (A17),
  H6 the licensed AS 5100 folder, plus the SB41 EB transfer f'cp and the fpb 1,695 / E 205 provenance (A18).
- No test run, no analysis run, no engineering value produced or changed in this session.

## 2026-12-18 — A08: the SLS combination and the live-load model are BOTH ruled out as causes of the stress gap
- New `tools/sls_combination_split.py`: re-combines the same primitives over subsets of the 1,149 generated SLS
  rows, so nothing is re-analysed. SB42 42-S1-05, largest element-end SLS moment:
  | Row subset | kNm | of the envelope |
  |---|---|---|
  | Every SLS row (what the platform reports) | 10,567.7 | 100 % |
  | **Lead traffic + 0.7 × thermal — his combination** | **10,450.0** | **98.9 %** |
  | Lead traffic alone | 10,387.0 | 98.3 % |
  | **Lead traffic, HLP the only traffic action** | **10,208.6** | **96.6 %** |
  | Lead thermal / lead wind, any companion | 8,988 / 9,157 | 85 / 87 % |
  | PE only | 5,425.0 | 51.3 % |
- The platform's k1 is already 0.7, so **his combination is one of the rows the platform forms** — and it gives
  98.9 % of the reported envelope. Restricting the traffic to **HLP alone**, which is his girder live load, still
  gives 96.6 %. Neither the combination nor the live-load model can explain a soffit stress of 8.83 MPa against
  the report's 3.15.
- **So the SLS difference is in the stress, not the demand.** With the moment agreed within a few per cent, the
  ~5.7 MPa has to be the effective prestress at the soffit, the section properties, or the staging split.
- Next: extend the A09 loss band to SB42 (measured so far on SB01, which agrees within +1.4 %, and SB41 EB — not
  on the worst case), then the staging split and the soffit section modulus.
- One correction made on the way: the first version of the tool filtered rows on a `label` key the generator does
  not write — every row came back unlabelled and every subset empty. The group is in `type`. Fixed before any
  figure above was taken.

## 2026-12-18 — A17 closed on SB02: girder bars in, capacity −17.9 % → −6.3 %
- The owner's supplied section gives the three dimensioned bottom rows: G3 1-N28 at 65, G4 1-N24 at 165, G5 1-N28
  at 265, 2 per row. Added to B12453 as **Direct**, cited DRG-0655, with the provenance recorded (the sheet number
  is not legible in the crop and is taken from the request it answers). Decision **D-4, proposed**.
- The web and top-flange bars were **not** added: their heights are not dimensioned in the section, and SB01's came
  from the engineer's program table for SB01 — a different bridge. SB02's capacity is a lower bound by design.
- **D-5, proposed:** `deck_bars_in_uls = true`, so SB02 is on the same basis as SB01 / SB42 / SB41 EB S3, where the
  owner accepted it on 2026-12-16. SB02 already carries the same deck bars.
- G02-02 mid-span φMu: 14,002 (−17.9 %) → 15,696 (−8.0 %, bars) → **15,988 (−6.3 %)** against the report's 17,057.
  Muo 19,985. G02-01 15,867 (−7.0 %). The residual against the other bridges' +3.8 to +7.3 % is the web and
  top-flange steel that is not in the description.
- **Both decisions stay PROPOSED.** Accepting one needs a person (ADR-005), and `schema/accept_decision.py` was
  refused to the AI as it should be. The runs use `--allow-proposed`, as every comparison run in this project does.
- Every bridge now has its girder bars: SB01 +3.9 %, SB42 +7.3 %, SB41 EB +3.8 %, SB41 WB −4.0 / −1.1 %, SB02
  −6.3 %. The capacity gap that opened this work at −12 to −18 % across the set is closed.

## 2026-12-17 — A08 implemented: the SLS tensile limit is now AS 5100.5 Cl 8.6.2.1, and it reads the report's own numbers
- Before this the platform used **0.25 √f'c only**: it never saw f'cp and had no 0.5 branch, which is why the
  report's limits could not be reproduced. Now `supert_types[].concrete_transfer` travels with the section
  (`stations.py` → `girder_design.py` → `girder_sls.staged`), and the check reports **both** limits — 0.25 √ and
  0.5 √ — on the **lesser of f'c and f'cp**, with `fct_basis` naming the strength used, the clause, and the 200 mm
  precondition. Both are reported rather than one chosen, because that condition is the engineer's to confirm on
  the section; the transfer check already reported its pair the same way.
- Limits now computed, against the reports:
  | Bridge | f'c | f'cp | Governing | 0.25 √ | **0.5 √** | Report's limit |
  |---|---|---|---|---|---|---|
  | SB01 G01-02 | 50 | 40 | 40 | 1.581 | **3.162** | 3.16 ✓ |
  | SB02 G02-02 | 50 | 40 | 40 | 1.581 | **3.162** | 3.16 ✓ |
  | SB42 42-S1-05 | 60 | 40 | 40 | 1.581 | **3.162** | 3.15 ✓ |
  | SB41 WB 41B-S1-09 | 50 | 40 | 40 | 1.581 | **3.162** | 3.06 (−3.3 %) |
  | SB41 EB 41A-S3-04 | 50 | **35** | 35 | 1.479 | **2.958** | 3.16 |
- **SB42 is the case that proves the point**: f'c is 60 but f'cp is 40, so the limit follows f'cp. Carrying only
  f'c would have given 0.5 √60 = 3.873 and a wrong limit.
- **The SB41 EB mismatch answers the open sub-question.** On drawing 0700's f'cp = 35 the limit is 2.958, not the
  report's 3.16. The report's 3.16 implies **f'cp = 40** — the same 40 its transfer limit implies (24 = 0.6 × 40).
  So the report used 40 for that girder where the drawing says 35. The platform follows the drawing, and this is
  now an engineer-model difference with evidence, not an open question.
- SB41 WB's 3.06 implies f' ≈ 37.5, which matches neither the drawing's 40 nor anything else in the set: small
  (3.3 %) and left flagged.
- Tests: `tests/design/test_sls_tension_limit.py` **12/12** (new); test_stations 11/11, test_girder_checks 10/10,
  test_benchmark 4/4 unchanged.
- **Not done yet:** re-running the SLS stress itself on his combination (PE + Transient + 0.7 Thermal). The limit
  is now right; the platform's soffit stresses (SB42 8.83, SB41 WB 9.72 MPa) are still far above it, so the
  remaining SLS difference is in the stress, not the limit — that is the next run.

## 2026-12-17 — the owner answered the item list: four gaps settled or re-based, SB43 out of scope, merge authorised
Full record, with what each answer changes: `docs/OWNER_ANSWERS_2026-12-17.md`. Evidence filed with provenance in
`docs/owner_supplied/2026-12-17/`.
- **A08 / Q3 the SLS limit is now DERIVED, not asked:** AS 5100.5:2017 Cl 8.6.2.1 (clause supplied) gives the
  tensile limit as 0.25√f'c / 0.25√f'cp, or **0.5√** with reinforcement at ≤ 200 mm spacing. The report's **3.16
  MPa = 0.5√40** and its **3.06 MPa = 0.5√37.5** — both fall straight out, and the limit varies girder by girder
  with f'c / f'cp. SLS combination confirmed as **PE + Transient + 0.7 Thermal**. Ours now: implement
  0.5√min(f'c, f'cp) with the clause cited and re-run the SLS comparison on all five bridges.
- **A07 / Q2 SB42 shear re-based:** his design file gives **1,923.8 kN** at the girder end for span 1, and he says
  the report's 1,716 is probably not current. The platform's 2,404 kN is **+25.0 %**, not +40.1 %.
- **A20 / D4 the SDL difference is a FACTOR difference:** his ASBD export factors the **barrier at 1.2** and the
  **asphalt at 2.0** at ULS (SLS 1.0 / 1.3), while the platform puts barriers, surfacing and haunch all in SDLp at
  2.0 — exactly the "his SDL is 1.7 to 1.8 × ours" pattern. And **his girder ULS live load is HLP400 alone**
  (4,000 kN, 1.8 m bogie, DLA 0.1) at γ 1.8 × 1.1 = **1.98**, with the "Service Live Load" being a 2.2 kN walkway
  point load — not the M1600 / S1600 envelope the platform runs. Note the platform's HLP ULS factor is 1.5 against
  his 1.8: worth about 32 % on that line, to check against the clause.
- **A23 pier:** HLP400 **is** on the pier in his model, so the platform including it is right. Soil springs: assume
  reasonable values for now (owner-approved, still flagged), real geotechnical data later. Still unanswered: is
  0201 table 1's per-pile value shared or worst-pile.
- **A09 / A25 losses:** use the current AS 5100.5 for relaxation regardless of what the engineer's model did. His
  figures are no longer the target, so A25 does not gate anything.
- **A17 SB02 bars supplied** (G3 1-N28 at 65, G4 1-N24 at 165, G5 1-N28 at 265, G7 N16-150EF webs, G8 2-N16-V-150).
  Sheet number not legible in the crop — recorded as provenance. Using the same section on other bridges is an
  owner decision, tagged Model, not Direct.
- **SB43 removed from scope** at the owner's request. Consequence recorded: the example set is now Super-T only, so
  nothing learned from it is yet shown to generalise to another member type.
- **Codes coming** in a folder (gate 1 still open until they arrive). **Optimisation objective and cost basis
  deferred** — P8.5 and the estimating side stay gated.

## 2026-12-17 — P8.1 started: the design-decision catalogue (first stage of the design engine)
- New `tools/decision_catalogue.py` + `docs/DESIGN_DECISION_CATALOGUE.md` + `docs/design_decision_catalogue.json`;
  `tests/extract/test_decision_catalogue.py` **15/15**. Reads the descriptions only: no value is new or invented.
- **12 span descriptions across 7 bridges, 91 decisions tracked.** The roll-up answers, for the first time, who
  settles each decision:
  | Verdict | Count | What it means for the design engine |
  |---|---|---|
  | On the drawings everywhere | 45 | The drawings only RECORD these, so the engine must DECIDE them |
  | On the drawings or derived everywhere | 15 | Same: the engine must decide them |
  | Sometimes on the drawings | 15 | The engine needs a default AND the flag that says it used one |
  | **Never on the drawings in this set** | **10** | The platform must be TOLD these whatever it does |
  | A modelling choice | 1 | The platform's own idealisation, to be declared |
  | From the standards data | 1 | Unverified until gate 1 |
  | Mixed sources | 4 | See the per-bridge rows |
- The 10 that are never on the drawings include the three prestress **ages**, the bearing **elastomer thickness**
  and **shear modulus**, and the **soil layers** — which is consistent with what the comparison work kept running
  into, and is now written down rather than rediscovered each time.
- **Two extraction bugs found and fixed while building it**, both pinned by the test: a table's tag sits on the
  ROW, not inside its cells (so SB01's 13 girder bar rows read as absent); and `bearings.items` carries no row tag
  at all, each field is tagged instead. A roll-up over a mixed table reports its WEAKEST tag — SB01's bars are
  Direct (G3 / G4 / G5, DRG-0654) plus Model rows from the engineer's table (ADR-088), so the summary says Model.
- **SB43 is not in the catalogue**: its description is not written, pending six owner inputs. It is the only
  non-Super-T bridge, so the catalogue is Super-T-only — a real limit on how far anything learned from it
  generalises, recorded in the document itself.
- Next in P8.1: girder spacing and span-by-span geometry (derived, not stored), then P8.2 the constraint model.

## 2026-12-17 — A24: chi traced (not a defect) and pinned; long-term loss times measured
- **chi is the AEMM ageing coefficient**, so it belongs to a one-step formulation. The detailed step-by-step method
  (`meth = 1`, which **every** example bridge runs) has no AEMM to age: chi survives there only in
  `differential_shrinkage`. The simplified method does use it. Pinned by `tests/design/test_loss_chi.py` **8/8**:
  | Method | chi on strand stress | chi on hog |
  |---|---|---|
  | Detailed (`meth = 1`) | none, 1,025.53 MPa at chi 0.5 / 0.8 / 1.0 | none, 67.425 mm at all three |
  | Simplified (`meth = 0`) | none, 871.53 MPa at all three | **51 % spread**: 100.645 / 76.923 / 61.111 mm |
  So the Assumed chi = 0.8 is not material to anything the platform reports today — but it would be, on the hog, if
  a bridge were switched to the simplified method. The two methods also differ by more than 10 % on the losses
  themselves (1,025.5 vs 871.5 MPa), so the method choice is itself an input that matters.
- **Long-term times** (what-if rows; no description changed). Mean effective strand stress at mid-span:
  | Last reported time | SB01 G01-02 | vs his 1,011 | SB41 EB 41A-S3-04 | vs his 1,144.7 |
  |---|---|---|---|---|
  | 130 d (as described) | 1,025.5 | +1.4 % | 1,022.1 | −10.7 % |
  | 3,650 d | 971.5 | −3.9 % | 961.8 | −16.0 % |
  | 10,000 d | 966.6 | −4.4 % | 956.6 | −16.4 % |
- **SB01 agrees on either basis** (+1.4 % to −4.4 %), so the age question is not material there. **SB41 EB's figure
  is above ours at every age**, so it is not a time basis at all. Both bridges carry the same strand (15.7 mm,
  150 mm², fpb 1,860) and the same jacking ratio 0.7491 — each Calculated from its OWN sheet (0600 for SB01, 0700
  for SB41, both printing 209 / 279 kN; checked for cross-project copying, there is none) — giving 1,393 MPa at the
  jack. On that basis his SB01 figure is 27 % total loss and his SB41 EB figure 18 %: **his two bridges differ from
  each other by more than either differs from the platform.** That is the line to put to him, and where A18 (his fpb
  1,695 / E 205) would show up if it applies to one bridge and not the other.
- Details: `projects/B12452/model/COMPARISON_REPORT.md` second update of 2026-12-17.

## 2026-12-17 — A09: prestress-loss inputs bounded. Not the cause on SB01; a real gap on SB41 EB
- Premise corrected: the **jacking force is already Calculated from the drawings** (209 / 279 = 0.7491, 0600
  prestressing notes) and the curing regime (70 °C, 8 h) and strengths are Direct. What is generic is the **ages** —
  and a drawing gives a transfer STRENGTH, not a transfer DAY, so they cannot be replaced by Direct values at all.
  The answer is therefore a band, not a replacement value.
- New `tools/loss_sensitivity.py`: varies each unknown input **at source** — in the D-1 override the Reader actually
  uses. Patching the dictionary `hog_inputs` returns silently misses Tav (consumed there to build k8 and the
  relaxation) and k4; both read as false zeros until this was fixed.
- Mean effective strand stress at mid-span, last reported time:
  | Bridge / girder | Platform baseline | Band (one input at a time) | Engineer | Verdict |
  |---|---|---|---|---|
  | SB01 G01-02 | 1,025.5 MPa | 999.8 to 1,055.0 | 1,011 | **inside**, baseline +1.4 % |
  | SB41 EB 41A-S3-04 | 1,022.1 MPa | 994.2 to 1,052.2 | 1,144.7 | **outside**, baseline −10.7 % |
- **So the assumed loss inputs are not a material part of the SLS gap on SB01** (it must be the SLS definition, Q3),
  while **SB41 EB has a real loss difference**; candidates are his strand basis (fpb 1,695 / E 205 against report
  table 2-3's 1,860 / 195 — A18) and the age his figure is quoted at.
- Two findings to establish, not assume: (1) **`chi` changes nothing** — neither the strand stress nor the hog
  (67.425 mm at chi 0.5 / 0.8 / 1.0), at any reported time including those after the deck pour where the detailed
  method's chi terms should apply; (2) the **last reported time is 130 days after transfer** (girder age 131 d), so
  a long-term figure of his would not be like for like. σ runs 1,243.2 / 1,067.4 / 1,017.8 / 1,021.4 / 1,025.5 MPa.
- Nothing adopted, no description written: every D-1 loss input stays Missing-Flagged. Details in each project's
  COMPARISON_REPORT.md.

## 2026-12-17 — A23 closed on our side: the pier pile gap is a per-pile-envelope vs shared-reaction reading
- New `tools/pier_line_share.py` (uses `governing_state` + `concurrent`, P4.1 / ADR-029). Under the state that
  governs SB41 WB P2-04, the four P2 piles carry **−167.2 / 346.4 / 1,246.4 / 1,723.5 kN, total 3,149.1** — while
  their separate envelopes sum to 7,042.2. **No single load position produces that sum**, so a per-pile envelope at
  a pier is a conservative upper bound by construction and the four cannot be added. The concurrent split is also
  strongly unequal, including uplift on the far pile: the model computes the real distribution.
- Reconciled against drawing 0201 table 1 (6,223 SLS), permanent 5,096:
  | Reading of the live part | SLS N | vs drawing |
  |---|---|---|
  | Shared over 4 piles, one span (M1600 787.3) | 5,883 | −5.5 % |
  | Shared over 4 piles, both spans | 6,671 | +7.2 % |
  | Shared, both spans (HLP400 817.4) | 6,731 | +8.2 % |
  | Worst pile, one span | 6,820 | +9.6 % |
  | Worst pile, both spans | 8,543 | +37.3 % |
  | **Platform reports today** | **9,307** | **+49.6 %** |
- **The drawing's value behaves like a shared pier-line reaction, not a worst-pile value.** So the pier pile
  difference is a like-for-like SCOPE difference, not a model error. S1600 and HLP400 agree (worst/shared ratios
  2.10 and 1.78 against M1600's 2.19).
- Open, and now a yes/no for the designer: is his table-1 per-pile value a shared reaction or a worst-pile value?
  Nothing assumed either way; the rows stay on the conservative worst-pile reading until he says.
- Run about 9 min. Details: `projects/B12459/model/COMPARISON_REPORT.md`.

## 2026-12-17 — A23: the pier pile live part attributed; the lane count is NOT the cause
- New `tools/pier_pile_traffic.py`: per-traffic-model and per-lane-count axial force at a pile head. SB41 WB span 1,
  P2-04, characteristic (SLS traffic factor is 1.0): **M1600 1,723.5 kN** governs, HLP400 1,458.4, S1600 1,332.1.
- Lane build-up, M1600: 1 lane 1,158.3 | 2 lanes 1,626.0 | 3 lanes 1,700.5 | 4 lanes 1,715.1 | 5 lanes 1,723.5.
  **Two lanes give 94 %, lanes 3 to 5 are worth 98 kN (5.7 %)** — so however many lanes his model loads, it cannot
  explain a 50 % difference. The first half of A23 is answered without asking the designer.
- Reconciliation at P2-04: permanent 5,096 + M1600 span 1 1,724 + span 2 about 1,724 + about 764 other SLS terms =
  the 9,307 envelope. The drawing's 6,223 leaves **1,127 kN for live**, closest to ONE span, ONE lane (1,158).
- So the real question is **how the pier reaction was distributed to the piles**: the platform takes the worst pile
  under the worst load position, while a value near one-lane-one-span is what sharing the pier line's reaction
  between the four piles gives. That is a like-for-like scope question, not a platform error.
- Next: the concurrent live reaction on all four piles at the position that governs P2-04, against four times the
  single-pile envelope. Details in `projects/B12459/model/COMPARISON_REPORT.md`. No platform number changed.
- Run time about 9 min (32 swept layouts, dc 0.25). Polled inside the turn; a background job dies with the reply.

## 2026-12-17 — A11: the pier pile difference is in the live-load part; the permanent load path is sound
- New `tools/pier_pile_breakdown.py`: solves each permanent case on its own and reads the axial force at the pile
  HEAD (the largest |N| along a pile is the toe, which also carries the pile's own weight — not the right number).
- SB41 WB P2-04, characteristic: span 1 self weight 1,596.4 + SDL 546.9, span 2 self weight 1,691.4 + SDL 542.8,
  less one share of the shared sill (in BOTH span models, 1,178 kN / 4 = 294.6), plus the wall above the sill
  (A12, 1,013.2) = **5,096 kN permanent**, which is **−18.1 %** against drawing 0201 table 1 (6,223). Below it.
- The platform's SLS envelope there is 9,307 kN, so about **4,200 kN is non-permanent** where the drawing's value
  leaves room for about 1,100. **The whole pier pile gap is in the live-load part.**
- **A11 is therefore not the main cause either:** joining the spans was its test and the recorded continuous run
  removes only about a third (+52.6 % → +33.3 %, +49.6 % with the wall). Two candidates now ruled out: A12 (widens
  it) and A11 (worth a third).
- What is left is narrow: the platform takes **5 design lanes** (carriageway 19.113 m, lane width 3.200, accompanying
  factors 1.0 / 0.8 / 0.4 / 0.4 / 0.4 = 3.0 lane-equivalents) in both spans with independent maxima, HLP400 on.
  Next (ours): which traffic model and how many loaded lanes govern P2-04, and whether a max-per-pile envelope is
  the right quantity against a per-pile design action. Then (designer): how many lanes his model loads at the pier
  and whether HLP400 is on it.
- Details: `projects/B12459/model/COMPARISON_REPORT.md` update section. No platform number changed.

## 2026-12-17 — A04: haunch load case made selectable (opt-in, ADR-089); worth a third of SB42's M* gap, little elsewhere
- `analysis.haunch_as_dead_load` (default FALSE, every project unchanged): the haunch concrete goes with the dead load
  at 1.2 instead of permanent SDL at 2.0 (ADR-054 stays the default). Implemented in `pdf2bim/model/loads.py`
  (`haunch_as_dead_load`, `sdl_case(..., haunch_part=...)`, part `DLh`) and honoured by `combinations.py` and
  `continuous.py` (which refuses a set of spans that disagree about the option).
- `tools/haunch_factor_shift.py`: the exact shift, from the haunch-only case SOLVED on the integrated model, without
  a full envelope re-run. Girder ULS sagging M* at mid-span:
  | Bridge | Girder | M_haunch | Shift | M* | vs report |
  |---|---|---|---|---|---|
  | SB42 | 42-S1-05 | 494.4 kNm | −395.5 | 16,270 → 15,875 | +7.8 % → **+5.2 %** |
  | SB41 EB | 41A-S3-04 | 129.5 kNm | −103.6 | 10,262 → 10,158 | +13.7 % → **+12.6 %** |
  | SB01 | G01-01 | 189.6 kNm | −151.7 | 15,584 → 15,432 | −2.1 % → **−3.1 %** |
- Confirms the 2026-12-15 first-order estimate (403 / 112 / 182 kNm) by solving rather than estimating. **Reading:**
  about a third of SB42's M* difference, little on SB41 EB, and on SB01 it moves the wrong way — the haunch factor is
  not the explanation of the M* gap. Which factor applies is still the designer's (A04, ADR-089 provisional).
- Tests: test_haunch_part 19/19 (new); test_loads 25/25, test_combinations 35/35, test_continuous 12/12 (unchanged).
- Not done: the full combined-actions re-run with the switch on (tens of minutes per bridge). The shift above assumes
  the governing combination does not change, which is sound for a permanent load but not yet shown by a run.

## 2026-12-17 — A12: pier above the modelled sill added on SB41 EB and WB; it widens the pier pile gap, A11 is the cause
- New `tools/pier_weight.py` + `tests/model/test_pier_weight.py` (14/14): weight of the pier between the top of the
  modelled sill and the bearing seats, from Direct values only (pile `rl_top` 0201, sill depth and wall size 0400 /
  0404, seat RL = `top_rl` − `bearing_height` 0601 / 0603, density 25.0 from the concrete schedule). Refuses rather
  than assuming when a dimension is not in the description. Wired into `projects/B12460/compare_report.py` and
  `projects/B12459/compare_report.py`.
- Added per pile: SB41 EB P1 762, P2 1,125, P3 314 kN; SB41 WB P1 (shared EB P2 wall, WB part) 1,013 kN.
- **Result: every pier pile row moves further from the drawing** — EB P1 +47.8 → +68.7 % SLS, P2 +69.1 → +87.2 %,
  P3 +64.5 → +73.1 %; WB P1 +52.6 → +68.9 %. The platform was already above 0201 table 1, so the missing weight was
  never the cause. **A12 is a completeness fix, not a gap-closer; the pier pile gap is A11** (each span modelled on its
  own, the two span envelopes added with traffic maxima taken independently, which double counts live load at a shared
  pier). Next test of that: the continuous-span path (ADR-082).
- No model re-run: the weight is added outside the model, so the arithmetic on the recorded run is exact and no
  platform number was changed. Details in each project's COMPARISON_REPORT.md update section.
- FLAG carried: SB41 EB P3's headstock length is not separately dimensioned in this set; the pile cap length 13.220 m
  is used for it (654 of that pier's 941 kN), and the row says so.


## 2026-12-16 — WB continuous M* "change" investigated: no engine change
- The −21.2 % was my misreading: mid-span 13,650, not the peak. Peak along 41B-S1-09 is 14,128 at t = 0.4 (ULS-B-0102), −18.4 % vs 17,320, against 14,203 (−18.0 %) before; the 0.5 % is station sampling.
- Checked directly: engine 5257ac8 (git worktree) vs HEAD on the B12459-S1 model, every primitive case at the girder mid-span (DLc, SDLp, SDLs, M1600, S1600, HLP, wind): identical to 0.5 kNm. The repository clone was shallow; unshallowed to read 5257ac8.

## 2026-12-16 — D5: SB41 WB girder bottom bars added (DRG-0766, Direct), SB02 still open
- B12459-S1 and B12459-S2 descriptions now r3: three bottom bar rows Direct from DRG-0766 (types F1 to F12; WB girders are F7 to F9). Hashes re-stamped and checked. Decision D-2 in each log.
- 41B-S1-09 simply supported mid-span φMu 17,019 vs report 17,720: −4.0 % (was −14.7 %). Lower bound: web / flange / deck bars not added (no table).
- Continuous run (S1 + S2, 35 min) done: 41B-S1-09 φMu 17,521 (−1.1 %, was −12.5), hogging φMu over pier 15,450 (+5.1 %), M* sagging peak 14,128 (−18.4 %, was −18.0 %; the −21.2 % first quoted was the mid-span value, a misreading, corrected 2026-12-16). Dashboard rows updated.
- SB02 (B12453): its girder bar sheet is DRG-0655, not 0654 (SB01). The drawing is not in this workspace and the bars are not assumed from SB01. Needs the 0655 reinforcement section from the owner.

## 2026-12-16 — D3: girder_checks re-run with bars and deck bars in (SB42, SB41 EB, SB01)
- Mid-span φMu vs report: SB01 G01-02 +3.9 % (was −15.1), SB42 42-S1-05 +7.3 % (was −14.3), SB41 EB 41A-S3-04 +3.8 % (was −13.6). M*: SB42 +7.8 %, SB41 EB +13.7 %, SB01 −2.1 % (unchanged). SB01 utilisation M*/φMu G01-02 1.03 to 0.84, G01-01 1.09 to 0.89.
- Files: `projects/B12452/model/B12452.girder_checks.md`, `projects/B12461/model/B12461-S1.girder_checks.md`, `projects/B12460/model/B12460-S3.girder_checks.md` (new) and an update section on each COMPARISON_REPORT.md. Tables in those reports above the update are the older run.
- Not re-run: SB02 and SB41 WB (no bars in their descriptions); they still show −12 to −18 %.
- Run time: SB42 and SB41 EB each under 10 min, SB01 about 27 min. A background job dies when the reply ends (container), so long runs must be polled inside a turn.

## 2026-12-16 — SB42 abutment A arc vs straight support line (A16): `tools/abutment_arc_offset.py`
- Calculated from Direct values (B18 / B14 coordinates, R 154.089): sagitta 81.6 mm, so the middle bearings sit 0 / 61 / 82 / 61 / 0 mm off the straight line (girders 01 to 05).
- Girder spans change by at most 0.27 % (about 0.5 % on moment). 42-S1-05, the compared girder, is an end bearing: offset 0.0 mm. Shear and torsion effect is of the same small order.
- So the straight line is NOT the cause of the SB42 V* +40 %. A16 closed as bounded. The +40 % stays a definition question for the designer (his shear definition is not stated). Sign of the offset (towards or away from the span) was not read from 0300; only the size is used. No model re-run was needed.

## 2026-12-16 — design actions M* by load case (A20, A21): `docs/DESIGN_ACTIONS_COMPARISON.md`
- Bearing chord matches his span (SB41 24.884 vs 24.886 m; SB42 31.279 vs 31.283 m). The 25.710 / 32.180 m are end-to-end lengths. The earlier "span differs 3.3 %" is withdrawn.
- His printed lines are ULS-factored staged simple-span contributions; the platform is one integrated model with factors 1.2 / 2.0 / 1.4 / 1.8. The earlier "+25 % / +27 %" against unfactored Msw / Mwet was not like for like and is withdrawn.
- Factored platform vs his, mid-span: live +7 % (SB42) and +27 % (SB41 EB); SDL about 1.7 to 1.8 times his; self weight -17 % (SB42) and +6 % (SB41). Cause not settled: his factors and live distribution are not in the RTF. No platform number changed.
- New: `tools/ca_pickle_build.py`, `tools/case_moments_midspan.py` (per-case girder moment at mid-span from the combined actions). Not run through pytest (tools, not library code).

## 2026-12-16 — like-for-like comparison with the engineer's snapshot inputs (`tools/engineer_like_for_like.py`)
- Platform run with his tendons, his whole reinforcement table (deck bars included) and his strand property (1,695 / 205, elastic-plastic), mid-span, N = 0; his results as printed. Sagging Mu / phiMu, hogging phiMu: SB01 +0.9 % / +0.9 % / -1.7 %; SB41 EB +1.3 % / +1.3 % / +0.6 %; SB42 (38 tendons, no row A) +2.6 % / +2.7 % / +4.2 %.
- Not matched: platform prestress losses (D-1 Assumed; mean effective strand stress 1,026 / 1,022 / 1,099 MPa vs his 1,011 on SB01 and 1,144.7 on SB41), his depth / deck (SB42 1,745 vs 1,800, SB41 span 24.886 vs 25.710 m), axial load (SB41 -92.7 kN).

## 2026-12-16 — deck bars in the ULS section (opt-in) and hogging capacity reported (A19, A22 code step)
- Finding on A19: the "hog" side of `girder_sls.staged` takes the face from the sign of the minimum-envelope moment (`face = top if Mu >= 0 else bot`), so a simply supported span with no hogging demand reports a SAGGING capacity in the hogging column (that was the 14,463). Not a bug in the capacity, a missing output.
- `girder_sls.staged` now also returns `Muo_hog0`, `phiMu_hog0`, `kuo_hog0` (top face in tension, N = 0, whatever the demand); carried in `girder_design.checks_along` results; `tools/girder_checks.py` prints a hogging capacity line per girder.
- `girder_design.checks_along`: new option `design.girder_options deck_bars_in_uls` (default false: other projects unchanged): the description's typical deck_bars go into every open station's section (pier runs as before). Set true (Model, decision D-3 / D-4, owner) in B12452 r4, B12460-S3 r4, B12461-S1 r5.
- Mid-span check through `staged` on SB01 G01-02 (deck bars N16 @150 over the deck strip): sagging Muo 22,164, phiMu 17,731 (21,722 / 17,378 without; engineer 21,518.3 / 17,214.7); hogging phiMu -5,569 (-2,042 without; engineer -4,057, his deck steel is D12).
- Tests: test_girder_checks 10/10 (2 new: hogging capacity sign / bounds, deck_bars helper), test_girder_flexure 8/8, test_stations 11/11, test_benchmark 4/4. test_girder_sls and test_girder_shear need `dist/BR13A_grillage_dashboard.html`, absent in this clone (they fail on the node step before and after this change).

## 2026-12-16 — owner drops the SB41 EB bottom-stack / sheet question (not important)
- Not pursued: which bottom stack applies to 41A-S3-04 (his N24 x3 vs DRG-0766 N32 / N24 / N32) and the SB41 EB sheet citation. SB41 EB bars stay Model (engineer's table). No owner items left on the daily list.

## 2026-12-16 — SB42 engineer tendon table (38 tendons) compared with the platform strand pattern
- All 38 of his tendons match the platform's pattern for 42-S1-05 in position AND debond length (8 at 60, 12 at 110, 12 at 160, 6 at 210; checked row by row against B12461-S1 strand_pattern). The platform has 2 more: row A at +-495, 1,435 above the soffit (DRG-0724; survey: span 1 rows A 2 / C 6 / D 12 / E 12 / F 8 = 40). His section view shows those positions as '+' (unused grid positions). So his SB42 model omits the two row A strands.
- Platform keeps 40 (Direct, 0724). Like-for-like with 38 strands + his strand + his bars (rows 1-64): sagging Mu 20,179 (+2.6 %), phiMu 16,143 (+2.7 %); hogging phiMu -5,750 vs his -5,519.7 (+4.2 %).
- His new moment plot (38-tendon screen) reads permissible +15,789.47, design 14,028.29, negative -5,667.401; the earlier SB42 plot read 15,730.55 / 14,778.33 / -5,519.65 (RTF phiMu 15,723.2 = report 15,726). Not reconciled which run is current; with -5,667.4 the platform hogging is +1.5 %, with 15,789.47 sagging phiMu is +2.2 %.
- Row A: the platform follows the drawing; whether the engineer deliberately omitted them (SB41 EB table does carry its 1,435 tendon) is for the designer, not pursued (owner: do not go deep on small differences).

## 2026-12-16 — SB42 reinforcement rows 48-64 read (second screenshot, section 14.475 m); rows 65+ still unseen
- Rows 48-64: deck bars D16 at y 1574 (x -1050 ... 1350; 900 from 7.821 m, 1050-1350 from 7.821 to 23.462 m). With rows 1-64 (14,904 mm2) the platform gives sagging Mu 20,920 / phiMu 16,736 (platform strand) vs engineer 19,675.7 / 15,723.2; with his strand 20,293 / 16,235.
- Dominant SB42 difference now: the 2 strands at 1,435 (row A, from 0724, 40 strands in the platform) are not in the engineer's tendon listing as read (38). With 38 strands and his strand: sagging Mu 20,179 (+2.6 %), phiMu 16,143 (+2.7 %); hogging phiMu -5,750 vs his -5,519.7 (+4.2 %, was +13 % with 40 strands: those two strands act as tension steel in hogging). Need his full SB42 tendon table to decide whether he has row A; tool `tools/sb42_engineer_rebar_whatif.py` now carries rows 1-64.

## 2026-12-16 — like-for-like comparison basis (owner): platform with the engineer's own reinforcement and strand property
- Owner direction: compare with the same reinforcement as his model; engineers may draw more steel than the design model carries.
- Sagging phiMu, his bars + his strand (1,695 / 205): SB01 17,377 vs 17,214.7 (+0.9 %); SB41 EB 13,899 vs 13,725.5 (+1.3 %); SB42 16,233 vs 15,723.2 (+3.2 %, rows 48+ unseen). Hogging phiMu, his full bar table: SB01 -3,978 vs -4,057; SB41 EB -5,348 vs -5,328.8; SB42 -4,316 vs -5,519.7 (rows 48+ unseen).
- SB41 EB with the DRG-0766 bottom bars (N32 / N24 / N32, 4,122 mm2 vs his 2,714): Mu 18,768 vs 17,834 with his bars (+5 %), +9.4 % vs his 17,156.8. Steel on the drawing above what his design model carries would show as a platform-above-engineer difference; to be settled by the girder type of 41A-S3-04.

## 2026-12-16 — DRG 410766 (SB41 / SB42 girder reinforcement section 1) cited
- Drawing (owner screenshot): 'Fx'G40 2-N32 / 'Fx'G2 1-N24 in three levels at 65 + 100 + 100 above the soffit (girder types F1 to F12), G3 1-N16-S-150EF and G4 2-N16-V-150EF (webs), G7 4-N12-S-150 per side of the top flange ("4 EQUAL SPACES"), 30 cover. Section index strip lists sections 1 / 19 / 37 / 52 / 67 / 85 / 103 on 0750-0762.
- SB42 (B12461-S1 r4, D-3): bottom bars now Direct, DRG-0766: N32 / N24 / N32 at 65 / 165 / 265 (engineer's table: 58 / 160 / 266). Mu 20,623 (was 20,630, +4.8 % vs 19,675.7 unchanged). Web and top-flange rows stay Model (heights from his table). Top flange: 4 per side matches SB01 / SB41 tables; SB42 table has extra N12 at 1,200 / 1,350 (7.821-23.462 m) not on this section.
- OPEN, SB41 EB 41A-S3-04: his table has N24 at all three bottom levels, the drawing shows N32 / N24 / N32 for F1-F12. With the drawing bars the bottom steel is 4,120 vs 2,714 mm2 per two stacks (+52 %); not applied. Need the girder type of 41A-S3-04 and which G2 / G40 it takes.

## 2026-12-16 — deck bar size settled from 0750 (A22 closed)
- 0750 label: D2 216-N16-S-150 NF / D3 216-N16-S-150 FF = N16 at 150, both faces. The description (deck_bars N16 @150 cover 61) is right; the engineer's SB01 table (D12) differs from the drawing here. Platform follows the drawing. SB01 hogging phiMu with the drawing deck bars -5,672 vs his -4,057 (+40 %, his deck steel is smaller): an engineer-model difference, not a platform error; SB41 EB (his D16) +9 %.
- Next code step: deck bars into the sagging ULS section and the hogging capacity into the girder check output (A19), with tests.

## 2026-12-16 — hogging capacity check (A19), tool `tools/hog_capacity_check.py` (not wired into girder_checks yet)
- Method: top face in tension, N = 0, strands at their effective prestrain, `nm.mu_at_n(face="bot")`. Mid-span sections.
- With the engineer's whole bar table (his deck bars included): SB01 phiMu -3,978 vs his -4,057 (-1.9 %); SB41 EB -5,348 vs -5,328.8 (+0.4 %); SB42 -4,316 vs -5,519.7 (-22 %; his rows 48+ unseen, probably deck bars). The method agrees where the bars agree.
- With the description's deck bars (N16 @150 over beff, from 0750): SB01 -5,672 (+40 % vs his -4,057), SB41 -5,812 (+9 %), SB42 -6,934 (+26 %). SB01 is the deck bar size: his table has D12, the description N16 (A22). For hogging the deck bar size is NOT small.
- Axial load (his -92.7 kN on SB41) not modelled. Not yet wired into the girder check output; the 14,463 in the old hogging column is still the sagging value until that is done.

## 2026-12-16 — owner accepts the residual nominal-Mu difference (ADR-088); moving to hogging capacity (A19)
- Recorded as ADR-088: the +1 to +5 % residual is attributed to deck bars, remaining girder bars and the strand property and is not pursued. A18 (strand property), A22 (deck bar size) and the sheet citations stay open but are off the daily list.
- Next: hogging ULS capacity of the simply supported girder section (A19).

## 2026-12-16 — owner confirmed the engineer's reinforcement matches the drawings (SB01, SB42, SB41 EB); bars added to SB42 and SB41 EB descriptions
- Owner confirmation recorded as decision D-2 in `B12461-S1` and `B12460-S3` (by owner, accepted). Rows tagged Model with a note (engineer's table, owner-confirmed against the drawings, sheet number not given): upgrade to Direct when the sheet is cited. SB01 (r3) keeps its 3 Direct rows (DRG-0654) and 10 Model rows for the same reason.
- B12461-S1 r3: 13 bar rows from table rows 1-47 (rows 48+ not seen; deck rows excluded). B12460-S3 r3: 11 rows from table rows 1-58 (deck rows excluded). Each type is shared by every girder of its span: the table is for one internal girder (42-S1-05 / 41A-S3-04), edge girders unchecked.
- Mid-span nominal Mu from the descriptions: SB01 G01-02 21,693 (+0.8 % vs 21,518.3); SB42 42-S1-05 20,630 (+4.8 % vs 19,675.7; phiMu 16,504 vs 15,723.2); SB41 EB 41A-S3-04 17,630 (+2.8 % vs 17,156.8; phiMu 14,104 vs 13,725.5). All three were -13 to -16 % before.
- Residual +1 to +5 % (all above him): his strand property 1,695 / 205 (about -3 %; report table 2-3 says 1,860 / 195), axial load not modelled, deck bars not in the ULS section, deck width, depth / span differences (SB42 1,745 vs 1,800; SB41 span 24.886 vs 25.710).
- Tests: test_stations, test_girder_flexure, test_girder_checks, test_register pass (see output). COMPARISON_REPORT.md files not regenerated.

## 2026-12-16 — SB01 girder bars now in the description (revision 3, decision D-2)
- `B12452.bridge.0.2.json` r3 (hash stamped; r2 kept in history/): `supert_types[ST1].bars` has 13 rows. G3 / G4 / G5 (2xN28 @65, 2xN24 @165, 2xN28 @265) are Direct, DRG-0654. The rest are tag Model, from the engineer's program table (owner screenshots): 7 web pairs N16 at 415-1315, top flange N12 (6 @1475, 2 @1470), 2xD24 @60 from 10.75 to 22.75 m. Owner instruction 2026-12-16: assume the engineer's table correct (decision D-2, by owner). Replace the Model rows with Direct values when DRG-0654 is read. `values.py` carries the same rows but a full `build.sh` rebuild is NOT safe now (adds required `setout_*` members as Missing-Flagged and breaks geometry): rows were patched into the committed r2 JSON.
- Result G01-02 mid-span from the description: Mu 21,693, phi 0.8, phiMu 17,354 (dn 275, kuo 0.164) vs engineer 21,518.3 / 17,214.7: +0.8 %. Was 18,082 / 14,466 (-16.0 %).
- Deck bars NOT in the ULS section: the description's deck_bars (N16 @150, from 0750, Calculated) are not used by `station_section`; the engineer's table has D12 deck bars at 1,556 / 1,669 (conflicts with N16 @150: query). Adding his deck rows would give 21,865.
- Tests: test_stations 11/11, test_girder_flexure 8/8, test_girder_checks 8/8, test_geometry 38/38, test_format_0_2 47/1 (same single failure with this change stashed: BR13A 0.1 file check). Full suite not run (timed out); COMPARISON_REPORT.md for B12452 not regenerated.
- SB42 and SB41 EB descriptions still have empty girder bars (what-if tools only).

## 2026-12-16 — SB01 bars checked against the drawing crop (DRG 0654 girder section, owner screenshot)
- The crop shows G3 / G4 / G5 = 1-N28 / 1-N24 / 1-N28 at 65 / 165 / 265 mm from the soffit (100 typ), G7 = 1-N16-S-150EF in the webs, G10 'n'-N12-S in the top flange. Bottom bar sizes and heights equal the engineer's table rows 1-6 exactly.
- Not on the crop: web G7 heights, top-flange count 'n', deck bars, the 2xD24 at 60 (10.75-22.75 m) in his table, lateral positions.
- G01-02 mid-span Mu (what-if, tool `tools/sb01_engineer_rebar_whatif.py`): no bars 18,082; drawing-confirmed bottom 6 bars 20,290; + webs (his heights) 21,046; + his D24@60 21,670; all 60 rows 21,865 (engineer 21,518.3). Description still unchanged: adopt as Direct once the sheet number and remaining bars are read.

## 2026-12-16 — SB41 EB span 3 (41A-S3-04) engineer output + reinforcement (WHAT-IF, not adopted)
- Engineer output (user RTF + screenshots, section 12.443 m of span 24.886 m, AS 5100.5:2017 Amd 1): sagging Mu 17,156.8, phi 0.79854 (with axial -92.7 kN), phiMu 13,725.5 = report table 4-31 (13,725). dc 0.1681, kuo 0.1176. Hogging phiMu -5,328.8. 38 tendons, depth 1,715 (precast 1,515 + in situ 200, no haunch). Effective strand stress 1,144.7 MPa. Strand fpb 1,695 as SB01/SB42.
- Reinforcement (58 rows, complete; tool `tools/sb41eb_s3_engineer_rebar_whatif.py`, bars by height above soffit; not from drawings): 12,466 mm2 total, girder 6,434.
- Platform mid-span: no bars Mu 14,865 (recorded 14,877) -> girder bars 17,617 -> all rows 17,820 (phiMu 14,256) vs engineer 17,156.8: +3.9 % (was -13.4 %). With his strand property 17,374 (+1.3 %). Axial -92.7 kN not modelled.
- Open differences: platform span 25.710 m vs his 24.886 m (+3.3 %); platform depth 1,732 (haunch 17) vs 1,715; his M* total 7,916.1 (erection 1,388.7 + construction 1,049.7 + SDL 851.7 + live 4,626.0) differs from the report table 4-31 M* 9,023 and the platform's 10,304: which M* the report designs to is unresolved.
- Third bridge showing the same cause: missing girder / deck bars in the descriptions (A17).

## 2026-12-16 — SB01 engineer reinforcement added to capacity (WHAT-IF, not adopted)
- Source: owner's screenshots of the engineer's SB01 reinforcement table, all 60 rows (section 16.75 m of 33.5 m). NOT from the drawings; B12452 description unchanged. Tool: `tools/sb01_engineer_rebar_whatif.py`. Bars placed by height above soffit (platform depth 1,733; his deck top not read, about 1,714 from the picture).
- Bars: 2xD28@65, 2xD24@165, 2xD28@265, 14xD16 in webs (415-1315), 2xD24@60 (debonded 10.75-22.75 m, in at mid), D12 at 1,475 / 1,470 (girder top flange) and 1,556 / 1,669 (deck). Total 11,385 mm2, girder 7,992 mm2.
- G01-02 mid-span: no bars Mu 18,082 -> girder bars 21,671 -> all 60 rows 21,865 (phiMu 17,492; dn 256, kuo 0.153) vs engineer Mu 21,518.3 / phiMu 17,214.7: +1.6 % (was -16.0 %). With his strand property 21,721 (+0.9 %).
- Missing reinforcement is the main cause on both SB01 and SB42. Still to do: read the same bars from the drawings before they enter the description as Direct (A17).

## 2026-12-16 — SB42 engineer reinforcement added to capacity (WHAT-IF, not adopted)
- Source: owner's screenshot of the engineer's reinforcement table (rows 1-47 of the section at 15.642 m; rows 48+ cut off). NOT from the drawings; B12461-S1 description unchanged. Tool: `tools/sb42_engineer_rebar_whatif.py`.
- Bars: 2xD32@58, 2xD24@160, 2xD32@266, 14xD16 in webs (380-1280), 10xD12 in girder top flange (1462), 17xD16 deck (1706 = 39 below his deck top 1745); Grade 500, E 200 GPa. Girder-bar area 8,068 mm2 (my earlier 4,000 estimate was low).
- Result 42-S1-05 mid-span (platform strand, AS 5100.5 block): no bars Mu 16,650 -> girder bars 20,618 -> all 47 rows 20,908 (phiMu 16,726; dn 170, kuo 0.098) vs engineer Mu 19,675.7 / phiMu 15,723.2: now +6.3 % (was -15.4 %).
- Residual +3..6 % candidates (none adopted): engineer strand 1,695/205 e-p (-2.9 % -> 20,291); 38 vs 40 strands (-0.3 %); deck width (-1..-2 %); rows 48+ unseen; his deck 230 vs 200+85 haunch; moduli. Missing reinforcement confirmed as the dominant cause.
- Still to do: read the same bars from the drawings (A17) before any enters the description as Direct.

- 2026-12-16 (later): **SB42 engineer program output (RTF + 2 screenshots) compared with the platform, 42-S1-05 mid-span.** Same finding as SB01. Engineer: Mu 19,675.7, phi 0.799116 (AS 5100.5:2004 Table 5/2.2, with axial 111.13 kN), phiMu 15,723.2 = the report's 15,726 (phiMu, not Mu). Platform: Mu 16,650 (recorded 16,660), phiMu 13,320 without axial (recorded 13,484 with N*): nominal -15.4 %. Span is NOT the cause: engineer 31.283 m, platform bearing chord 31.279 m. Strand properties again 1,695 / E 205 in his model. His ULS section again carries bars (bottom layer at 58 mm yielding at 500 MPa, top layer at 1,706 mm in compression); platform has none. A strands-only what-if (his strand property + block coefficients in our engine) gives Mu 15,781, so the same reinforcement explanation holds: about 4,000 mm2 of net tension steel is implied on both bridges (order of magnitude, not a value to adopt). Design action: engineer M* 15,089.398 = erection 2,561.19 + construction 2,377.74 + SDL 1,828.81 + thermal 16.37 + live 8,305.29 (axial -116.9) = the report; platform 16,354 (+8.4 %); component split of the platform not yet compared. Other differences to settle: his total depth 1,745 (230 mm over the girder; strain data put the extreme fibre at 1,775) against the platform's 200 + 85 haunch = 1,800; his tendon listing tops out at 210 (no 2 strands at 1,435 as the platform reads from 0724: 40 vs 38 strands, tendon table needed); concrete moduli C40 40.6 / C60 49.8 against report table 2-1 (32.8 / 36.5); design code set to AS 5100.5:2004 while the report is AS 5100:2017. Correction to my earlier SB42 shear arithmetic: the girder span is 31.279 m (bearing chord), not the 28.87 m I took from the chainage difference, so V reaches the report's 1,716 kN about 4.5 m from the support, still 0.14 of the span; the conclusion is unchanged. Nothing in the platform was changed.
- 2026-12-16 (later): **Q1 settled from the engineer's own SB01 program output (RTF + screenshots; the .sst file is a geometry-only DXF).** The report's 17,218 is phiMu: the program prints `Ultimate capacity of section = 0.8 x 21,518.3 = 17,214.7 kNm` (AS 5100.5:2017 Amd 1, mid-span, 'ULS PE + ULS Traffic + SLS Thermal'). So the 12-18 % difference is real, in the nominal Mu: platform Muo 18,082 against 21,518 (-16.0 %). It is not a definition. Strand layout (48 positions) and all 20 debond lengths equal the platform's; M* 15,924.07 at 16.75 m (erection 2,581.74 + construction 1,974.60 + SDL 1,553.67 + live 9,814.05) equals the report and is -2.1 % from the platform on G01-01. What-if only, nothing adopted: the engineer's strand (fpb 1,695, E 205, elastic-plastic) takes -383 kNm and AS 5100.5:2017-form block coefficients +46 kNm, leaving 3,773 kNm unexplained. The engineer's ULS section carries reinforcement (bottom layer at 60 mm yielding at 500 MPa, top layer in compression; bar symbols in the bottom flange) and the platform description has girder bars empty: the likely main cause, to be read from the girder reinforcement drawings (Direct), not taken from the model. Corrections to my own earlier statements: the deck / girder bars are not 'small and upward', and last turn's reading that the column might be nominal was wrong. Other: engineer's strand fpb 1,695 / E 205 differs from report table 2-3 (1,860 / 195); effective stress after losses 1,011 MPa against the platform's about 930; the platform's hogging phiMu column shows 14,463 (the sagging value) against the engineer's 4,057. Nothing in the platform was changed.
- 2026-12-16 (later): Owner is settling Q1-Q3 himself rather than sending them to the design engineer. A self-check pack was issued (all five bridges' report-vs-platform results, the narrowing arithmetic, and the report tables / drawing sheets per query); dashboard `today` D6 changed to match. Note added at the head of `docs/DESIGNER_QUERIES.md`. The strongest internal test found: the report's own printed utilisations (SB42 96 % = 15,089 / 15,726; SB41 EB 66 % = 9,023 / 13,725) compare M* directly against the tabulated capacity, which points Q1 towards phiMu and so towards a real nominal-capacity difference of 15-22 % to chase, not a definition. Arithmetic only; no run, no number changed.
- 2026-12-16: Daily list rewritten on the dashboard (`today` D1-D6, dataset v5) and the `actions` dataset refreshed to record that A01 / A07 / A08 are drafted as Q1-Q3 in `docs/DESIGNER_QUERIES.md` and awaiting send. Repository checked: branch `p4-verification`, head `ad0d16b`, working tree clean, local equals remote; `stages` still correct as built. No engineering numbers changed.
- 2026-12-15: Gap-closure action A06 — **the critical-section explanation for SB42's +40 % shear does not survive.** The platform's 2,404 kN sits at the girder end; a section one or two effective depths in still leaves +21 to +30 %, and V only reaches the report's 1,716 kN **4.13 m from the support (0.14 of the span)**. Shear agrees within 7.4 % on all four other bridges, so this is SB42-specific, not a definition. Next candidates: a different girder or section in the report, or the curved abutment A idealisation (concurrent torsion at that end is 1,571 kNm). Query A07 sharpened accordingly.
- 2026-12-15: Gap-closure action A04 first order — the haunch factor (SDL 2.0 against dead load 1.2) is worth 403 kNm on SB42 42-S1-05 (+8.4 % → **+5.7 %**), 112 kNm on SB41 EB 41A-S3-04 (+14.2 → +13.0) and 182 kNm on SB01 G01-01 (−2.1 → −3.3). **SB02 carries no haunch at all** (the crest curve cancels the precamber, ADR-054), so the planned SB02 sensitivity was pointless and was redirected to SB42. The factor explains about a third of the SB42 gap and little elsewhere; action A05 (the report's critical girder) is now the leading candidate for the rest. First order only — to be confirmed by a re-run behind an opt-in switch, default unchanged.
- 2026-12-15: Gap-closure action A02 done — SB01 girder capacity run (`projects/B12452/model/B12452.girder_checks.md`): G01-02 mid-span **Muo 18,076** against the report's 17,057 is **+6.0 %**, where phiMu 14,470 reads **-15.2 %**. SB01 was the last of the five bridges without a recorded Muo. **All five now say the same thing: +2.6 to +9.6 % as a nominal capacity, -12.5 to -17.9 % as a design capacity.** The query to the designer (A01) is which the report's tables mean. Nothing was changed to produce this.
- 2026-12-15: OpenSeesPy cross-check stage 1 (ADR-087), `test_opensees_crosscheck.py` 16/16: closed forms (Euler, shear, rigid offsets, and shear combined with offsets), BR13A superstructure grillage as a Euler model to 6e-9 relative, and **as built with the shear areas to 1.8e-5** — the solver's Asy / Asz had never been checked against a second engine. Finding: `ElasticTimoshenkoBeam` drops `-jntOffset`'s rigid arms (the converter refuses that combination; a test pins it). Stage 2 (24/24): integrated model - 8 bearing links with length, 148 soil spring nodes - Euler to 1.3e-10 m, pile toes and spring forces below 0.0001 kN, as built to 0.0036 kN; a global equilibrium check is in the test. Stage 3a (32/32): modes. Our torsional rotary inertia (polar Iy + Iz) matches a closed form at 6.879 vs 6.877 Hz where OpenSees' J convention gives 56.5 — the solver is right, confirming what the PyNite check found. Second OpenSees limitation pinned: its consistent mass is not consistent with `-jntOffset` (OpenSees against itself, 7.96 vs 11.15 Hz), so modes use explicit arms. With both conventions aligned the first 6 frequencies agree to 7.9e-6 (grillage) and 6.0e-5 (integrated). Next: stage 3b, the response spectrum and the lumped-vs-consistent mass question that the platform and MIDAS differ on.
- 2026-11-23: Independent cross-check of the solver against PyNite (ADR-087): BR13A superstructure grillage agrees within 0.01 % (test_pynite_crosscheck 6/6); integrated model added (0.05 %, 8/8). Next: SB43 stage 4b.
- 2026-11-23: SB43 stage 4b-1 radial-member geometry (ADR-086), test_radial 7/7; 4b-2 radial plank grillage (test_radial_model 6/6, PyNite-checked). 4b-3 substructure on curved supports (9/9). 4b-4 every load case + combinations on the radial model (12/12). 4b-5 plank checks on the radial model (14/14): the radial path runs end to end. SB43 itself waits on the owner's inputs.
- 2026-11-20: Plank decks stage 2a (ADR-085): plank grillage on bearings in the builder and thermal cases; combined actions run on a plank deck; stage 2b integral abutments (fixed plank-to-headstock links, backfill springs `supports[].abutment_spring`); test_plank_model 10/10; stage 3a RC plank flexure + SLS bar stress (test_plank_design 7/7); stage 3b shear / torsion + interface shear demand (9/9, model 12/12). Stage 3c-1: girder_checks tool and the app handle plank lines. Stage 3c-2: prestressed planks (losses + staged SLS / ULS). Stage 4a: SB43 survey (portal roof, 91 radial planks → ADR-086 geometry needed). Next: stage 4b radial-member geometry.

**2026-11-10:**
- Prestress/debonding rules fact-checked: `docs/PRESTRESS_DESIGN_RULES.md`.
  - Studio (ADR-064): TfNSW 50 % + adjacency debonding rule, transfer limit 0.5 / 0.6 f'cp chosen by stress distribution, development-length information row.
- SB01 haunch Calculated from levels: 18–38 mm.
  - Re-run `runSB01h` (`projects/B12452/model/COMPARISON_REPORT.md`): M* −2.1 %, SLS −3.3 %, φMu −15.1 %, V* +5.8 %.
  - Note: `projects/B12461/model/PHIMU_SLS_NOTE.md` §5.
- 2026-11-19: Studio substructure elevations from model_view.json (G-4). MIDAS moving-load export blocked on a native .mct sample.
- 2026-11-19: Continuous spans stage 1 — `model/continuous.py` `join` (ADR-082); stage 2a `from_spans` (span results onto the joined model); stage 2b combined actions on the joined model (SB41 WB 41B-S1-09 ULS hog −11,255 kNm vs report 14,521); test_continuous 12/12, test_continuous_actions 7/7. Stage 3: chain tools take several span descriptions; SB41 WB continuous comparison in projects/B12459/model/COMPARISON_REPORT_CONTINUOUS.md (hogging capacity without deck steel → utilisation > 1, stage 4). Stage 4a: staging Direct from 0575 (deck cast on the continuous girders), stress bars recorded. Stage 4b: pier hogging check with the 0850 deck bars and 0575 stress bars (SB41 WB 41B-S1-09 φMu 15,052 vs report 14,698). Stage 5: earthquake and whole-bridge braking / centrifugal on the joined model. Studio: HLP400 heavy load platform (ADR-083, v22). App runs continuous bridges (custom.continuous_spans; B12459-S2 full chain done). HLP central-gap variants on continuous bridges (stage 7). HLP from the cover sheets (ADR-084): SB41 WB positions, BR13A HLP400 added (D-49). Next: B12452 SB01 HLP lane-line positions. Next: owner — stress bar UTS, span-2 hogging query.
- 2026-11-19: Alignment views in the Studio from platform geometry.json (ADR-081).
- 2026-11-19: Studio ULS combinations as the platform and the negative temperature gradient (ADR-080). Tier 3 complete.
- 2026-11-19: Studio optimiser and AI assistant work on per-girder strand patterns (ADR-079).
- 2026-11-19: Studio "Live-load model" page generated from the inputs.
- 2026-11-18: Studio section drawings zoom / pan.
- 2026-11-18: Studio temperature gradient in the SLS checks; SLS combinations generated as the platform (ADR-078).
- 2026-11-18: Studio design tab complete (ADR-077): cracked-section stage, shear / torsion detail, added construction stages; Studio republished.
- 2026-11-18: Example bridges re-run in the app (B12626, B12453, BR13A, SB02-GEN): runs carry traffic.json and member properties. Tier 2 leftovers closed.
- 2026-11-18: Moving-load states for headstocks and piles; static online copy carries traffic.json and loads (ADR-076).
- 2026-11-18: App Model 3D member pick (ADR-075). Standards verification against licensed editions removed from the to-do list: the owner holds the codes and will point to them when a clause needs checking.
- 2026-11-18: Strand placement cover check (ADR-074), platform and Studio (v14).
- 2026-11-18: SB42, SB41 EB and SB41 WB re-run with the development-length cap: comparison reports unchanged (only run names); see VERIFICATION_STRATEGY.
- 2026-11-18: Strand capacity reduced inside the development length (ADR-073), platform and Studio; Studio republished (v13). Tests: prestress checks 15/15, girder design suites pass, Studio 47/47 + 12/12.
- 2026-11-18: SB41 WB (B12459) indicative run (continuity not modelled): two spans through the chain; 41B-S1-09 vs report table 4-27: sagging M* −2 %, V* +7 %, φMu −15 %; SLS tension and transfer compression higher (strand reading to re-check). `projects/B12459/model/COMPARISON_REPORT.md`.
- 2026-11-17: SB41 EB (B12460) verified as SB42: four spans through the chain; vs report tables 4-31 / 4-32: M* +14 %, V* +2 %, φMu −14 %, transfer compression +12 % (`projects/B12460/model/COMPARISON_REPORT.md`).
- 2026-11-17: SB41 / SB43 survey (`projects/B12460/extraction/SURVEY.md`): SB41 EB next; SB41 WB indicative only (continuity); SB43 out of scope (planks).
- 2026-11-17: Platform prestress checks (ADR-072): transfer, debonding (TfNSW), development length; tests 13/13, standards 30/30. Finding: B12452 transfer compression u 1.09; SB42 transfer basis differs from the report (owner query).
- 2026-11-17: Studio is now a 3D frame (ADR-071): horizontal loads, bearings as 3D springs, piles with soil springs, frame modes, response spectrum earthquake. Studio tests 47/47 + 12/12; rigid-support regression 4.6e-11. Limit: 12 modes capture 73–78 % of the mass. Clause capture prompt: `docs/STANDARDS_CLAUSE_CAPTURE_PROMPT.md`.
- 2026-11-16: Studio parity pass (ADR-069: Properties, Boundary conditions, all loads listed, point-of-interest SLS and ULS diagrams) and Earthquake & modes page (ADR-070). Studio tests 28/28.
- 2026-11-16: Studio Tier 3 done (ADR-068): stages / hog / temperature and bearing pages, vertical wind, girder bars, per-girder strands. Studio tests 22/22.
- 2026-11-16: App Tier 2 items 5–8 done (ADR-067): Loads, Moving loads, Needs review tabs; Materials / Member properties; per-girder design. Tests: test_server 31/31, test_girder_edit 11/11, test_traffic 23/23, schema 48/48.
- 2026-11-16: Studio Moving loads page (ADR-066).
- Backlog added 2026-11-13: P9.6 Loads tab in the app (full case list with on/off, read-only combination matrix); details in `NEXT_SESSION.md`.
- Speed fix in `traffic.py` (single-response lines and a per-lane memo in `governing_state`): the SB01 actions step went from more than 2 h to about 10 min.
- Tests:
  - `test_b12452_chain` 16/16.
  - `test_concurrent` 17/17.
  - Studio engines 9/9.


**2026-11-09 (later):** Bridge Studio gained the crack-control class (AS 5100.5 Cl 8.6.2.1 u/a/b, unverified values), the staged cracked-section Δσp, a girder station table and an anonymised Validation page (ADR-063). Studio tests: engines 8/8, core 12/12; browser check all 11 tabs draw. Republished to artifact LPiMgACdEH2Wk3nuZXhkHA.

**2026-11-09:** new owner drawing set (SGWS1-JHSW-2000, four bridges) and report RPT-410001 D. The owner chose SB42 (B12461) first.
- Stage 1 survey: `projects/B12461/extraction/SURVEY.md`.
- Stages 2–4 done the same day (ADR-062): one description per span, `projects/B12461-S1` / `-S2`. Both spans run through the chain.
- `projects/B12461/model/COMPARISON_REPORT.md`, girder 42-S1-05:

  | Item | Difference from the report |
  |---|---|
  | M* | −1.3 % |
  | φMu | −19.4 % (recurring, SB01 −16 %) |
  | SLS soffit | 7.6 vs 3.15 MPa |
  | V* | +31 % (definition differs) |

- Piles:
  - Abutments: −20 to −35 % (0201 values cover the whole abutment).
  - Pier: +47 % (sum of span envelopes; upper bound).
- Shared-code fixes: no earth pressure at piers, and surcharge cases per abutment (`combinations.py`, `mct.py`, `export_mct.py`).
- Tests:
  - `test_b12461_values.py` 4/4.
  - `test_horizontal` 22/22, `test_combinations` 35/35.
  - `test_mct` 21/22: the known dashboard-parser failure, unchanged from before.
- φMu / SLS investigation (`projects/B12461/model/PHIMU_SLS_NOTE.md`): the platform φMu agrees with an independent hand check (`tools/phimu_hand_check.py`) within 2–4 %.
  - The report's 15,726 equals the nominal Mu: query to the owner whether table 4-29 is Mu or φMu. With φ = 0.8 the utilisation would be about 1.2.
  - SLS: the report's combination and its 3.16 MPa limit are not stated (query).
  - The haunch is a 0 mm placeholder on SB01 and SB42.
- Haunch (2026-11-09): SB42 haunch is now Calculated from levels (26–111 mm; section 85 mm for span 1).
  - Re-run on 42-S1-05: M* 16,354 (+8.4 %), because haunch concrete is SDL at 2.0 under ADR-054. φMu 13,484 (−14 %); the hand check gives 13,158.
- Next: the same haunch method for SB01 (B12452), then the owner queries.

**2026-11-08 (ADR-061):** Bridge Studio built and published as a private claude.ai artifact.
- What it is: an interactive Super-T analysis and design application on four generic case studies, in `studio/`. The existing apps are unchanged.
- What it covers: 8 pages plus the AI assistant and optimisation, the dependency/stale system, the three.js model, and PDF/Excel/HTML exports.
- Tests: engine tests 5/5 and core tests 12/12. The browser check passed on all tabs and all four cases, with exports working.
- Case 02 (24 m end spans) and Case 03 report NG checks. This is real output from the illustrative strand pattern, and it is left visible.
- Next: the owner to try the AI features in claude.ai, then live reading test (P9.1).

**2026-11-07 (ADR-060):** SB01 (B12452) runs end to end on the unchanged chain from its drawings (generic D-1 proposals). Girder M* −6.5 % ULS / −7.4 % SLS against the report, V* +1.8 %, pile N within −15…+10 %; see projects/B12452/model/COMPARISON_REPORT.md. Influence-line cache bounded (actions step peak memory). Next: live reading test with the owner key (P9.1, needs the key); aggregate size / shear inputs for SB01 (shear not checked).

**2026-11-06 (P9.4, ADR-059):** in the app, for any bridge: hog (camber) curves per girder, an Excel workbook (bridge data with tags + Needs Review, girder checks, hog, bearings, piles) and a Word summary report from every run (chain step `exports`). P9.1–P9.3 (reader, D-1 proposals, Girder editor) done. Next: live reading test with the owner key (P9.1); SB01 (B12452) values. Open owner decision: P7.9 hosting.

**2026-11-06 (ADR-058):** upload → read → proposed inputs → full chain works without a bridge script (SB02 proof); Girder editor tab. **(ADR-057):** owner approved the Claude API for drawings (P7.2 closed); "Read drawings" in the app with deterministic checks. **2026-11-05 (ADR-056):** divided decks (carriageway rows) for SB01; SB01 survey done. **(ADR-055):** barrier line load from the drawn section (SB02 11.47 kN/m); HLP + 0.5 M1600 in free lanes with accompanying lane factors (B12626 on, SB02 off). **(ADR-054):** haunch concrete as permanent SDL along each girder (owner rule); SB02 adds 0.18 kN/m per girder (crest curve cancels most of the precamber).

**2026-11-04 (P8, ADR-052):** third example B12453 (SB02) runs end to end; benchmark against the design report in `projects/B12453/model/COMPARISON_REPORT.md`. HLP400 added (ADR-053, transcribed from AS 5100.7-2004 App A, MIDAS agrees); SB02 SLS now within 5 % (girder M) and 4 % (pile N); ULS girder M −12 %.


**Resume point:** `NEXT_SESSION.md`. **Visual overview:** `status/index.html` (generated; rebuild with `python3 status/build_status.py`).

**Stage:** P4 on branch `p4-verification`. P0.2 → P3c + P4.1–P4.5 (stages 1–7), P4.4 MIDAS compare, P5.1–P5.5 all done. **2026-10-26: owner instruction (ADR-040) — BR13A is for development; D-34…D-46 accepted; no proposed decisions remain.** P4-6 (girder_J_factor torsion, ADR-041), P4-7 (solid-end shear, ADR-039), P4-8 (moment releases at rigid-arm ends, ADR-042), P4-9 (viewer/dashboard refresh + repeatable build_viewer.py) done. **2026-10-28: full generality suite run; 2 regressions found and fixed** (girder_J_factor record had replace_with inside source (invalid); missing decision D-47). After fix: format_0_2 48/48 PASS, takeoff import 10/10 PASS. All other asserting tests at baseline counts. D-47 added to decisions JSONL. **Next:** P6 (second bridge, owner PDFs — blocked on owner), re-import of BR13A.integrated.mct (blocked on owner). Fitments (D-45 Assumed) also blocked. The BR13A .mct awaits engineer import test. P0 → P3a await owner review (non-blocking, ADR-018).

## Branches

| Branch | Commit | Content | State |
|---|---|---|---|
| `main` | 8a60b74 | Step A (sources, build, tests) + B1 (format) | protected by rule: merge only after review |
| `step-b1-format` | 8a60b74 | same as main | merged |
| `step-b2-br13a` | 42dcec7 | B2 BR13A description, v45 one Super-T definition, review brief | **awaiting review / merge** |
| `docs/p0-architecture` | 7d00263 | P0 docs: architecture, principles, verification, decisions, status | awaiting review |
| `p0.1-baseline` | 0d36579 | P0.1 baseline snapshot + tools + tests; decisions ADR-008…015; specs for format 0.2, standards data, P1 | awaiting review (see `MERGE_REVIEW.md`) |
| `p0.2-format` | f1fdc7a | P0.2 format 0.2: c14n + hash, 0.2 schema, rules, migration, BR13A 0.2, example, 47 tests | awaiting review |
| `p0.3-standards` | ff93af7 | P0.3 standards framework: 63 entries (unverified), accessor, review register, 28 tests | awaiting review |
| `p1-geometry` | 5e91a8f | P1 geometry engine (Python), 36 tests, BR13A geometry (provisional, D-34) | awaiting review |
| `p2-sections` | e476e99 | P2 sections (Python), product library, 24 tests, BR13A section table (provisional, D-35/D-36); test records | awaiting review |
| `p4-verification` | see `git log` (from `p3-model` @ c378d73) | P4 plan; P4.1 concurrent traffic actions; P4.2 concurrent combinations | working branch |
| `p3-model` | c378d73 (from e476e99) | P3a solver + superstructure builder; P3b integrated model, SDL, .mct, modes; P3c load cases and AS 5100.2 combinations; BR13A comparisons with the frozen model (provisional, D-34…D-41) | awaiting review |

## What works today (BR13A)

- An offline dashboard (v45, about 3.5 MB HTML, reproducible build) runs the complete chain in the browser:
  - takeoff → grillage → integrated substructure → stages → traffic → loads (earth pressure, braking, centrifugal, temperature, gradient, shrinkage / creep, wind, earthquake RSA) → AS 5100.2 combinations → bearing / pile / headstock actions → Super-T AS 5100.5 checks → Hog → Word / Excel / MIDAS exports.
- BR13A is described in the bridge format:
  - 928 tagged values. Catalogue values: Assumed 177, Calculated 92, Direct 70, Standard-verify 62, Model 50, Input-user 24, Missing 10, Confirmed 4.
  - 33 decisions: 32 accepted, 1 superseded.

## Known issues and gaps (ids used in the roadmap)

| Id | Issue | Layer |
|---|---|---|
| B-1 | The dashboard does not read or write the bridge description; it reads its own embedded data | B / H |
| B-2 | Revision / hash (P0.2) and run records with stale marking (P5.1) exist; no "significance" values recorded yet | B |
| C-1 | No geometry engine on the description; geometry is spread across dashboard JavaScript | C |
| C-2 | The mesh puts girders on offset curves, not straight chords (up to 265 mm at BR13A midspan) | C / E |
| D-1 | Strands and bars are placeholders (TfNSW T4 standard layout); BR13A strand drawings are not in the set | D |
| D-2 | Flared flange widths are not applied to model stiffness or design | D / E |
| E-1 | Design engine: dn / kuo 8 % off the reference spreadsheet (recorded in the dashboard's dgBench; compiled add-in), Mu agrees 0.13 %; SLS, decompression, Ms,allow, 1.2 Mcr and minimum steel agree; dv and the shear chain differ by method (P4.5 §7). **Owner: the reference spreadsheet itself to confirm; shear / torsion method to verify** | F / data |
| E-2 | No model builder: a frozen BR13A MIDAS .mct is patched; members are found by BR13A names and file order | E |
| F-1 | Approximations: separate traffic M/V/T envelopes; unsigned earthquake; pile √(Ml²+Mt²); pedestrian 0; stage roll restraint (ARCHITECTURE §4) | F |
| F-2 | Standards values are constants in the JS code. They are now inventoried in `standards/` (75 entries incl. traffic and combination constants, unverified), but the dashboard does not read them from there; traffic / DLA / crack-control constants are not inventoried yet | F |
| F-3 | Node-line / section-offset level question (MEMBER_PROPERTIES_METHOD §12) unresolved | E |
| G-1 | Tests print instead of asserting; no regression snapshot; no independent MIDAS model of the integrated structure | G |
| A-1 | Extraction (agent spec, Excel takeoff) is not connected to the bridge description | A |
| H-1 | Decision review page + acceptance tool exist (P5.4, generated HTML + CLI); no interactive UI | H |
| R-1 | 177 Assumed values in BR13A need engineer decisions or data | data |
| X-1 | `schema/__pycache__` was committed (removed in 7d00263) | repo |
| H-2 | Plots drawn with NaN / Infinity coordinates: 88 SVG console errors per baseline run (baseline check `chk.no_svg_nan` fails) | H |
| D-35/36 | BR13A Super-T shape rows (incl. ttf 90) and haunch (Assumed 0) only proposed; sections provisional | data |
| D-34 | BR13A support-line bearing (44.029166°) only proposed; geometry provisional until the engineer accepts it | data |
| F-4 | Dashboard model bearing nodes up to 26 mm off the straight support line; not collinear | E |
| F-5 | BR13A abutment-drawing bearing positions (DRG 202100 / 202101) differ from the GA girder setout by 50–530 mm along the line of bearings; model uses the GA (P1) positions. **Engineer to resolve** | data / C |
| F-6 | RESOLVED 2026-10-26 (D-44): the 100–127 mm was from the top of the bearing (RL X), not the seat, to the soffit | data |
| H-3 | Dashboard modal / earthquake RSA mass weights every member, including the deck strips and dummies already inside the composite girders: +836 kN (+9.8 % mass), periods up to ~9 % long. Dashboard engine not changed (needs a baseline re-run) | H / F |
| H-4 | Dashboard traffic default lane layout packs the lanes at the left kerb and never sweeps: G4 max M ×1.33, G3 ×1.09, bearings A-G4 ×3.15, B-G4 ×2.49, A-G3 ×1.66 understated in its default results. **Engineer decision on the dashboard / any results already used** | H / F |
| H-5 | Dashboard traffic load distribution: off-line bearing nodes become one-node 'lines' that collect all load at their offset: inner-bearing traffic reactions overstated (up to +44 %), girder moments understated (1–6 %) | H / F |
| M-1 | BR13A SDL bearing split at abutment A: P3b vs frozen −11 … +25 %; the load distribution alone agrees within 8 %, so the difference is in the models. Check in the independent MIDAS model (P4) | E |
| M-2 | BR13A horizontal modes: P3b 8 % (longitudinal) / 5 % (transverse) shorter than frozen; vertical +0.6 %. Suspected bearing-link idealisation, unconfirmed | E |
| X-2 | MIDAS .mct: ELASTICLINK / SPRING syntax unverified; nodal loads not written (no *CONLOAD syntax). Needs an engineer import test and one native export with a nodal load, a spring and a link | E / interop |
| X-3 | MIDAS .mct drawing: FIXED 2026-10-28 from the engineer's native BR13B .mct — piles DBUSER SR (Ø1.05); deck strips DBUSER SB + *SECT-SCALE IXX_SF (keeps J = b·d³/6); composite girders *SECT-PSCVALUE COMPOSITE-GEN (girder + deck polygons, sum-of-parts = solver values). Only rigid arms / dummies remain VALUE (lines). Open: does MIDAS keep the written composite stiffness or recalculate from the polygons (polygon = nearest station, A within ±0.8 %); composite self weight. Dashboard parser (frozen base v15) does not read SR / SECT-SCALE. Generated file not yet import-tested | interop |
| X-4 | Deck-top reference (Option B, D-48 / ADR-043, owner 2026-10-28): nodes at the deck top, slab / cross-girder / girder offsets in solver and .mct (CT). Cross-girder top flush with deck is Assumed. Girder axial force from the eccentricity is not used by the design checks yet. MIDAS use of section offsets in analysis to confirm on import | E / interop |
| X-5 | MIDAS export VERIFIED by two owner runs (2026-10-28): current file (no releases, deck-top reference, 18 static cases incl. SW) matches the platform solver at every node (≤ 0.006 mm) and element (≤ ~1 %) in every case — `projects/BR13A/model/midas_run_2026-10-28b/`, `tests/model/test_midas_run.py`. Since then exported (2026-10-28, not yet MIDAS-run): TUp/TUm/SCR (*ELTEMPER), TGP/TGN (*BSTEMPER band — the one MIDAS-integration assumption), 133 AS 5100.2 combination rows + envelopes (*LOADCOMB). Earthquake also exported (EQ_L / EQ_T spectrum cases, platform Sa(T), 16 rows). FINDING: the native BR13B MIDAS 'AS 5100.2(2017) Be' spectrum equals the platform's AS1170.4 Ae row (Ch(0) 0.8, plateau 2.35), not its Be row (1.0, 2.94) — owner to confirm the standards value. Not yet exported: traffic (moving load) and the rows that contain it | interop |
| P6 | Second bridge B12626 (ADR-047, `P6_SECOND_BRIDGE.md`): the chain runs unchanged to the .mct on PROPOSED development inputs (D-1); generality gaps fixed G-2 (filled steel tube piles), G-4 (pile / bearing id collision on the sill), G-5..G-10; open G-1 (one flange setback per bridge), G-3 (crowned sill modelled straight, 173 mm); owner queries on flange overlap, sill depth, RL 9.493 | E / data |
| H-11 | B12626 hog vs drawing 109201: transfer +18 %, growth to 90 days about 3x the designer's (platform 106 mm vs 60 mm); wet-deck deflection +6 %. Creep model / age at loading for steam-cured girders to review before hog or SLS losses are used (`P6_SECOND_BRIDGE.md` §4a) | F |
| H-12 | DECIDED 2026-11-02 (ADR-048: barriers with accurately known weight SDLs 1.4, else SDLp 2.0). Was: B12626 edge girders ULS M*/phiMu 1.04 and shear u 1.01 on provisional inputs (IFC design should be <= 1): the whole SDL case takes SDLp 2.0, barriers included; AS 5100.2 'special case' 1.4 would give about 1.00 (estimate). Engineer: split barriers / surfacing and choose the factor (BR13A too) | F |
| P7.1 | Web app stage 1 DONE 2026-11-02 (ADR-049, `app/README.md`): `python3 app/server.py` → http://localhost:8600 — upload drawings, page viewer linked to the description's drawing numbers, every value with its tag / sheet / derivation / Needs-review filter, 3D integrated model (SW / SDL deformed), analysis (bearings, piles, girders, sills), girder design heat maps, run log and downloads. Chain steps are the existing tools. P7.3 (ADR-050): accept / reject decisions and enter engineer values in the app. P7.4–P7.7 (ADR-051, docs/P7_PLAN.md): start_app.bat / .sh, modes + mode shapes, Sections tab, calculation report per run, Verification tab. Not yet: automatic extraction of uploaded PDFs (owner: AI service / confidentiality), users / hosting (owner: local or server) | app |
| X-6 | Earthquake mass = MIDAS idealisation (ADR-046, owner 2026-10-28): member weight lumped at end nodes + SDL, X Y Z; platform RSA reproduces MIDAS run g to 0.0-0.9 %. Earthquake combined actions / pile design actions computed before this change are superseded | E |
| M-3 | BR13A temperature / shrinkage restraint forces at the fixed abutment depend strongly on the bearing idealisation (P3b vs frozen: H −30 %, vertical couples +35 … +80 %). The fixed-abutment sill moment in the combinations is restraint-dominated: P3c 2153 vs dashboard 4254 kN·m. Check in MIDAS (P4) and with the restraint-block detail | E |
| H-6 | Dashboard wind lever arms measured from the deck top while its nodes are at the girder top (0.2 m low) | H (minor) |
| H-7 | Dashboard vertical-wind distribution measured from the deck centre, ignores line lengths: total ±0.9 % | H (minor) |
| M-4 | BR13A combined minimum bearing force at A-G4 on the P3b model: ULS −162 kN (uplift), SLS −37 kN (dashboard +64 / +265). Largest relief: shrinkage / creep (Assumed 300e-6) through the fixed-abutment restraint (M-3). **Engineer to check** (MIDAS, bearing / restraint detail) | E / F |
| P4-6 | BR13A shear / torsion (P4.5 stage 8, assumed fitments D-45): u up to 2.8, governed by concurrent girder torsion −1.0 … −1.7 MN·m from the grillage (full torsion stiffness of the closed Super-T, 34.5° skew). **Engineer: torsion stiffness / torsion design approach** before the shear results are used | F |
| P5-4 | RESOLVED 2026-10-26 (D-44): bearing RL 'X' recorded as top of bearing; seat = top − 75 mm (Assumed); top of bearing sits 100–127 mm below the girder soffit (plate + epoxy block), which also explains F-6 | data |
| P5-5 | RESOLVED 2026-10-26: site class Be (D-43 accepted). µ 1.0 / 1.5 and BEDC-4 are printed but have no field yet | data |
| P5-1 / P5-2 / P5-3 | Grades added (D-44). Kept for development: headstock depth 1520 (abutment detail sheet; GA section says 1500) and pile toe B 109.984 (pile table; GA elevation 109.987) | data |
| P4-5 | Staged SLS (P4.5 §9, ADR-035): Mnc = simple-span girder self weight + wet deck (no staged-construction analysis; diaphragm weight on the girder alone not included); gradient primary strains (governing row's factors) and deck differential shrinkage applied (stage 7). BR13A (indicative): uncracked at SLS (soffit ≤ +1.03 MPa), Ms*/Mal ≤ 0.62, Muo ≥ 1.2 Mcr, M*/φMu ≤ 0.81 | F |
| P4-4 / H-10 | Losses: composite drying perimeter ueC counts half the trough interior (the dashboard's rule, kept as an interpretation) | F (minor) |
| P4-3 | BR13A `age_deck_cast` 60 d read as an age (deck poured 53 d after transfer); the dashboard uses 60 d after transfer. **Owner: which does the programme mean?** | data |
| P4-2 | BR13A station design: fpb from Table 3.3.1 (MBL / area 1786 MPa) and effective prestress from the losses port (D-42 Assumed inputs) now exist; still missing: fitments and deck bars (shear / torsion refused); strands / bars are Assumed placeholders (D-1) | data / F |
| P4-1 | BR13A pile moment extremes (ULS) are all earthquake-governed; P4.3 gives concurrent pile actions (CQC most probable) and the response-ellipse resultant (0.85–0.87 of the earlier √ approximation): **method (ADR-031) for the engineer to confirm**. Bearing A-G4 at its uplift minimum carries concurrent tr −1124 / lon +1145 kN | F |
| H-9 | Dashboard shear / torsion: a section without a closed torsion cell (Ao = 0) gives NaN utilisations when T = 0 (0 / 0). Not relevant to Super-T; the port returns finite values | H (minor) |
| H-8 | Dashboard combinations keep the pedestrian action selected with no load case (BR13A pedestrian Missing-Flagged): 1142 terms silently zero. The platform lists unanalysed actions instead | H (minor) |
| D-39…41 | BR13A sill setout, elastomer layer 12 mm (Assumed), bearing seat RLs — proposed; integrated model provisional | data |
| D-3 | Design end region: max uB 1.171 and uL 3.966 at x = 0.75 m; no solid-end zones defined in the design section (`zones` empty). Indicative (placeholder strands); **engineer review needed** | D / F |

## Baseline (P0.1)

- `baseline/BR13A/`: the reference snapshot (953 indicative quantities, 15 consistency checks: 14 PASS, 1 FAIL H-2), a readable summary, the test-run record and reproduction commands.
- All quantities are **indicative**. None is a verified reference result yet.
- Latest full test run: `baseline/BR13A/test_run.md` (commit `2811b27`). Live baseline test: `baseline/BR13A/live_run.txt` (11/11 PASS). Audit: `P0.1_AUDIT_REPORT.md`.

## P0.2 (format 0.2), done 2026-10-24

- **Tests:**
  - `tests/schema/test_format_0_2.py`: 47 / 47 PASS. Every rejection test asserts its own rule code.
  - Existing tests unchanged: schema 17 / 17, baseline 8 / 8.
- **BR13A:** `BR13A.bridge.0.2.json`; all 928 values, units, tags and statuses unchanged; 4 originals rebuilt (D-6).
- **Flagged for the engineer** (`BR13A.bridge.0.2.migration.md`):
  - the original unit of the D-6 value 34950 was not recorded (probably mm);
  - D-8's earlier section is not assigned to a single field;
  - no significance levels have been set.

## P0.3 (standards-data framework), done 2026-10-24

- `standards/`: 63 inventoried entries, **all `code-extracted-unverified`**, 27 flagged for specialist review (`standards/REVIEW_REGISTER.md`).
- `tests/standards/test_standards.py`: 28 / 28 PASS. The inventory equals the code, checked by independent Node evaluation of the code literals.
- **Limitation:** the JavaScript dashboard still uses its own constants. Python engines must use `Standards.get()`.

## P1 (geometry engine), done 2026-10-24

- `pdf2bim/geometry/` (Python): `tests/geometry/test_geometry.py` 36 / 36 PASS. The 4 closed-form validation cases are within 1 mm.
- **BR13A** (`projects/BR13A/geometry/BR13A.geometry.md`):
  - misclosure ≤ 2.2 mm;
  - base point 0.3 mm;
  - deck widths equal the dashboard to 2 mm.
- **BR13A geometry is PROVISIONAL:** it uses the proposed support bearing **D-34** (engineer acceptance needed).
- **Findings:**
  - the skew is chord-referenced;
  - F-4: dashboard bearing nodes are up to 26 mm off the support line;
  - the baseline's "chord_length" is a mesh path length.

  Details in `P1_GEOMETRY_METHOD.md` §3.

## P2 (sections), done 2026-10-24

- `pdf2bim/sections/`: `tests/sections/test_sections.py` 24 / 24 PASS. 30 published Super-T rows within 0.47 %; exact torsion benchmarks met.
- **BR13A** (`projects/BR13A/sections/BR13A.sections.md`):
  - the one definition equals the dashboard exactly;
  - the G2 / G3 composite equals the frozen model within 0.1 %;
  - the edge-girder flare now enters the sections (G4 area +8 % at midspan).
- **PROVISIONAL:** uses D-34, D-35 and D-36 (proposed).
- **Found and fixed:** the B2 importer had skipped the Super-T detail rows, including ttf 90 mm.

## Tests (latest full run)

- Commit `5e91a8f`: 23 scripts; 136 / 136 assertions PASS; 18 print-only scripts ran.
- Live baseline 11 / 11.
- Re-run on `5ab04c7` (p2-sections): 24 scripts, 161 / 161 assertions PASS (incl. sections 24, format 48).

## P3a (model + solver), done 2026-10-24

- **Python solver:** equals the dashboard solver on the integrated BR13A model to 7e-10 (V5).
- **Superstructure builder** (model 2 on straight chords): BR13A gives 275 nodes and 514 members. Against the frozen superstructure: weight −1.2 %, midspan deflection ≤ 2 %, bearing reactions ±11 % (explained, `P3_MODEL_METHOD.md` §3).
- **New proposed inputs:**
  - D-37: cross girder 800 × 1065 (engineer query answer);
  - D-38: 2.0 m solid end zones (interpretation pending, Task B-1).

## P3b stage 1–2 (integrated model), done 2026-10-24

- `pdf2bim/model/substructure.py` + `bearings.py`: sill beams on their setout, piles split at rock / ground / layer levels, rock and fill springs, elastomeric bearing links from the Direct seat RLs to the girder soffit.
- **Solver:** now refuses numerically singular systems (a mechanism had been solved silently: 814 m displacement).
- **BR13A vs the frozen integrated model:**
  - weight −0.6 %;
  - bearing Rz within 5.6 %;
  - pile toe Rz within 2.4 %;
  - midspan within 0.3 mm;
  - pile-head stiffness vs Hetényi +1.1 %.

  See `P3_MODEL_METHOD.md` §5.
- **PROVISIONAL:** D-34…D-41. **Findings F-5, F-6** for the engineer.

## P3b stages 3–5 (SDL, .mct, modes), done 2026-10-24

- **SDL** (`pdf2bim/model/loads.py`): exact clipping at the skewed ends; barycentric distribution.
  - BR13A total 897.2 kN vs the dashboard 894.5 kN (+0.3 %).
  - Distribution alone within 8 % per bearing.
- **MIDAS .mct** (`pdf2bim/model/mct.py`): `projects/BR13A/model/BR13A.integrated.mct` + import checklist.
  - Round trip and the dashboard parser both agree.
  - **No MIDAS import yet.**
- **Modes** (`Model.modes`): dashboard AN.modal reproduced to 4.5e-8.
  - BR13A P3b vs frozen: vertical +0.6 %, horizontal −5 … −8 % (M-2).
- **Findings:** H-3, M-1, M-2, X-2 (table above). Details in `P3_MODEL_METHOD.md` §6.

## P3c stage 1 (traffic), done 2026-10-24

- `pdf2bim/model/traffic.py`: influence surfaces; lanes swept; vehicle with variable gap, both directions and lateral shift; patterned UDL; lane factors.
- **Engine reproduces the dashboard to 0.01 %** with its distribution rule.
- **BR13A, M1600 (characteristic, PROVISIONAL):** max girder M G1 3383, G2 3282, G3 3274, G4 3825 kN·m.
- **Findings H-4, H-5** (table above). Details in `P3_MODEL_METHOD.md` §7 and `projects/BR13A/model/BR13A.traffic_vs_frozen.md`.

## P3c stages 2–5 (thermal, horizontal, wind, earthquake), done 2026-10-25

- Modules `thermal.py`, `horizontal.py`, `wind.py`, `earthquake.py`. Each reproduces the dashboard on the dashboard's own model (thermal 3e-7 kN, earthquake 3e-6, load totals equal), with documented corrections (H-3, H-6, H-7, retained height).
- Details in `P3_MODEL_METHOD.md` §8 and `projects/BR13A/model/BR13A.*_vs_frozen.md`.

## Tests (latest full run)

- 2026-10-26, tree = `fd8c85a` (branch `p4-verification`): 53 scripts; **586 / 586 assertions PASS** (35 asserting scripts); 18 print-only scripts ran (`baseline/BR13A/test_run.md`). `test_mct.py` rerun on `0147d4b` (spring fix): 16 / 16.
- Earlier: commit `cdfe3db`: 42 scripts; **474 / 474 assertions PASS**; 18 print-only scripts ran (`baseline/BR13A/test_run.md`).
- Previous: `ea37a13`, 460 / 460.
- The run on `37e7f04` had 1 FAIL: the generality guard found "BR13A" in the .mct writer docstring. Fixed in `009ce60` and re-run.

## Next task

**2026-11-02:** P7.2 — extraction from uploaded PDFs inside the app (needs the owner's choice of AI service / where drawings may be sent), then value editing and decision acceptance in the app. H-11 stays open (owner).

Older:
**P4.5 stage 5 — effective prestress** (`docs/P4_PLAN.md`): port the dashboard's Hog time analysis (transfer, elastic shortening, creep, shrinkage, relaxation; stages to the deck cast) so stations get the effective prestrain; inventory its constants as unverified standards entries; then design actions per station from the schedule and the checks. Branch `p4-verification`. P4.4 needs the owner.
