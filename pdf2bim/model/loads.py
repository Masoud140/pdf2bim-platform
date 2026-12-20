"""Load cases on the integrated model (stage P3b). kN, m.

    from pdf2bim.model.loads import sdl_case
    case = sdl_case(doc, geo, mdl, allow_proposed=False)
    r = mdl['model'].solve(gravity=(0, 0, 0), loads=case['loads'])

SDL (superimposed dead load) = surfacing + barriers + other SDL, from the description only:
- surfacing: pressure gamma * t over the carriageway (deck.carriageway_left .. carriageway_right; deck.surfacing_thickness,
  deck.surfacing_density) between the two skewed deck-end lines;
- barriers: deck.barriers[]: line load `weight` along the control-line offset `offset`, between the deck-end lines;
- other SDL: deck.other_sdl (kPa over the full deck width), if it has a value; otherwise reported as not applied.
No factor is applied here (characteristic load case); factors belong to the combinations (standards accessor).
Factor group (owner rule 2026-11-02, ADR-048): a barrier whose weight is accurately known (tag Direct / Calculated /
Confirmed-Engineer, i.e. from the drawings) is AS 5100.2 'SDL - special case permanent' (SDLs, ULS 1.4); any other
barrier, the surfacing and other SDL are 'SDL - permanent' (SDLp, ULS 2.0). combinations.settings item barrier_sdl_action
= SDLp (project criteria requiring 2.0) puts every barrier in SDLp. sdl_case(part="SDLp" / "SDLs") returns one group.

Discretisation (deterministic, no mesh quantisation of the total):
- the loaded strip is cut into cells of about `dc` (along the control line) x `do` (across) in chainage / offset; each
  cell is a plan quadrilateral (corner points on the alignment), CLIPPED EXACTLY by the deck-end half-planes; its plan area
  (shoelace) times the pressure acts at its centroid. The total therefore equals pressure x the clipped plan area.
- line loads: cut into pieces of about `dc` along the offset curve, clipped at the end lines; w x piece length at the
  piece midpoint.
Distribution of each point force to the grillage (statically equivalent in chainage / offset): Delaunay triangulation of
the deck-line nodes (girder, web, edge, mid-gap) in (chainage, offset); barycentric weights of the containing triangle.
"""
import math
import numpy as np
from ..description import Reader, MissingInput

LOAD_LINE_ROLES = ("girder", "web", "edge", "midgap")
SNAP_MAX = 0.05   # m: largest distance a load point may be moved onto the node hull (Model)


def deck_end_lines(geo):
    """The two deck-end lines (through the girder ends, parallel to the support line): ({support: (P, u, interior_sign)},
    {support: chainage near which the line crosses the control line})."""
    sups = geo["supports"]
    out = {}
    if geo.get("radial"):
        # fanned members (ADR-086): the deck ends along the control line are the outer edges of the first / last member
        # (its chord moved out by half its deck strip); listed under the support ids in the same A / B order
        G = geo["girders"]
        for s, g, nb in ((sups[0], G[0], G[1]), (sups[-1], G[-1], G[-2])):
            P0 = (g["setout"]["E"], g["setout"]["N"]); u = g["unit_t"]
            n = (u[1], -u[0])
            if (nb["setout"]["E"] - P0[0]) * n[0] + (nb["setout"]["N"] - P0[1]) * n[1] > 0:
                n = (-n[0], -n[1])
            h = g["flange"][len(g["flange"]) // 2]["width"] / 2000
            out[s["id"]] = [(P0[0] + h * n[0], P0[1] + h * n[1]), u, 0.0, g["setout"]["ch"]]
    else:
        for s in (sups[0], sups[-1]):
            out[s["id"]] = None
    for s, key in ((sups[0], "end_A"), (sups[-1], "end_B")):
        if out[s["id"]] is not None:
            continue
        pts = [(g[key]["E"], g[key]["N"]) for g in geo["girders"]]
        u = (math.sin(math.radians(s["bearing"])), math.cos(math.radians(s["bearing"])))
        P = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        out[s["id"]] = [P, u, 0.0, s["ch"]]
    ids = list(out)
    for a, b in ((ids[0], ids[1]), (ids[1], ids[0])):
        P, u = out[a][0], out[a][1]
        Q = out[b][0]
        out[a][2] = 1.0 if (Q[0] - P[0]) * u[1] - (Q[1] - P[1]) * u[0] > 0 else -1.0
    return {k: tuple(v[:3]) for k, v in out.items()}, {k: v[3] for k, v in out.items()}


def _side(P, u, sg, X):
    return sg * ((X[0] - P[0]) * u[1] - (X[1] - P[1]) * u[0])


def _clip(poly, P, u, sg):
    """Sutherland-Hodgman: keep the part of poly on the interior side of the line (P, u)."""
    out = []
    n = len(poly)
    for i in range(n):
        A, B = poly[i], poly[(i + 1) % n]
        sa, sb = _side(P, u, sg, A), _side(P, u, sg, B)
        if sa >= 0:
            out.append(A)
        if (sa >= 0) != (sb >= 0):
            t = sa / (sa - sb)
            out.append((A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])))
    return out


