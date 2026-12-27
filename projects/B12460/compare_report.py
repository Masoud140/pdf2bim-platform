#!/usr/bin/env python3
"""B12460 (SB41 EB): platform results against design report RPT-410001 rev D and drawing 0201 (ADR-062).

    python3 projects/B12460/compare_report.py RUN_S1 RUN_S2 RUN_S3 RUN_S4     # -> projects/B12460/model/COMPARISON_REPORT.md

Each span runs as its own description; pier piles are the sum of the two adjacent spans' envelopes (each maximised
separately: an upper bound for traffic) PLUS the weight of the pier above the modelled sill (A12, `tools/pier_weight.py`:
blade wall at P1 / P2, headstock on columns at P3, each Calculated from Direct drawing values). Platform values are
INDICATIVE (generic proposed inputs D-1; standards entries unverified)."""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, "..", ".."))
sys.path.insert(0, os.path.join(R, "tools"))
from pier_weight import pier_stack          # noqa: E402  (action A12: the pier above the modelled sill)
runs = sys.argv[1:5]
CA = [json.load(open(os.path.join(r, "combined_actions.json")))["schedule"] for r in runs]
GC = [json.load(open(os.path.join(r, "girder_checks.json"))) for r in runs]
rows = []

# ADR-100 / T20: a pile row set against drawing 0201 table 1 must use the HEAD reading. The shared,
# tested selection refuses rather than falling back to the whole-pile maximum on a run that predates
# the schedule carrying both readings.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from pile_row_reading import NoHeadReading, WHOLE, pile_row_N, worst_pile   # noqa: E402


def add(item, ref, src, val, where, note=""):
    rows.append((item, ref, src, val, where, None if val is None or not ref else 100 * (val - ref) / ref, note))


# girders: the report's critical girder is 41A-S3-04 (tables 4-31 / 4-32)
G = {k: v for Z in CA for k, v in Z["girders"].items()}
k = max(G, key=lambda g: G[g]["ULS"]["M_sag"]["value"])
add("Girder ULS sagging moment M*, largest of the bridge (kNm)", 9023, "report table 4-31 (41A-S3-04)", G[k]["ULS"]["M_sag"]["value"], f"{k} {G[k]['ULS']['M_sag']['gov']}")
g = G["41A-S3-04"]
add("41A-S3-04 ULS M* (kNm)", 9023, "report table 4-31", g["ULS"]["M_sag"]["value"], g["ULS"]["M_sag"]["gov"])
add("41A-S3-04 ULS V* (kN)", 2005, "report table 4-31", g["ULS"]["V"]["abs"], "platform: largest |V| along the girder",
    "report value is the design shear at its critical section; definition not stated")
gr = GC[2]["41A-S3-04"]["rows"]
mid = min((r for r in gr if r.get("conf") == "open" and (r.get("sag") or {}).get("phiMu")), key=lambda r: abs(r["t"] - 0.5))
add("41A-S3-04 φMu at mid-span (kNm)", 13725, "report table 4-31", mid["sag"]["phiMu"], f"t = {mid['t']:.2f}, φ = {mid['sag']['phi']:.3f}, kuo {mid['sag']['kuo']:.3f}",
    f"platform Muo (nominal) = {mid['sag']['Muo']:,.0f}")
add("41A-S3-04 SLS soffit stress at Ms* (MPa)", 1.99, "report table 4-32 (tension; limit 3.16)", mid["sag"]["soffit_sls"], f"{mid['sag']['row_sls']}, Ms* {mid['sag']['Ms']:,.0f} kNm",
    "platform: uncracked composite stress, tension +; the report table may be at transfer (see the transfer row)")
pc = GC[2]["41A-S3-04"].get("prestress")
if pc:
    T = pc["transfer"]
    top = max(T["rows"], key=lambda r: max(r["top"], r["bot"]))
    add("41A-S3-04 transfer compression (MPa)", 19.98, "report table 4-32 (compression; limit 24)", max(top["top"], top["bot"]), f"x = {top['x_m']:.2f} m, limit {top['limitC']:.1f}",
        "platform: girder alone at transfer, f'cp 35 (0700); the report's limit 24 = 0.6 x 40 (query)")
# piles
P = [{k: v for k, v in Z["piles"].items()} for Z in CA]
for s, sls, uls, note in (("A-1", 3702, 4931, "0201 value for A-09 .. A-13"), ("B-", 5189, 7840, "0201 value for B-05 .. B-10")):
    Q = {k: v for d in P for k, v in d.items() if k.startswith(s)}
    if Q:
        for ls_, ref_ in (("SLS", sls), ("ULS", uls)):
            kk_, vv_, gov_ = worst_pile(Q, ls_)
            add(f"Pile {ls_} N max, abutment {s[0]} (kN)", ref_, "0201 table 1", vv_, f"{kk_} {gov_}",
                (note + "; " if ls_ == "SLS" else "") + "PILE HEAD reading (ADR-094 / ADR-100), the location 0201 table 1 is stated at")
