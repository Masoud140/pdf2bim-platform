# Design-decision catalogue (P8.1)

Every decision the platform currently **reads** from a bridge description, for each worked example, with the
tag and source it carries. Built by `tools/decision_catalogue.py` from the descriptions alone: no value here
is new, and none is invented — a blank is a blank.

Why it exists: the platform checks a design, and the goal is to produce one (`P8_DESIGN_ENGINE_PLAN.md`).
A decision that is **Direct on every bridge** is one the drawings only *record* — the design engine will have
to make it. A decision that is **never on the drawings** is one the platform must be told whatever it does.
That split is the roll-up below, and it is the first complete answer to "what must the platform still be told
rather than work out".

**Not in this catalogue: SB43 (B12468)**, the prestressed-plank portal roof. Its survey and the radial
code path are complete but the description is not written, because six inputs are still outstanding
(MCH0 alignment, geotechnical springs, the strand query, jacking ratio and ages, design lanes, the
interface shear clause). It is the only non-Super-T bridge in the set, so the catalogue is Super-T-only
until it arrives — a real limit on how far anything learned here generalises.

Bridges in this catalogue: **12** span descriptions across **7** bridges. Decisions tracked: **91**.

## 1. Roll-up — who decides what

| Group | Decision | Tags across the bridges | Reading |
|---|---|---|---|
| Deck | Slab thickness | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Deck | Surfacing thickness | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Deck | Deck edge, left | Direct ×1, Calculated ×11 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Deck | Deck edge, right | Direct ×1, Calculated ×11 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Deck | Carriageway, left | Direct ×6, Calculated ×6 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Deck | Carriageway, right | Direct ×8, Calculated ×4 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Deck | End gap | Direct ×3, Missing-Flagged ×9 | **Sometimes on the drawings** — read on 3, assumed or missing on 9: the engine needs a default AND the flag that says it used one |
| Deck | Barriers | Model ×12 | **A modelling choice, not a drawing value** — the platform's own idealisation, to be declared and defended |
| Girder | Member type | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Girder | Girder lines | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Girder | Girder depth | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Girder | Section / type mark | Standard-verify ×12 | **From the standards data** — unverified until the licensed codes are checked (gate 1) |
| Girder | Top flange width | Calculated ×2, Missing-Flagged ×10 | **Sometimes on the drawings** — read on 2, assumed or missing on 10: the engine needs a default AND the flag that says it used one |
| Girder | Haunch | Calculated ×9, Assumed ×3 | **Sometimes on the drawings** — read on 9, assumed or missing on 3: the engine needs a default AND the flag that says it used one |
| Girder | Flange gap | Direct ×10, Calculated ×2 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Girder | Edge flange setback | Input-user ×1, Assumed ×11 | **Mixed sources** — see the per-bridge rows |
| Girder | Cross girders | Direct ×1, Calculated ×11 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Prestress | Strands in the pattern | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Prestress | Strands debonded | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Prestress | Jacking ratio | Calculated ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Prestress | f'cp at transfer | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Prestress | f'c at 28 days | Direct ×11, Input-user ×1 | **Mixed sources** — see the per-bridge rows |
| Prestress | Age at transfer | Assumed ×12 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Prestress | Age at deck cast | Assumed ×12 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Prestress | Age at erection | Missing-Flagged ×12 | **Never on the drawings in this set** — flagged as missing on every bridge: the platform must be TOLD it, whatever else changes |
| Reinforcement | Girder bar rows | Direct ×2, Model ×3, Assumed ×1, absent ×6 | **Sometimes on the drawings** — read on 2, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Reinforcement | Deck bar rows | Calculated ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Reinforcement | Fitment zones | Calculated ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Materials | Concrete f'c, Super-T girders | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Concrete f'c, deck, headstocks, piles | Direct ×1 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Strand fpb, 15.2 mm | Direct ×1, absent ×1 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Bearings | Bearings | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Bearings | Type | Direct ×12 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Bearings | Plan a | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Bearings | Plan b | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Bearings | Bearing height | Direct ×11, Assumed ×1 | **Sometimes on the drawings** — read on 11, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Bearings | Elastomer thickness | Assumed ×12 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Bearings | Shear modulus | Assumed ×12 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Bearings | Restraint longitudinal | Input-user ×1, Assumed ×11 | **Mixed sources** — see the per-bridge rows |
| Bearings | Restraint transverse | Input-user ×1, Assumed ×11 | **Mixed sources** — see the per-bridge rows |
| Substructure | A headstock width | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | A headstock depth | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | A headstock length | Direct ×4, absent ×3 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | A pile count | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | A pile diameter | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | A pile rl_top | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | A pile rl_toe | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | A pile rl_rock | Direct ×3, Calculated ×3, Assumed ×1 | **Sometimes on the drawings** — read on 6, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Substructure | A soil layers | Assumed ×7 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Substructure | B headstock width | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | B headstock depth | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | B headstock length | Direct ×4, absent ×3 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | B pile count | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | B pile diameter | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | B pile rl_top | Direct ×6, Calculated ×1 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | B pile rl_toe | Direct ×7 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | B pile rl_rock | Direct ×3, Calculated ×3, Assumed ×1 | **Sometimes on the drawings** — read on 6, assumed or missing on 1: the engine needs a default AND the flag that says it used one |
| Substructure | B soil layers | Assumed ×7 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Materials | Concrete f'c, deck | Direct ×11 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Concrete f'c, abutments | Direct ×11 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Concrete f'c, pile infill | Direct ×1 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Concrete f'c, precast barriers | Direct ×1 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Concrete f'c, piles | Direct ×10 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Materials | Strand fpb, 15.7 mm | Direct ×10 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 headstock width | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 headstock depth | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 headstock length | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 pile count | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 pile diameter | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 pile rl_top | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 pile rl_toe | Direct ×6 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P1 pile rl_rock | Calculated ×6 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | P1 soil layers | Assumed ×6 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Substructure | P2 headstock width | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 headstock depth | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 headstock length | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 pile count | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 pile diameter | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 pile rl_top | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 pile rl_toe | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P2 pile rl_rock | Calculated ×2 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | P2 soil layers | Assumed ×2 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |
| Substructure | P3 headstock width | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 headstock depth | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 headstock length | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 pile count | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 pile diameter | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 pile rl_top | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 pile rl_toe | Direct ×2 | **On the drawings everywhere** — the drawings only RECORD it, so the design engine must DECIDE it |
| Substructure | P3 pile rl_rock | Calculated ×2 | **On the drawings or derived from them everywhere** — the design engine must DECIDE it |
| Substructure | P3 soil layers | Assumed ×2 | **Never on the drawings in this set** — assumed on every bridge: the platform must be TOLD it, whatever else changes |

