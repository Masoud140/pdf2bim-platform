#!/usr/bin/env python3
"""A23: is the pier pile difference a sharing question? Worst-pile envelope against the concurrent pier-line reaction.

    python3 tools/pier_line_share.py projects/B12459-S1/B12459-S1.bridge.0.2.json P1 P2-04

Drawing 0201 table 1 gives one design value per pile. The platform reports, for EACH pile, the worst that pile can
see under the worst load position — and those positions differ from pile to pile, so the per-pile envelopes cannot
be added. If the designer instead shared the pier line's reaction between the piles of that support, his per-pile
value would be roughly the line total divided by the number of piles, which is a smaller number by construction.

This tool measures the difference between those two readings, using the platform's own concurrent-action machinery
(P4.1, ADR-029):

  1. the traffic envelope of every pile head at the support (each pile's own worst position);
  2. `governing_state` rebuilds the explicit load state behind the named pile's maximum;
  3. `concurrent` reports every pile head under THAT SAME state — the real simultaneous pier-line reaction;
  4. the comparison: the sum of the per-pile envelopes (which no single load position produces), the concurrent
     line total, that total shared equally, and the worst pile's own value.

Characteristic (DLA and lane factors in, no load factor). Nothing is tuned; no platform number changes. Whether the
drawing's value is a shared or a worst-pile quantity is the designer's to confirm — this says what each would be.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)


def head_rows(RS, mdl, support_piles):
    """{pile id: index in RS.names of the axial force at its head element}."""
    m = mdl["model"]
    out = {}
    for i, n in enumerate(RS.names):
        if n[0] != "P" or not isinstance(n[1], tuple) or n[2] != "N1":
            continue
        pid = n[1][0]
        if pid not in support_piles:
            continue
        bm = m.beams[n[1][1]]
        z = max(float(m.nodes[bm["n1"]][2]), float(m.nodes[bm["n2"]][2]))
        if pid not in out or z > out[pid][1]:
            out[pid] = (i, z)
    return {k: v[0] for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("description")
    ap.add_argument("support", help="support id, e.g. P1")
    ap.add_argument("pile", help="the pile whose governing state is rebuilt, e.g. P2-04")
    ap.add_argument("--dc", type=float, default=0.25)
    a = ap.parse_args()

    from pdf2bim.geometry.bridge import build_geometry
    from pdf2bim.sections.girder import build_sections
    from pdf2bim.model.substructure import build_integrated
    from pdf2bim.model.responses import ResponseSet
    from pdf2bim.model.traffic import traffic_envelope, Influence, governing_state, concurrent
    from standards.accessor import Standards

    std = Standards()
    p = a.description if os.path.isabs(a.description) else os.path.join(ROOT, a.description)
    doc = json.load(open(p))
    geo = build_geometry(doc, allow_proposed=True)
    S = build_sections(doc, geo, allow_proposed=True)
    mdl = build_integrated(doc, geo, S, std, allow_proposed=True)
    RS = ResponseSet(mdl)

    sup = mdl["supports"].get(a.support)
    if sup is None:
        raise SystemExit(f"support {a.support} not in this model ({sorted(mdl['supports'])})")
    piles = [q["id"] for q in sup["piles"]]
    rows = head_rows(RS, mdl, set(piles))
    if a.pile not in rows:
        raise SystemExit(f"pile {a.pile} not at support {a.support} (piles there: {piles})")

    inf = Influence(mdl, responses=RS)
    T = traffic_envelope(doc, geo, mdl, std, allow_proposed=True, dc=a.dc, inf=inf)

    print(f"description : {a.description}")
    print(f"support     : {a.support}, piles {piles}")
    print(f"governing   : the load state behind {a.pile}'s maximum\n")

    for model in T["env"]:
        env = T["env"][model]["max"]
        st = governing_state(T, model, rows[a.pile], 1)
        if st is None or not st.get("loads"):
            print(f"{model}: no governing state rebuilt (skipped)\n")
            continue
        con = concurrent(T, st)
        print(f"### {model}   (state value {st['value']:,.1f} kN, envelope {float(env[rows[a.pile]]):,.1f} kN, "
              f"lanes loaded {len(st.get('factors') or [])})")
        print(f"{'pile':12s}{'own envelope':>16s}{'concurrent':>14s}")
        print("-" * 42)
        env_sum = con_sum = 0.0
        for pid in piles:
            e, c = float(env[rows[pid]]), float(con[rows[pid]])
            env_sum += e
            con_sum += c
            mark = "  <- governing" if pid == a.pile else ""
            print(f"{pid:12s}{e:16,.1f}{c:14,.1f}{mark}")
        print("-" * 42)
        n = len(piles)
        print(f"{'sum':12s}{env_sum:16,.1f}{con_sum:14,.1f}")
        print(f"\n  worst pile, own envelope        : {float(env[rows[a.pile]]):9,.1f} kN   <- what the platform reports")
        print(f"  pier line, concurrent total     : {con_sum:9,.1f} kN   (one real load position)")
        print(f"  that total shared over {n} piles   : {con_sum / n:9,.1f} kN   <- what equal sharing would give")
        if env_sum:
            print(f"  sum of per-pile envelopes       : {env_sum:9,.1f} kN   (no single position produces this)")
        print(f"  worst-pile / shared ratio       : {float(env[rows[a.pile]]) / (con_sum / n):9,.2f}\n")

    print("Characteristic values: multiply by the SLS / ULS traffic factor for a combination. Lane factors and "
          "vehicle definitions come from the standards data (code-extracted-unverified). No platform number changed.")


if __name__ == "__main__":
    main()
