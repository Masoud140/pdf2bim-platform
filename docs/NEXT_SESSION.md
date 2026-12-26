# Next session — resume here

**Last updated:** 2026-12-26, after the queries were closed. Branch `p4-verification` head is **the commit that
carries these notes**; its predecessors today are `cafecd9` (the query letter), `39e67bb` (notes), `eb74928`
(T10 + T11, ADR-108/109) and `a467314` (morning notes). `main` untouched at `dfbcb30`. Tree clean, remote agrees.
Check the head with `git log -1`, not from this line.

**READ THIS FIRST — the queries are closed, the engineering is not (ADR-110).** The owner had no access to the
designer and asked for the questions to be closed for this bridge set. They were closed **unanswered**, each on
the reading the platform already carried, and **nothing was adopted**. Two of those closures are checks that **do
not pass**: SB41 EB 41A-S3-04 transfer compression **u = 1.07 (FAILS)** and SB42 42-S1-05 SLS soffit tension
**7.13 against 3.16 MPa (unexplained)**. **No test failure corresponds to either** — the suite is 721 PASS / 1 FAIL
and is irrelevant to them. Do not let a green suite be read as a verified bridge, and do not reopen a closed query
by quietly adopting a value: the letter that asks them properly is
`docs/QUERY_LETTER_2026-12-26.md`, ready to send, and every one reopens the moment he answers. Standing
limitations: `docs/VERIFICATION_STRATEGY.md` §7.

*(Wording fixed deliberately: naming a hash here is what produced the same "notes record the previous commit"
correction on 19, 20, 23 and 24 Dec — the notes are always written before the commit that carries them, so the
hash cannot be known when they are written. Check the head with `git log -1`, not from this line.)*

**T10 and T11 are DONE and the six designer queries are CLOSED, so the whole of the owner's queue is cleared
except two things only he can supply.** Nothing on our side is blocked on the designer any more; what blocks us
now is **gate 1** (the licensed AS 5100 folder — no compliance claim is possible without it) and **the next-stage
decision** below.

**THE NEXT-STAGE DECISION IS THE LIVE QUESTION, and it is not ours.** The owner said it is time to move to the
next stage. Two readings, and they lead different ways:

- **P8.3, the forward design engine** — the roadmap's next number, but **its acceptance test is now broken.** It
  reads *the engineers' own design must land inside the feasible set on each Super-T bridge*, and after ADR-110
  the engineers' own girders **fail** a platform check on SB41 EB and exceed at SLS on SB42. A P8.3 run on this
  set would either declare the built bridges infeasible or be relaxed until it accepts them, and relaxing a check
  to make a benchmark pass is the one thing the design engine must never do. **P8.3's acceptance test has to be
  restated first, and that is an owner decision.** Gate 1 also blocks any compliance claim it would make.
- **P9.0 + P9.1, the harness and the Checker** — the proposed departure in §3 of
  `docs/P9_AGENT_IMPLEMENTATION_PLAN.md`. Its gate is already open, it needs no clause and no drawing, it cannot
  write to a description or produce a design, and its acceptance test is that it independently rediscovers the
  barrier-factor bug we actually had. **After ADR-110 this is the stronger candidate**, because an independent
  re-check of a set that now carries two failing checks and a +2 % capacity overstatement is worth more than a new
  engine built on it.

Do not start either without the owner's word on which. Both were put to him 2026-12-26.

**What this changes about the picture, and it is the thing to carry forward.** T10 did not find a cause for
SB01's −25.0 %; it found that **the question was pointed the wrong way**. On SB01 and SB02 — the two bridges
with nothing above the sill — **every ULS row agrees with drawing 0201 table 1 within 4.2 to 5.5 %** and the whole
apparent under-read sits in the SLS rows. Table 1's ULS value is **4,210 kN at BOTH SB01 abutments** while its
SLS values differ by **700 kN**; the platform's own ratio is 1.530 and 1.529 and its permanent load path at the
two is symmetric to 0.4 %. And both descriptions already carried a **second benchmark** in a note — report table
5-5, SLS 3,573 / 3,515 / 3,281 — against which the platform under-reads by a consistent **25 to 29 % at all four
abutments**, the drawing agreeing with the report at SB01 A1 and disagreeing at the other three by 12 to 21 %.
**So the SLS benchmark is the disputed quantity, and which of the two sources governs is Q6, the designer's to
settle.** If table 5-5 governs, the gap is real, uniform and still ours — that reading has to carry equal weight
and the notes must not be read as though T10 closed anything.