# A12: the pier between the top of the modelled sill and the bearing seats is not a member in the model. Its weight
# is added per pile here, from Direct drawing values (see tools/pier_weight.py for the derivation of each).
# P3's headstock length is NOT separately dimensioned in this set: the pile cap length is used and the row is flagged.
PIER_STACK = {
    "P1-": ("B12460-S2", "P1", dict(shape="wall")),
    "P2-": ("B12460-S3", "P2", dict(shape="wall")),
    "P3-": ("B12460-S3", "P3", dict(shape="headstock_on_columns", columns=(2, 1.2), headstock=(1.65, 1.2, 13.22),
                                    citation="DRG-0404 elevation; headstock length taken as the pile cap 13.220 m "
                                             "(the headstock length is not separately dimensioned in this set) — FLAG")),
}
for pier, sls, uls in (("P1-", 3641, 5322), ("P2-", 6223, 9078), ("P3-", 3668, 5188)):
    acc = {}
    for d in P:
        for kk, v in d.items():
            if kk.startswith(pier):
                o = acc.setdefault(kk, {"SLS": 0.0, "ULS": 0.0})
                for ls_ in ("SLS", "ULS"):
                    o[ls_] += pile_row_N(v, ls_)[0]        # HEAD reading on both spans, ADR-100
    if acc:
        W = note_w = None
        pid, sup, kw = PIER_STACK[pier]
        try:
            st = pier_stack(json.load(open(os.path.join(R, "projects", pid, f"{pid}.bridge.0.2.json"))), sup, **kw)
            W, note_w = st["W_per_pile"], f"+ pier above the sill {st['W_per_pile']:,.0f} kN/pile ({st['derivation']})"
        except Exception as e:                      # never guess: report that it is missing instead
            W, note_w = 0.0, f"pier above the sill NOT added ({e})"
        for k in acc:
            acc[k]["SLS"] += W; acc[k]["ULS"] += 1.2 * W
        k1 = max(acc, key=lambda q: acc[q]["SLS"]); add(f"Pier {pier[1]} pile SLS N max (kN)", sls, "0201 table 1", acc[k1]["SLS"], k1,
                                                       "both spans' envelopes added (independent maxima: an upper bound for traffic — see A11); "
                                                       + note_w + ("; P2 shared with SB41 WB (its share is on its own piles P2-01..04)" if pier == "P2-" else ""))
        k2 = max(acc, key=lambda q: acc[q]["ULS"]); add(f"Pier {pier[1]} pile ULS N max (kN)", uls, "0201 table 1", acc[k2]["ULS"], k2,
                                                       "as above, pier weight at the 1.2 dead-load factor")

L = ["# B12460 (SB41 EB) — platform vs design report RPT-410001 rev D", "",
     f"Runs `{', '.join(os.path.basename(os.path.normpath(r)) for r in runs)}` (spans 1-4; ADR-062). INDICATIVE: missing inputs are the generic proposals D-1 "
     "(soil springs, bearing elastomer, temperatures, wind, losses); standards entries unverified; HLP400 transcribed-unverified.", "",
     "| Item | Report / drawing | Source | Platform | Where | Difference | Note |", "|---|---|---|---|---|---|---|"]
for item, ref, src, val, where, d, note in rows:
    fv = "—" if val is None else (f"{val:,.2f}" if abs(val) < 100 else f"{val:,.0f}")
    L.append(f"| {item} | {ref:,} | {src} | {fv} | {where} | {'—' if d is None else f'{d:+.1f} %'} | {note} |")
L += ["", "Whether a difference is acceptable is the engineer's call. Known limits of this run:", "",
      "- each span is a separate model (ADR-062): the deck joints over the piers are not modelled; pier piles add the two spans' envelopes, "
      "each maximised independently (an upper bound for traffic, action A11); the pier above the sill IS now included (A12);",
      "- skew above 35° at abutment B (report §2; BTD 2011/06 needs approval above 35°): the grillage is used as for any other skew;",
      "- span 4: the printed abutment B bearing levels (0601 table 1: 8.159 .. 7.649) put the girder tops 50 - 290 mm below the deck soffit at the skewed B end "
      "(haunch Calculated up to 286 mm on 41A-S4-04, carried as SDL): query whether a thickened deck or pedestal applies there;",
      "- the barrier section is the 1006 section 1 polygon read for SB42 (same PB family; the SB41 EB units not re-read: query);",
      "- abutment B headstock taken centred on the bearing line (its CL for the EB part not read: query);",
      "- safety / headlight screens and utilities are not in the SDL (Missing-Flagged); wind on screens uses generic coefficients (D-1);",
      "- shear / torsion is not checked: the aggregate size is not on the drawings (0700 refers to TfNSW B80) — the report's governing check for 41A-S3-04 is shear (98 %);",
      "- the report's pier pile moments are governed by rail impact, which the platform does not model (not compared)."]
os.makedirs(os.path.join(H, "model"), exist_ok=True)
open(os.path.join(H, "model", "COMPARISON_REPORT.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