def _area_centroid(poly):
    """Plan area and centroid. Computed relative to the first vertex: with survey coordinates (~1e6 m) the plain
    shoelace products (~1e12) would lose the cell area to round-off."""
    x0_, y0_ = poly[0]
    poly = [(x - x0_, y - y0_) for x, y in poly]
    a = cx = cy = 0.0
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]; x1, y1 = poly[(i + 1) % n]
        c = x0 * y1 - x1 * y0
        a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    if abs(a) / 2 < 1e-8:   # sliver from clipping: centroid ill-conditioned, use the vertex average (area kept)
        return abs(a) / 2, (x0_ + sum(p[0] for p in poly) / n, y0_ + sum(p[1] for p in poly) / n)
    return abs(a) / 2, (x0_ + cx / (3 * a), y0_ + cy / (3 * a))


def _end_chainage(al, end, o, guess):
    """Chainage where the offset curve o crosses the deck-end line (scan + bisection on the side function)."""
    P, u, sg = end
    f = lambda c: _side(P, u, sg, al.point(c, o)[:2])
    e0, e1 = al.elements[0], al.elements[-1]
    a, b = max(guess - 15.0, e0.ch0), min(guess + 15.0, e1.ch0 + e1.L)   # stay on the tabulated alignment (a short table starts near the deck)
    xs = np.linspace(a, b, 301)
    fs = [f(x) for x in xs]
    for i in range(len(xs) - 1):
        if fs[i] == 0:
            return xs[i]
        if fs[i] * fs[i + 1] < 0:
            lo, hi = xs[i], xs[i + 1]
            for _ in range(60):
                m = (lo + hi) / 2
                if f(lo) * f(m) <= 0:
                    hi = m
                else:
                    lo = m
            return (lo + hi) / 2
    raise MissingInput(f"offset {o:.3f} m does not cross the deck-end line within ±15 m of chainage {guess:.3f}")


class Distributor:
    """Distribution of vertical point forces to the superstructure deck-line nodes: Delaunay triangulation of the nodes in
    (chainage, offset); each force is split over the three nodes of its triangle by barycentric weights. This conserves
    the force and both first moments (in chainage / offset) exactly, also in the skewed end triangles."""

    def __init__(self, nodes):
        from scipy.spatial import Delaunay
        self.ids = [k for k, v in nodes.items() if v.get("role") in LOAD_LINE_ROLES and "ch" in v]
        self.X = np.array([[nodes[k]["ch"], nodes[k]["o"]] for k in self.ids])
        self.tri = Delaunay(self.X)
        self.pts = []
        self.snapped, self.snap_max = 0, 0.0      # set again in nodal(); defined here so an EMPTY case still reports

    def add(self, ch, o, F):
        self.pts.append((ch, o, F))

    def nodal(self):
        if not self.pts:
            return {}
        P = np.array([[p[0], p[1]] for p in self.pts]); F = np.array([p[2] for p in self.pts])
        simp = self.tri.find_simplex(P, tol=1e-9)
        self.snapped, self.snap_max = 0, 0.0
        if (simp < 0).any():
            # points between the node hull and the true deck boundary (a straight plan end line is slightly curved in
            # chainage / offset; the hull follows only its nodes): project onto the nearest hull edge
            E = self.tri.convex_hull
            A, B = self.X[E[:, 0]], self.X[E[:, 1]]
            for i in np.where(simp < 0)[0]:
                d = B - A
                t = np.clip(((P[i] - A) * d).sum(1) / (d * d).sum(1), 0, 1)
                Q = A + t[:, None] * d
                dist = np.hypot(*(Q - P[i]).T)
                j = int(dist.argmin())
                if dist[j] > SNAP_MAX:
                    raise MissingInput(f"load point (ch {P[i][0]:.3f}, offset {P[i][1]:.3f}) lies {dist[j]:.3f} m outside the deck grillage nodes")
                self.snapped += 1; self.snap_max = max(self.snap_max, float(dist[j]))
                Qi = Q[j] + (self.X.mean(0) - Q[j]) * 1e-9
                P[i] = Qi
                simp[i] = self.tri.find_simplex(Qi[None, :], tol=1e-9)[0]
                if simp[i] < 0:
                    raise MissingInput(f"load point (ch {P[i][0]:.3f}, offset {P[i][1]:.3f}) could not be placed on the grillage")
        T = self.tri.transform[simp]
        b = np.einsum("ijk,ik->ij", T[:, :2, :], P - T[:, 2, :])
        W = np.column_stack([b, 1 - b.sum(axis=1)])
        out = {}
        for s_, w, f in zip(simp, W, F):
            for k, wk in zip(self.tri.simplices[s_], w):
                out[self.ids[k]] = out.get(self.ids[k], 0.0) + f * wk
        return out