**It also corroborated ADR-107 on evidence that was not an input to it:** the six abutments with an unmodelled
stack read **−13.6 to −38.3 % at ULS**, SB01 and SB02 read **−4.2 to −5.5 %**. Unmodelled structure is permanent
weight and must appear at ULS too — and it appears on exactly the six abutments that have it.

**Left with the owner, now five, and together they are the entire bottleneck:** **T5** (is table 1 per-pile at the
PIER as well — one word; "shared" is excluded at the abutments by measurement), **Q5 / T9** (the abutment sill
length and section, whether the reinforced soil wall carries its own fill, and whether table 1 includes the
abutment above the sill), **Q6 / T12 — NEW 26 Dec** (which SLS value governs at SB01 B1 and both SB02
abutments, the drawing's or report table 5-5's; they differ by 12 to 21 % and this decides whether SB01 has a
residual gap at all), **Q4b / T7** (which table carries the in-service SLS concrete soffit stress — eighth day),
and **T6** (the AS 5100 folder and the SB41 EB transfer f'cp, *coupled* and a pass/fail; plus the fpb 1,695 /
E 205 provenance).

**Next on our side, in order:**
1. ~~**Re-issue the 28 marked pile rows on the head reading**~~ — **DONE 2026-12-25 (ADR-103, `071f4b2`).**
2. ~~**Finish A14**~~ — **DONE 2026-12-25 (ADR-104, `5527822`).** Exhaustive combined bound: no combination of
   the unknowns reaches 60 mm, closest 84.6 mm (+41.0 %). A14 now needs the designer, not us.
3. **P9.0 + P9.1 — the agent harness and the Checker.** Not started, and **now the only thing that could put work
   back on our side**, because it needs the owner's acceptance of §3 of `docs/P9_AGENT_IMPLEMENTATION_PLAN.md`
   rather than any engineering input. If he says yes to nothing else, ask for that.
4. **P8.2 constraint model** — **STAGE 1 DONE 2026-12-25 (ADR-105, `26b0482`).** Still open: the owner's reading
   of which clauses bound which choice (the declarations are ours and open to correction; none is a clause
   value), and substructure bounds, which need the geotechnical report (A13) and AS 5100.3 standards data the
   platform does not hold at all. Gate 1 also blocks any compliance claim the design engine would make.
5. A20's live-model substitution and the +4.9 % M* residual at SB42: needs the HLP factor answer, not a run.
6. **The abutment pile under-read — PARTLY ATTRIBUTED 2026-12-25 (ADR-107, `3f6fea4`).** Still ours to do:
   nothing, until Q5 comes back — the sill length is the one input that turns the bound into a number, and
   whether fill bears on the buried sill decides whether the large term is real at all. **Do not change a
   comparison row on the strength of a conditional load.**
7. ~~**The two flagged SB41 WB SLS rows**~~ — **RESOLVED 2026-12-25 (ADR-106, `baf6a87`).** Removing
   `loads.hlp_positions` reproduces both recorded figures exactly, so they were pre-change runs and never a
   discrepancy. `--drop` is the method, and it is the cheapest way to settle the same question next time.
8. ~~**SB01's own abutment under-read (−25.0 % at A1 SLS)**~~ — **RE-FRAMED 2026-12-26 (ADR-108, `eb74928`).**
   Not a model error we can identify: its ULS rows agree within 4.9 %, the SLS benchmark disagrees with its own
   ULS value, its twin abutment and its own design report. **Still ours to do: nothing until Q6 comes back.** The
   only unmodelled items SB01's description flags at both abutments — `curtain_wall` ("0302 / 0303 sections not
   read") and `backfill` — are Missing — Flagged with no dimensions, so neither can be bounded without drawing
   0302. If table 5-5 governs, the curtain wall is the first thing to dimension.
9. ~~**The full-envelope switch caveat on SB02 and SB41 WB**~~ — **DONE 2026-12-26 (ADR-109, `eb74928`).** Five
   bridges, 16,526 ULS responses evaluated twice each, governing row and response unchanged on every one. The
   caveat every A04 / A20 figure has carried since ADR-089 is discharged across the set. **Do not re-run these:**
   SB41 WB alone is about twenty minutes and the output is committed in `docs/A20_SWITCHES_ENVELOPE.md`.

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

## Today's list (2026-12-25, dashboard `today` v44)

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
