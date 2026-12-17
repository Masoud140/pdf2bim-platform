# Execution plan from 2026-12-17

Where this comes from: the benchmark gap-closure work is nearly exhausted on our side. Of 12 open actions, **2 are
ours to run**, 6 need the designer, 1 needs the geotechnical appendix, and 3 are scope questions already framed
(dashboard `actions`). Waiting on the designer while doing nothing is the waste; starting the agent team is
premature. This file sequences what happens instead, and what gates what.

Plans this sits between: `P8_DESIGN_ENGINE_PLAN.md` (checking a design → producing one) and
`AGENT_TEAM_ARCHITECTURE.md` (P9). It replaces neither; it says what to do first.

---

## 1. Now — no one else needed (mine, in this order)

| # | Work | Output | Days | Why first |
|---|---|---|---|---|
| 1 | **P8.1 design-decision catalogue** | `docs/DESIGN_DECISION_CATALOGUE.md` + `catalogue.json` + a test that every row traces to a description field | 2–3 | Needs no owner input, depends on no unverified check, and is on the critical path to the design engine. It also answers for the first time: what must the platform still be *told* rather than work out |
| 2 | **A14 — B12626 girder hog band** | The age-at-loading and creep-model band beside the drawing's 60 mm, in that project's comparison report | 0.5 | One of the only two gaps still ours. It also feeds P8.2: camber is a constraint the design engine will have to respect |
| 3 | **A05 / A10 — the two scope comparisons** | The report's own critical girder per bridge, compared girder-for-girder; abutment piles summed across both bridges at a shared abutment | 1 | Comparisons, not new engineering. A05 is the leading candidate for the rest of the SB42 / SB41 EB moment difference; A10 is the abutment twin of the pier question already settled |
| 4 | **P8.2 constraint model** | A tested module: what bounds each decision (code clause, product library, project geometry), each labelled unverified until the codes arrive | 5 | The design engine cannot generate candidates without it, and it can be built while the designer's answers are outstanding |

Nothing in 1–4 changes an engineering number or needs a decision from the owner.

## 2. In parallel — the owner's, in priority order (about 1.5 hours in total)

| # | Item | Unblocks | Time |
|---|---|---|---|
| 1 | **Q3** — the SLS combination and the basis of the 3.16 MPa limit | The last large comparison gap, on all five Sydney Gateway bridges. A09 has now shown our loss inputs are *not* the cause, so this is what is left | 30 min |
| 2 | **Drawing 0655** girder reinforcement section | SB02, the last bridge whose capacity still reads −17.9 % | 5 min |
| 3 | **Where the licensed codes are held** | Gate 1. Long lead time, so start it now even though nothing waits on it this week | 10 min |
| 4 | **Q2** — SB42 shear and how curved abutment A is supported | The +40 % shear, the only bridge-specific gap left | 15 min |
| 5 | **A25** — why his SB01 and SB41 EB effective strand stresses differ by ~9 points of loss on identical strand and jacking | His two bridges disagree with each other more than either disagrees with us | 5 min |
| 6 | **A23** — is drawing 0201 table 1's per-pile value shared or worst-pile? | Closes the pier pile gap as a scope difference | 5 min |
| 7 | **D4** — his load factors and live distribution for 42-S1-05 | Finishes the moment-by-case comparison | 5 min |
| 8 | **SB43 inputs** (MCH0 alignment, geotechnical springs, strand query, jacking ratio and ages, design lanes) | The second member type — what proves the platform is not Super-T-only. The long pole; start it early | — |
| 9 | **Authorisation to merge `p4-verification` into `main`** | Nine months of work on one branch is a standing risk of its own | 5 min |

## 3. Gated — not started until their gate opens

| Stage | Gate |
|---|---|
| **P8.3** forward design engine, Super-T first | The checks it uses being settled. Acceptance: the engineers' own design lands inside the feasible set on each of the seven Super-T bridges |
| **P8.4** rule extraction | P8.3 running. Rules enter as Proposed, scored leave-one-out, never replacing a check |
| **P8.5** optimisation | The owner's objective and hard constraints |
| **P9** agent team — **two agents, not seven**: design engineer + independent checker on one bridge | P8.3. A team over an engine whose feasible set cannot be trusted produces confident wrong answers faster than one agent does |

## 4. Deliberately not doing

- **The agent team now.** Not because it is the wrong goal, but because the thing it adds is independent checking,
  and there is nothing yet for a checker to check. Evidence from this session, not theory: the first run of the loss
  sensitivity reported **false zeros for Tav and k4** because it patched the dictionary the input builder returns
  rather than the override the Reader actually reads. A checker agent reading that output would have confirmed "no
  sensitivity" with complete confidence. Every finding that held up today was killed or confirmed by a deterministic
  run, not by reasoning about one — that is the property the team has to preserve, and it is easier to preserve in
  two agents than in seven.
- **Chasing the residual few per cent on capacity.** SB01 +3.9 %, SB42 +7.3 %, SB41 EB +3.8 % are now definition
  questions (his strand property, his deck bars, his depth), not platform work. ADR-088 settled that they are not
  pursued.
- **Studio extras** (N–M diagram, section designer, barrier bolts, more export formats). Features on top of checks
  that are not yet verified; they demonstrate well and move the objective not at all.

## 5. How this is reviewed

Each numbered item in §1 ends with its own entry in `CURRENT_STATUS.md`, the dashboard datasets refreshed, and a
commit on `p4-verification`. If an item turns out to rest on an unverified check, it stops there and says so rather
than producing a number that looks finished.