## 2. Per bridge

### BR13A (B12639) — `projects/BR13A/BR13A.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | GA-Rev02 |
| Deck | Surfacing thickness | 75 | mm | Direct | GA-Rev02 |
| Deck | Deck edge, left | -4.3 | m | Direct | GA-Rev02 |
| Deck | Deck edge, right | 4.9 | m | Direct | GA-Rev02 |
| Deck | Carriageway, left | -3.9 | m | Direct | GA-Rev02 |
| Deck | Carriageway, right | 4.5 | m | Direct | GA-Rev02 |
| Deck | End gap | 50 | mm | Direct | GA-Rev02 |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-202304 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | T4 family from the product table; the dimensions that differ |
| Girder | Top flange width | 2,280.4 | mm | Calculated | derived: nominal flange width = girder spacing − flange gap (members  |
| Girder | Haunch | 0 | mm | Assumed |  |
| Girder | Flange gap | 30 | mm | Calculated | derived: girder spacing − nominal flange width (dashboard parameters  |
| Girder | Edge flange setback | 0 | mm | Input-user |  |
| Girder | Cross girders | 2 | count | Direct | DRG-202011 |
| Prestress | Strands in the pattern | 48 | count | Assumed | strand_pattern |
| Prestress | Strands debonded | 0 | count | Assumed | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.75 |  | Assumed |  |
| Prestress | f'cp at transfer | 40 | MPa | Assumed |  |
| Prestress | f'c at 28 days | 50 | MPa | Input-user |  |
| Prestress | Age at transfer | 7 | days | Assumed |  |
| Prestress | Age at deck cast | 60 | days | Assumed |  |
| Prestress | Age at erection |  | days | Missing-Flagged |  |
| Reinforcement | Girder bar rows | 18 | count | Assumed | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Assumed | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Assumed | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck, headstocks, piles | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.2 mm |  | MPa | absent |  |
| Bearings | Bearings | 8 | count | Direct | GA-Rev02 |
| Bearings | Type | elastomeric |  | Direct | GA-Rev02 |
| Bearings | Plan a | 400 | mm | Assumed |  |
| Bearings | Plan b | 500 | mm | Assumed |  |
| Bearings | Bearing height | 75 | mm | Assumed |  |
| Bearings | Elastomer thickness | 60 | mm | Assumed |  |
| Bearings | Shear modulus | 0.69 | MPa | Assumed |  |
| Bearings | Restraint longitudinal | fixed |  | Input-user |  |
| Bearings | Restraint transverse | fixed |  | Input-user |  |
| Substructure | A headstock width | 1700 | mm | Direct |  |
| Substructure | A headstock depth | 1520 | mm | Direct |  |
| Substructure | A headstock length | 10.928 | m | Direct |  |
| Substructure | A pile count | 4 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 1,050 | mm | Direct | DRG-202050 |
| Substructure | A pile rl_top | 126.739 | m | Calculated | derived: sill soffit at the pile position (model) |
| Substructure | A pile rl_toe | 109.77 | m | Direct | DRG-202050 |
| Substructure | A pile rl_rock | 116.27 | m | Direct | DRG-202050 |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 1700 | mm | Direct |  |
| Substructure | B headstock depth | 1520 | mm | Direct |  |
| Substructure | B headstock length | 11.445 | m | Direct |  |
| Substructure | B pile count | 4 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,050 | mm | Direct | DRG-202050 |
| Substructure | B pile rl_top | 125.723 | m | Calculated | derived: sill soffit at the pile position (model) |
| Substructure | B pile rl_toe | 109.984 | m | Direct | DRG-202050 |
| Substructure | B pile rl_rock | 116.484 | m | Direct | DRG-202050 |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### B12626 (B12626) — `projects/B12626/B12626.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-109301 |
| Deck | Surfacing thickness | 80 | mm | Direct | DRG-109011 |
| Deck | Deck edge, left | -9.903 | m | Calculated | derived: -9.9 from MC10 (carriageway_left - 0.400 (109301 section 1:  |
| Deck | Deck edge, right | 13.517 | m | Calculated | derived: 13.52 from MC10 (carriageway_right + 0.400 (109301 section 1 |
| Deck | Carriageway, left | -9.503 | m | Calculated | derived: -9.5 from MC10 (Direct, 109051 elevation) + mean SOP offset  |
| Deck | Carriageway, right | 13.117 | m | Calculated | derived: 13.12 from MC10 (Direct, 109051 elevation) + mean SOP offset |
| Deck | End gap | 50 | mm | Direct | DRG-109011 |
| Deck | Barriers | 3 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 10 | count | Direct | superstructure.members |
| Girder | Girder depth | 1215 | mm | Direct | DRG-109202 |
| Girder | Section / type mark | lib:supert/T3 |  | Standard-verify |  |
| Girder | Top flange width | 2,320 | mm | Calculated | derived: 2 x 1160 (109202-204 plan) |
| Girder | Haunch | 0 | mm | Assumed | girder top to deck soffit not dimensioned on the sheets read |
| Girder | Flange gap | 24 | mm | Calculated | 1160 flanges on 2344 spacing leave 24 mm; across the median  |
| Girder | Edge flange setback | 40 | mm | Assumed | flange tip to deck edge: 36 mm east (SG-01), 43 mm west (SG- |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 48 | count | Direct | DRG-109206 |
| Prestress | Strands debonded | 22 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.728 |  | Calculated | derived: force in each strand after release of the jack 190 kN / mini |
| Prestress | f'cp at transfer | 37 | MPa | Direct | DRG-109201 |
| Prestress | f'c at 28 days | 60 | MPa | Direct | DRG-109201 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 120 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 5 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 60 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Concrete f'c, pile infill | 50 | MPa | Direct |  |
| Materials | Concrete f'c, precast barriers | 50 | MPa | Direct |  |
| Materials | Strand fpb, 15.2 mm | 1,830 | MPa | Direct |  |
| Bearings | Bearings | 20 | count | Direct | DRG-109151 |
| Bearings | Type | elastomeric |  | Direct | DRG-109151 |
| Bearings | Plan a | 380 | mm | Direct | DRG-109152 |
| Bearings | Plan b | 480 | mm | Direct | DRG-109152 |
| Bearings | Bearing height | 115 | mm | Direct | DRG-109152 |
| Bearings | Elastomer thickness | 84 | mm | Assumed | not printed; manufacturer catalogue part AS [50] 070907R (no |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | not printed; manufacturer catalogue part AS [50] 070907R (no |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric; buffer bearing at the curtain wall af |
| Bearings | Restraint transverse | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Substructure | A headstock width | 1,350 | mm | Direct |  |
| Substructure | A headstock depth | 1,575 | mm | Direct |  |
| Substructure | A headstock length | 23.412 | m | Direct |  |
| Substructure | A pile count | 5 | count | Calculated | supports[].piles |
| Substructure | A pile diameter | 932 | mm | Calculated | derived: outside diameter = 900 internal (109035 '∅900 ID') + 2 x 16  |
| Substructure | A pile rl_top | 5.977 | m | Direct | DRG-109031 |
| Substructure | A pile rl_toe | -22.5 | m | Direct | DRG-109031 |
| Substructure | A pile rl_rock | -22.5 | m | Assumed | not printed; 109031 gives founding material 3C2 and 'minimum |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 1,350 | mm | Direct |  |
| Substructure | B headstock depth | 1,925 | mm | Direct |  |
| Substructure | B headstock length | 23.412 | m | Direct |  |
| Substructure | B pile count | 5 | count | Calculated | supports[].piles |
| Substructure | B pile diameter | 932 | mm | Calculated | derived: outside diameter = 900 internal (109035 '∅900 ID') + 2 x 16  |
| Substructure | B pile rl_top | 5.484 | m | Direct | DRG-109031 |
| Substructure | B pile rl_toe | -22.5 | m | Direct | DRG-109031 |
| Substructure | B pile rl_rock | -22.5 | m | Assumed | not printed; 109031 gives founding material 3C2 and 'minimum |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB01 (B12452) — `projects/B12452/B12452.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0701 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0701 |
| Deck | Deck edge, left | -15.156 | m | Calculated | derived: left barrier face + 400 to the deck edge (0706 detail A) |
| Deck | Deck edge, right | 16.991 | m | Calculated | derived: right barrier face + 400 to the deck edge (0706 detail A) |
| Deck | Carriageway, left | -14.756 | m | Calculated | derived: -(W1 + W2): left barrier inside face; 0703 table 2 at 16.000 |
| Deck | Carriageway, right | 16.591 | m | Calculated | derived: W3: right barrier inside face; 0703 table 2 at 16.000 (mid-l |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 3 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 14 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0606 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family), as BR13A / SB02 |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 18 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0701 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned (0 |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 48 | count | Direct | DRG-0608 |
| Prestress | Strands debonded | 20 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0600 pr |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0600 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0600 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 13 | count | Model | DRG-0654 |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 50 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 28 | count | Direct | DRG-0503 |
| Bearings | Type | elastomeric |  | Direct | DRG-0503 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0503 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0503 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0503 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS [50] 070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS [50] 070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric; buffer bearings behind the girders (0 |
| Bearings | Restraint transverse | elastic |  | Assumed | two lateral restraint blocks per abutment on SB01 (report §4 |
| Substructure | A headstock width | 1,350 | mm | Direct |  |
| Substructure | A headstock depth | 1,750 | mm | Direct |  |
| Substructure | A headstock length | 31.966 | m | Direct |  |
| Substructure | A pile count | 11 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 1,050 | mm | Direct | DRG-0200 |
| Substructure | A pile rl_top | 8.199 | m | Direct | DRG-0201 |
| Substructure | A pile rl_toe | -11.5 | m | Direct | DRG-0201 |
| Substructure | A pile rl_rock | -9.2 | m | Direct | RPT-000001 |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 1,350 | mm | Direct |  |
| Substructure | B headstock depth | 1,750 | mm | Direct |  |
| Substructure | B headstock length | 32.363 | m | Direct |  |
| Substructure | B pile count | 11 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,050 | mm | Direct | DRG-0200 |
| Substructure | B pile rl_top | 8.35 | m | Direct | DRG-0201 |
| Substructure | B pile rl_toe | -14 | m | Direct | DRG-0201 |
| Substructure | B pile rl_rock | -9.5 | m | Direct | RPT-000001 |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB02 (B12453) — `projects/B12453/B12453.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0701 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0701 |
| Deck | Deck edge, left | -6.4 | m | Calculated | derived: barrier setout 6.000 left (0701) + 400 to the deck edge (070 |
| Deck | Deck edge, right | 1.4 | m | Calculated | derived: barrier setout 1.000 right (0701) + 400 (0706 detail A); dec |
| Deck | Carriageway, left | -6 | m | Direct | DRG-0701 |
| Deck | Carriageway, right | 1 | m | Direct | DRG-0701 |
| Deck | End gap | 50 | mm | Direct | DRG-0111 |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0606 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family), as BR13A |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 0 | mm | Assumed | girder top to deck soffit not dimensioned (deck '200 MIN', v |
| Girder | Flange gap | 20 | mm | Direct | DRG-0701 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned (0 |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 48 | count | Direct | DRG-0608 |
| Prestress | Strands debonded | 20 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force remaining in each strand immediately after release of  |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0600 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0600 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 50 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 8 | count | Direct | DRG-0503 |
| Bearings | Type | elastomeric |  | Direct | DRG-0503 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0503 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0503 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0503 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS [50] 070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS [50] 070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric; buffer bearing behind each girder, 30 |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint block at 2.454 along the support line (030 |
| Substructure | A headstock width | 1,350 | mm | Direct |  |
| Substructure | A headstock depth | 1,220 | mm | Direct |  |
| Substructure | A headstock length | 7.963 | m | Direct |  |
| Substructure | A pile count | 3 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 1,050 | mm | Direct | DRG-0200 |
| Substructure | A pile rl_top | 7.143 | m | Direct | DRG-0201 |
| Substructure | A pile rl_toe | -11.5 | m | Direct | DRG-0201 |
| Substructure | A pile rl_rock | -10 | m | Direct | RPT-000001 |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 1,350 | mm | Direct |  |
| Substructure | B headstock depth | 1,220 | mm | Direct |  |
| Substructure | B headstock length | 8.337 | m | Direct |  |
| Substructure | B pile count | 3 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,050 | mm | Direct | DRG-0200 |
| Substructure | B pile rl_top | 7.374 | m | Direct | DRG-0201 |
| Substructure | B pile rl_toe | -13.5 | m | Direct | DRG-0201 |
| Substructure | B pile rl_rock | -10 | m | Direct | RPT-000001 |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB42 S1 (B12461) — `projects/B12461-S1/B12461-S1.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0115 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0804 |
| Deck | Deck edge, left | -6.979 | m | Calculated | derived: barrier inside face - 400 (0804 section 11) |
| Deck | Deck edge, right | 4.8 | m | Calculated | derived: barrier inside face + 400 (0804 section 11, symmetric) |
| Deck | Carriageway, left | -6.579 | m | Calculated | derived: left barrier inside face = -(W1 + 2180): the footpath is beh |
| Deck | Carriageway, right | 4.4 | m | Calculated | derived: right barrier inside face = W2; 0805 table W1 / W2 (radial): |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 3 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 5 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 85 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned (r |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 40 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 16 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 60 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 13 | count | Model | DRG-0766 |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 60 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 10 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric; buffer bearings at the abutments (030 |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks (0300 / 0405) — idealisation for th |
| Substructure | A headstock width | 2,175 | mm | Direct |  |
| Substructure | A headstock depth | 1,200 | mm | Direct |  |
| Substructure | A headstock length |  | m | absent |  |
| Substructure | A pile count | 4 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 900 | mm | Direct | DRG-0201 |
| Substructure | A pile rl_top | 2.1 | m | Direct | DRG-0201 |
| Substructure | A pile rl_toe | -17.2 | m | Direct | DRG-0201 |
| Substructure | A pile rl_rock | -16.7 | m | Calculated | derived: top of the founding material = founding level RL 'A' -17.2 + |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 13.7 | m | Direct |  |
| Substructure | P1 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0201 |
| Substructure | P1 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -13.9 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -11.9 | m | Calculated | derived: top of the founding material = founding level RL 'A' -13.9 + |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB42 S2 (B12461) — `projects/B12461-S2/B12461-S2.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0115 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0804 |
| Deck | Deck edge, left | -6.58 | m | Calculated | derived: barrier inside face - 400 (0804 section 11) |
| Deck | Deck edge, right | 4.414 | m | Calculated | derived: barrier inside face + 400 (0804 section 11, symmetric) |
| Deck | Carriageway, left | -6.18 | m | Calculated | derived: left barrier inside face = -(W1 + 2180): the footpath is beh |
| Deck | Carriageway, right | 4.014 | m | Calculated | derived: right barrier inside face = W2; 0805 table W1 / W2 (radial): |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 3 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 5 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 44 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned (r |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 38 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 16 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 60 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 60 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 10 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric; buffer bearings at the abutments (030 |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks (0300 / 0405) — idealisation for th |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 13.7 | m | Direct |  |
| Substructure | P1 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0201 |
| Substructure | P1 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -13.9 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -11.9 | m | Calculated | derived: top of the founding material = founding level RL 'A' -13.9 + |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 2,100 | mm | Direct |  |
| Substructure | B headstock depth | 1,000 | mm | Direct |  |
| Substructure | B headstock length |  | m | absent |  |
| Substructure | B pile count | 3 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,200 | mm | Direct | DRG-0201 |
| Substructure | B pile rl_top | 1.022 | m | Direct | DRG-0201 |
| Substructure | B pile rl_toe | -14 | m | Direct | DRG-0201 |
| Substructure | B pile rl_rock | -13.5 | m | Calculated | derived: top of the founding material = founding level RL 'A' -14.0 + |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 EB S1 (B12460) — `projects/B12460-S1/B12460-S1.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -1.4 | m | Calculated | derived: barrier face - 400 (0802 section 5) |
| Deck | Deck edge, right | 8.4 | m | Calculated | derived: barrier face + 400 (0802 section 5) |
| Deck | Carriageway, left | -1 | m | Direct | DRG-0802 |
| Deck | Carriageway, right | 8 | m | Direct | DRG-0802 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 16 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 30 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 10 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 35 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 1 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 8 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks on the headstocks (0401 / 0403 / 04 |
| Substructure | A headstock width | 2,175 | mm | Direct |  |
| Substructure | A headstock depth | 1,200 | mm | Direct |  |
| Substructure | A headstock length |  | m | absent |  |
| Substructure | A pile count | 3 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 900 | mm | Direct | DRG-0201 |
| Substructure | A pile rl_top | 2.1 | m | Direct | DRG-0201 |
| Substructure | A pile rl_toe | -18.1 | m | Direct | DRG-0201 |
| Substructure | A pile rl_rock | -17.6 | m | Calculated | derived: founding level RL 'A' -18.1 + minimum embedment 500 mm (0201 |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 10.7 | m | Direct |  |
| Substructure | P1 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P1 pile rl_top | 1.654 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -17 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -16.5 | m | Calculated | derived: founding level RL 'A' -17.0 + minimum embedment 500 mm (0201 |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 EB S2 (B12460) — `projects/B12460-S2/B12460-S2.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -1.4 | m | Calculated | derived: barrier face - 400 (0802 section 5) |
| Deck | Deck edge, right | 8.4 | m | Calculated | derived: barrier face + 400 (0802 section 5) |
| Deck | Carriageway, left | -1 | m | Direct | DRG-0802 |
| Deck | Carriageway, right | 8 | m | Direct | DRG-0802 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 17 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 38 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 16 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 35 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 8 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks on the headstocks (0401 / 0403 / 04 |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 10.7 | m | Direct |  |
| Substructure | P1 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P1 pile rl_top | 1.654 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -17 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -16.5 | m | Calculated | derived: founding level RL 'A' -17.0 + minimum embedment 500 mm (0201 |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | P2 headstock width | 1,650 | mm | Direct |  |
| Substructure | P2 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P2 headstock length | 10.456 | m | Direct |  |
| Substructure | P2 pile count | 2 | count | Direct | supports[].piles |
| Substructure | P2 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P2 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P2 pile rl_toe | -14.6 | m | Direct | DRG-0201 |
| Substructure | P2 pile rl_rock | -12 | m | Calculated | derived: founding level RL 'A' -14.6 + minimum embedment 2600 mm (020 |
| Substructure | P2 soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 EB S3 (B12460) — `projects/B12460-S3/B12460-S3.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -1.4 | m | Calculated | derived: barrier face - 400 (0802 section 5) |
| Deck | Deck edge, right | 8.4 | m | Calculated | derived: barrier face + 400 (0802 section 5) |
| Deck | Carriageway, left | -1 | m | Direct | DRG-0802 |
| Deck | Carriageway, right | 8 | m | Direct | DRG-0802 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 17 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 38 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 16 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 35 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 11 | count | Model | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 8 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks on the headstocks (0401 / 0403 / 04 |
| Substructure | P2 headstock width | 1,650 | mm | Direct |  |
| Substructure | P2 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P2 headstock length | 10.456 | m | Direct |  |
| Substructure | P2 pile count | 2 | count | Direct | supports[].piles |
| Substructure | P2 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P2 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P2 pile rl_toe | -14.6 | m | Direct | DRG-0201 |
| Substructure | P2 pile rl_rock | -12 | m | Calculated | derived: founding level RL 'A' -14.6 + minimum embedment 2600 mm (020 |
| Substructure | P2 soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | P3 headstock width | 1,650 | mm | Direct |  |
| Substructure | P3 headstock depth | 1,800 | mm | Direct |  |
| Substructure | P3 headstock length | 13.22 | m | Direct |  |
| Substructure | P3 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P3 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P3 pile rl_top | -0.083 | m | Direct | DRG-0201 |
| Substructure | P3 pile rl_toe | -11.6 | m | Direct | DRG-0201 |
| Substructure | P3 pile rl_rock | -10.6 | m | Calculated | derived: founding level RL 'A' -11.6 + minimum embedment 1000 mm (020 |
| Substructure | P3 soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 EB S4 (B12460) — `projects/B12460-S4/B12460-S4.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -1.4 | m | Calculated | derived: barrier face - 400 (0802 section 5) |
| Deck | Deck edge, right | 8.4 | m | Calculated | derived: barrier face + 400 (0802 section 5) |
| Deck | Carriageway, left | -1 | m | Direct | DRG-0802 |
| Deck | Carriageway, right | 8 | m | Direct | DRG-0802 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 4 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 30 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 30 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 10 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 35 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 0 | count | absent | supert_types[].bars |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 1 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 8 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint blocks on the headstocks (0401 / 0403 / 04 |
| Substructure | P3 headstock width | 1,650 | mm | Direct |  |
| Substructure | P3 headstock depth | 1,800 | mm | Direct |  |
| Substructure | P3 headstock length | 13.22 | m | Direct |  |
| Substructure | P3 pile count | 3 | count | Direct | supports[].piles |
| Substructure | P3 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P3 pile rl_top | -0.083 | m | Direct | DRG-0201 |
| Substructure | P3 pile rl_toe | -11.6 | m | Direct | DRG-0201 |
| Substructure | P3 pile rl_rock | -10.6 | m | Calculated | derived: founding level RL 'A' -11.6 + minimum embedment 1000 mm (020 |
| Substructure | P3 soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 2,100 | mm | Direct |  |
| Substructure | B headstock depth | 1,000 | mm | Direct |  |
| Substructure | B headstock length |  | m | absent |  |
| Substructure | B pile count | 2 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | B pile rl_top | 1.022 | m | Direct | DRG-0201 |
| Substructure | B pile rl_toe | -11.6 | m | Direct | DRG-0201 |
| Substructure | B pile rl_rock | -10.6 | m | Calculated | derived: founding level RL 'A' -11.6 + minimum embedment 1000 mm (020 |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 WB S1 (B12459) — `projects/B12459-S1/B12459-S1.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -18.513 | m | Calculated | derived: barrier face - 400 (0800 section 1) |
| Deck | Deck edge, right | 1.4 | m | Calculated | derived: barrier face + 400 (0800 section 1) |
| Deck | Carriageway, left | -18.113 | m | Calculated | derived: left barrier inside face = -(W1 + W2); 0801 table 1 W1 / W2  |
| Deck | Carriageway, right | 1 | m | Direct | DRG-0800 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 9 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 62 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 52 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 20 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 3 | count | Direct | DRG-0766 |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 18 | count | Direct | DRG-0603 |
| Bearings | Type | elastomeric |  | Direct | DRG-0603 |
| Bearings | Plan a | 380 | mm | Direct | DRG-0603 |
| Bearings | Plan b | 480 | mm | Direct | DRG-0603 |
| Bearings | Bearing height | 157 | mm | Direct | DRG-0603 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS070910R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint — idealisation for the engineer |
| Substructure | A headstock width | 2,175 | mm | Direct |  |
| Substructure | A headstock depth | 1,200 | mm | Direct |  |
| Substructure | A headstock length |  | m | absent |  |
| Substructure | A pile count | 6 | count | Direct | supports[].piles |
| Substructure | A pile diameter | 900 | mm | Direct | DRG-0201 |
| Substructure | A pile rl_top | 2.1 | m | Direct | DRG-0201 |
| Substructure | A pile rl_toe | -16.4 | m | Direct | DRG-0201 |
| Substructure | A pile rl_rock | -15.9 | m | Calculated | derived: founding level RL 'A' -16.4 + minimum embedment 500 mm (0201 |
| Substructure | A soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 19.045 | m | Direct |  |
| Substructure | P1 pile count | 4 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P1 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -14.5 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -11.7 | m | Calculated | derived: founding level RL 'A' -14.5 + minimum embedment 2800 mm (020 |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |

### SB41 WB S2 (B12459) — `projects/B12459-S2/B12459-S2.bridge.0.2.json`

| Group | Decision | Value | Unit | Tag | Source |
|---|---|---|---|---|---|
| Deck | Slab thickness | 200 | mm | Direct | DRG-0113 |
| Deck | Surfacing thickness | 75 | mm | Direct | DRG-0113 |
| Deck | Deck edge, left | -15.462 | m | Calculated | derived: barrier face - 400 (0800 section 1) |
| Deck | Deck edge, right | 1.4 | m | Calculated | derived: barrier face + 400 (0800 section 1) |
| Deck | Carriageway, left | -15.062 | m | Calculated | derived: left barrier inside face = -(W1 + W2); 0801 table 1 W1 / W2  |
| Deck | Carriageway, right | 1 | m | Direct | DRG-0800 |
| Deck | End gap |  | mm | Missing-Flagged | not extracted |
| Deck | Barriers | 2 | count | Model | deck.barriers |
| Girder | Member type | Super-T |  | Direct | superstructure.type |
| Girder | Girder lines | 9 | count | Direct | superstructure.members |
| Girder | Girder depth | 1515 | mm | Direct | DRG-0722 |
| Girder | Section / type mark | lib:supert/T4 |  | Standard-verify | 1515 deep Super-T (TfNSW T4 family) |
| Girder | Top flange width |  | mm | Missing-Flagged | not extracted |
| Girder | Haunch | 55 | mm | Calculated | derived: haunch = deck concrete top - 200 slab - girder top. Deck con |
| Girder | Flange gap | 20 | mm | Direct | DRG-0807 |
| Girder | Edge flange setback | 40 | mm | Assumed | edge girder outer flange tip to deck edge not dimensioned on |
| Girder | Cross girders | 2 | count | Calculated | superstructure.cross_girders |
| Prestress | Strands in the pattern | 48 | count | Direct | DRG-0724 |
| Prestress | Strands debonded | 18 | count | Direct | strand_pattern debond_left / right |
| Prestress | Jacking ratio | 0.749 |  | Calculated | derived: force after release of the jack 209 kN / MBL 279 kN (0700 pr |
| Prestress | f'cp at transfer | 40 | MPa | Direct | DRG-0700 |
| Prestress | f'c at 28 days | 50 | MPa | Direct | DRG-0700 |
| Prestress | Age at transfer | 1 | days | Assumed | not extracted |
| Prestress | Age at deck cast | 100 | days | Assumed | not extracted |
| Prestress | Age at erection |  | days | Missing-Flagged | not extracted |
| Reinforcement | Girder bar rows | 3 | count | Direct | DRG-0766 |
| Reinforcement | Deck bar rows | 2 | count | Calculated | supert_types[].deck_bars |
| Reinforcement | Fitment zones | 3 | count | Calculated | supert_types[].fitments |
| Materials | Concrete f'c, Super-T girders | 50 | MPa | Direct |  |
| Materials | Concrete f'c, deck | 40 | MPa | Direct |  |
| Materials | Concrete f'c, piles | 40 | MPa | Direct |  |
| Materials | Concrete f'c, abutments | 40 | MPa | Direct |  |
| Materials | Strand fpb, 15.7 mm | 1,860 | MPa | Direct |  |
| Bearings | Bearings | 18 | count | Direct | DRG-0604 |
| Bearings | Type | elastomeric |  | Direct | DRG-0604 |
| Bearings | Plan a | 450 | mm | Direct | DRG-0604 |
| Bearings | Plan b | 600 | mm | Direct | DRG-0604 |
| Bearings | Bearing height | 153 | mm | Direct | DRG-0604 |
| Bearings | Elastomer thickness | 112 | mm | Assumed | catalogue part AS091208R; layers / G not printed |
| Bearings | Shear modulus | 0.69 | MPa | Assumed | catalogue part AS091208R; layers / G not printed |
| Bearings | Restraint longitudinal | elastic |  | Assumed | laminated elastomeric — idealisation for the engineer |
| Bearings | Restraint transverse | elastic |  | Assumed | lateral restraint — idealisation for the engineer |
| Substructure | P1 headstock width | 1,650 | mm | Direct |  |
| Substructure | P1 headstock depth | 1,500 | mm | Direct |  |
| Substructure | P1 headstock length | 19.045 | m | Direct |  |
| Substructure | P1 pile count | 4 | count | Direct | supports[].piles |
| Substructure | P1 pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | P1 pile rl_top | 1.452 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_toe | -14.5 | m | Direct | DRG-0201 |
| Substructure | P1 pile rl_rock | -11.7 | m | Calculated | derived: founding level RL 'A' -14.5 + minimum embedment 2800 mm (020 |
| Substructure | P1 soil layers | 1 | count | Assumed | supports[].soil_layers |
| Substructure | B headstock width | 2,100 | mm | Direct |  |
| Substructure | B headstock depth | 1,000 | mm | Direct |  |
| Substructure | B headstock length |  | m | absent |  |
| Substructure | B pile count | 4 | count | Direct | supports[].piles |
| Substructure | B pile diameter | 1,200 | mm | Direct | DRG-0110 |
| Substructure | B pile rl_top | 1.022 | m | Direct | DRG-0201 |
| Substructure | B pile rl_toe | -10.8 | m | Direct | DRG-0201 |
| Substructure | B pile rl_rock | -10.3 | m | Calculated | derived: founding level RL 'A' -10.8 + minimum embedment 500 mm (0201 |
| Substructure | B soil layers | 1 | count | Assumed | supports[].soil_layers |