KNOWN_WEIGHT = ("Direct", "Calculated", "Confirmed-Engineer")


def barrier_action(doc, b, rd):
    """SDLs (weight accurately known, ULS 1.4) or SDLp (ULS 2.0) for one deck.barriers[] item (owner rule, ADR-048)."""
    sets = rd.rows((doc.get("combinations") or {}).get("settings"), "combinations.settings", required=False)
    if any(r.get("item") == "barrier_sdl_action" and str(r.get("value")).strip() == "SDLp" for r in sets):
        return "SDLp"   # project design criteria require 2.0 for every barrier
    rec = b.get("weight")
    if rec is None:
        return "SDLp"
    _, tag = rd.rec(rec, f"deck.barriers[{b.get('id')}].weight")   # tag of the value in use (a proposed override carries its own)
    return "SDLs" if tag in KNOWN_WEIGHT else "SDLp"


HAUNCH_DEAD_PART = "DLh"       # the load part the haunch moves to when it is carried as dead load (A04, opt-in)
BARRIER_DEAD_PART = "DLb"      # the load part the barriers move to when they are carried as dead load (A20, opt-in)


def haunch_as_dead_load(doc):
    """True if this description opts the haunch concrete out of SDL and into the dead-load case (A04).

    `analysis.haunch_as_dead_load`, default FALSE: every project keeps ADR-054 (haunch as permanent SDL, factored
    2.0) unless it says otherwise. The option exists because the design reports appear to carry the haunch with the
    dead load at 1.2; which of the two is right is the designer's definition, not ours to pick, so the platform can
    be run either way and the difference measured. Nothing is tuned: the two runs are reported side by side."""
    a = (doc.get("analysis") or {}).get("haunch_as_dead_load")
    val = a.get("value") if isinstance(a, dict) else a
    if val is None:
        return False
    return str(val).strip().strip('"').lower() in ("true", "1", "yes")


def barrier_as_dead_load(doc):
    """True if this description opts the barriers out of SDL and into the dead-load case (A20).

    `analysis.barrier_as_dead_load`, default FALSE: every project keeps ADR-048 (barriers as SDLs at 1.4 where the
    weight is accurately known, otherwise SDLp at 2.0) unless it says otherwise. The option exists because the
    engineer's own ASBD load export factors the barrier at 1.2, his dead-load factor, where the platform carries it
    in SDL; which of the two is right is the designer's definition, not ours to pick, so the platform can be run
    either way and the difference measured. Nothing is tuned: the two runs are reported side by side. The switch
    moves EVERY barrier, SDLs and SDLp alike, because his export carries one barrier factor."""
    a = (doc.get("analysis") or {}).get("barrier_as_dead_load")
    val = a.get("value") if isinstance(a, dict) else a
    if val is None:
        return False
    return str(val).strip().strip('"').lower() in ("true", "1", "yes")


def sdl_case(doc, geo, mdl, allow_proposed=False, dc=0.2, do=0.1, part=None, haunch_part="SDLp",
             barrier_part=None):
    """One permanent-load case. `part` selects which permanent part to build (None = all of them).

    `haunch_part` is the part the haunch concrete belongs to: "SDLp" (ADR-054, the default) or HAUNCH_DEAD_PART when
    the description opts it into the dead-load case (A04). Call with part=HAUNCH_DEAD_PART and the same
    `haunch_part` to get the haunch ALONE: surfacing, other SDL and barriers are all gated on their own parts.

    `barrier_part` does the same for the barriers (A20): None (the default) keeps ADR-048, where each barrier goes
    to SDLs or SDLp by whether its weight is accurately known; BARRIER_DEAD_PART moves EVERY barrier into the
    dead-load case. Call with part=BARRIER_DEAD_PART and the same `barrier_part` to get the barriers alone."""
    rd = Reader(doc, allow_proposed)
    used = []

    def v(rec, path, required=True):
        x = rd.value(rec, path, required=required)
        used.append({"path": path, "value": x, "tag": (rec or {}).get("tag"), "status": (rec or {}).get("status")})
        return x

    al = geo["_alignment"]
    D = doc.get("deck") or {}
    ends, guess = deck_end_lines(geo)
    sA, sB = geo["supports"][0], geo["supports"][-1]
    eA, eB = ends[sA["id"]], ends[sB["id"]]
    dist = Distributor(mdl["nodes"])
    comps = []

    def ch_range(o):
        a, b = _end_chainage(al, eA, o, guess[sA["id"]]), _end_chainage(al, eB, o, guess[sB["id"]])
        return (a, b) if a <= b else (b, a)

    def area_load(name, oL, oR, q, recs):
        if q == 0:
            return
        no = max(1, math.ceil((oR - oL) / do - 1e-9))
        ofs = [oL + (oR - oL) * j / no for j in range(no + 1)]
        rng = [ch_range(o) for o in ofs]
        c0 = min(min(r) for r in rng) - dc; c1 = max(max(r) for r in rng) + dc
        nc = max(1, math.ceil((c1 - c0) / dc))
        chs = [c0 + (c1 - c0) * i / nc for i in range(nc + 1)]
        V = [[al.point(c, o)[:2] for o in ofs] for c in chs]
        tot = area = 0.0
        npts = 0
        for i in range(nc):
            for j in range(no):
                poly = [V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]]
                lo_ok = chs[i] >= max(rng[j][0], rng[j + 1][0]) and chs[i + 1] <= min(rng[j][1], rng[j + 1][1])
                if not lo_ok:
                    poly = _clip(_clip(poly, *eA), *eB)
                    if len(poly) < 3:
                        continue
                A, C = _area_centroid(poly)
                if A <= 0:
                    continue
                if lo_ok:
                    chc, oc = (chs[i] + chs[i + 1]) / 2, (ofs[j] + ofs[j + 1]) / 2
                else:
                    chc, oc = al.station(C[0], C[1], guess=(chs[i] + chs[i + 1]) / 2)
                F = -q * A
                dist.add(chc, oc, F)
                tot += F; area += A; npts += 1
        comps.append({"name": name, "kind": "area", "from_offset": oL, "to_offset": oR, "pressure_kPa": q, "plan_area_m2": area,
                      "total_kN": tot, "points": npts, "inputs": recs})

    def line_load(name, o, w, recs):
        a, b = ch_range(o)
        n = max(1, math.ceil((b - a) / dc))
        tot = length = 0.0
        for i in range(n):
            c0, c1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            P0, P1 = al.point(c0, o)[:2], al.point(c1, o)[:2]
            L = math.hypot(P1[0] - P0[0], P1[1] - P0[1])
            F = -w * L
            dist.add((c0 + c1) / 2, o, F)
            tot += F; length += L
        comps.append({"name": name, "kind": "line", "offset": o, "w_kN_per_m": w, "length_m": length, "total_kN": tot, "points": n,
                      "ch_from": a, "ch_to": b, "inputs": recs})

    # surfacing
    t = v(D.get("surfacing_thickness"), "deck.surfacing_thickness")
    g = v(D.get("surfacing_density"), "deck.surfacing_density")
    cl = v(D.get("carriageway_left"), "deck.carriageway_left")
    cr = v(D.get("carriageway_right"), "deck.carriageway_right")
    cws = rd.rows(D.get("carriageways"), "deck.carriageways", required=False)
    if part in (None, "SDLp"):
        for c in cws or [{"left": cl, "right": cr}]:   # divided deck: surfacing on each carriageway only
            area_load("surfacing" + (f" {c.get('name')}" if cws else ""), c["left"], c["right"], g * t / 1000,
                      ["deck.surfacing_thickness", "deck.surfacing_density"] + (["deck.carriageways"] if cws else ["deck.carriageway_left", "deck.carriageway_right"]))
    # barriers
    groups = {}
    for b in D.get("barriers") or []:
        bid = b.get("id")
        # A20 opt-in: every barrier moves to the dead-load part, whatever ADR-048 would have made it
        groups[bid] = BARRIER_DEAD_PART if barrier_part == BARRIER_DEAD_PART else barrier_action(doc, b, rd)
        if part is not None and groups[bid] != part:
            continue
        w = v(b.get("weight"), f"deck.barriers[{bid}].weight")
        o = v(b.get("offset"), f"deck.barriers[{bid}].offset")
        line_load(f"barrier {bid}", o, w, [f"deck.barriers[{bid}].weight", f"deck.barriers[{bid}].offset"])
    # other SDL
    q = v(D.get("other_sdl"), "deck.other_sdl", required=False)
    not_applied = []
    if q and part in (None, "SDLp"):
        el = v(D.get("edge_left"), "deck.edge_left"); er = v(D.get("edge_right"), "deck.edge_right")
        area_load("other SDL", el, er, q, ["deck.other_sdl", "deck.edge_left", "deck.edge_right"])
    else:
        not_applied.append({"path": "deck.other_sdl", "tag": (D.get("other_sdl") or {}).get("tag"), "reason": "no value (not applied)"})
    # haunch concrete over the girders: permanent SDL along each girder (owner rule 2026-11-05, ADR-054), or the
    # dead-load case when the description opts in (A04: analysis.haunch_as_dead_load)
    if D.get("haunch_concrete") and part in (None, haunch_part):
        gby = {g["id"]: g for g in geo["girders"]}
        for i, r in enumerate(rd.rows(D["haunch_concrete"], "deck.haunch_concrete")):
            if r.get("w") is None:                     # Missing-Flagged row (girder listed, load not known): flagged, never assumed
                not_applied.append({"path": f"deck.haunch_concrete.rows[{i}]", "tag": "Missing-Flagged", "reason": f"haunch load of {r.get('girder')} not known (not applied)"})
                continue
            g = gby[r["girder"]]
            P0, P1 = (g["end_A"]["E"], g["end_A"]["N"]), (g["end_B"]["E"], g["end_B"]["N"])
            L = math.hypot(P1[0] - P0[0], P1[1] - P0[1]); n = max(1, math.ceil(L / dc))
            for k in range(n):
                f = (k + 0.5) / n
                ch, o = al.station(P0[0] + f * (P1[0] - P0[0]), P0[1] + f * (P1[1] - P0[1]), guess=g["midchord_station"][0])
                dist.add(ch, o, -r["w"] * L / n)
            used.append({"path": f"deck.haunch_concrete.rows[{i}]", "value": r, "tag": None, "status": None})
            comps.append({"name": f"haunch concrete {g['id']}", "kind": "line", "girder": g["id"], "w_kN_per_m": r["w"], "length_m": L, "total_kN": -r["w"] * L,
                          "points": n, "inputs": [f"deck.haunch_concrete.rows[{i}]"]})
    loads = dist.nodal()
    point_loads = list(dist.pts)
    total = sum(loads.values())
    return {"case": "SDL" if part is None else part, "part": part, "barrier_actions": groups, "kind": "permanent (characteristic, unfactored)", "loads": {k: (0.0, 0.0, f, 0.0, 0.0, 0.0) for k, f in loads.items()},
            "total_kN": total, "components": comps, "point_loads": point_loads, "inputs": used, "not_applied": not_applied, "points": len(dist.pts), "snapped_points": dist.snapped, "snap_max_m": dist.snap_max,
            "settings": {"dc_m": dc, "do_m": do, "tag": "Model"}, "provisional": rd.provisional}
