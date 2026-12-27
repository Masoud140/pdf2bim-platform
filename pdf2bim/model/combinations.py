"""AS 5100.2 load combinations and combined actions (stage P3c). kN, m.

    from pdf2bim.model.combinations import generate, combine, Register
    reg = Register(std, on={"DLc", "SDLp", ...})          # actions taking part; factors from the standards data
    G = generate(reg, options)                              # combination rows (port of the dashboard's genAll)
    C = combine(G["rows"], prim)                            # ULS / SLS envelopes of the primitives (port of rxCombine)

GENERATOR (as the dashboard Combos tab, src: base/... genAll, traffic modelling "one moving-load case per vehicle model"
— lane factors are applied inside the traffic envelope; the per-lane mode is not ported):
  ULS (a) 23.2 minimum strength and stability (A1 / A2 permanent factors); (b) PE + road (+ rail) traffic with
  companions (pedestrians, thermal 0/1, wind at the with-traffic speed); (c) PE + pedestrians + thermal; (d) minimum
  restraint; (e) collision with companion traffic; (f) barriers; (g) earth pressure from traffic; (h) earthquake;
  (i) water flow; (j) wind alone and with traffic; (k) thermal; transfer (19.2); SLS 23.4: one lead transient group
  with every subset of the others at the companion factors k1 (one other) / k2 (two or more).
  PE sets: "2" = all adverse / all relieving; "m" = also every mixed set.
  Wind directions: "s" = +-X, +-Y, +-Z each alone; "v" = one horizontal + vertical up / down; "a" = transverse x
  longitudinal (x vertical).
Rows: name, limit state, clause key, type, PE label, terms [(action id, factor)] (factors rounded to 1e-4 as the
dashboard; repeated ids summed; zero terms dropped). Wind actions carry a speed suffix: _U (ULS), _35 (with traffic),
_S (SLS).

EVALUATION (as rxCombine): every primitive is either static {"s": v} (factor x v) or an envelope {"max": a, "min": b}
(per response, the factor x max and factor x min are sorted into the row's upper and lower bound). A row's upper and
lower bounds update the limit state's max / min, with the governing row name. A term whose action has no primitive is
counted in "missing" and contributes nothing (the dashboard's rule; the platform reports it).

ALL FACTORS are code-extracted-UNVERIFIED standards entries (AS5100.2:load_factor:*, AS5100.2:combination:*)."""
import math
import numpy as np

# the dashboard's action register: (id, group), in register order (order fixes row order and names)
ACTIONS = [("DLc", "P"), ("DLs", "P"), ("DLt", "P"), ("SDLp", "P"), ("SDLr", "P"), ("SDLs", "P"), ("SOc", "P"), ("SOo", "P"), ("GW", "P"),
           ("BAL", "P"), ("TRN", "P"), ("PS", "P"), ("SCR", "P"), ("SET", "P"), ("BRG", "P"),
           ("M1600", "RT"), ("S1600", "RT"), ("HLP", "RT"), ("A160", "RT"), ("W80", "RT"), ("BRKR", "RT"), ("CENR", "RT"),
           ("LA300", "RL"), ("BRKT", "RL"), ("NOS", "RL"), ("CENT", "RL"), ("PED", "PD"), ("MRLH", "MR"), ("MRLV", "MR"),
           ("COLX", "CO"), ("COLY", "CO"), ("COLS", "CO"), ("DERA", "CO"), ("DERB", "CO"), ("BAR", "BA"), ("BARA", "BA"), ("BARD", "BA"), ("PBAR", "BA"),
           ("EPT", "EP"), ("EQX", "EQ"), ("EQY", "EQ"), ("FLH", "FL"), ("FLVU", "FL"), ("FLVD", "FL"), ("BUOY", "FL"),
           ("WX", "WN"), ("WY", "WN"), ("WZ", "WN"), ("TUW", "TH"), ("TUC", "TH"), ("TGP", "TH"), ("TGN", "TH")]
TYP = {"a": ("23.2", "Minimum strength and stability"), "b": ("23.3 (b)", "PE + road / rail traffic"), "c": ("23.3 (c)", "PE + pedestrian"),
       "d": ("23.3 (d)", "PE + minimum restraint"), "e": ("23.3 (e)", "PE + collision"), "f": ("23.3 (f)", "PE + barrier"),
       "g": ("23.3 (g)", "PE + earth pressure from traffic"), "h": ("23.3 (h)", "PE + earthquake"), "i": ("23.3 (i)", "PE + water flow"),
       "j": ("23.3 (j)", "PE + wind"), "k": ("23.3 (k)", "PE + thermal"), "t": ("19.2", "Transfer of prestress"), "s": ("23.4", "Serviceability")}
DEFAULTS = {"pm": "2", "wm": "s", "pw": True, "td": False, "cap": 20000}


class Register:
    """Actions taking part (`on`) and their factors (u: ULS adverse, b: ULS relieving, s: SLS) from the standards data."""

    def __init__(self, std, on):
        unknown = set(on) - {a for a, _ in ACTIONS}
        if unknown:
            raise ValueError(f"unknown action ids: {sorted(unknown)}")
        self.rows = []
        for aid, g in ACTIONS:
            v = std.get(f"AS5100.2:load_factor:{aid}").value
            self.rows.append({"id": aid, "g": g, "u": v["uls"], "b": v["uls_relieving"], "s": v["sls"], "on": aid in on})
        c = lambda k: std.get(f"AS5100.2:combination:{k}").value
        ab = c("min_strength_stability")
        self.A1, self.A2 = ab["max"], ab["min"]
        self.transfer = c("transfer")
        self.ped_with_traffic = c("pedestrian_with_road_traffic")
        sc = c("sls_companion")
        self.k1, self.k2 = sc["k1"], sc["k2"]
        self.rf = c("rail_with_wind")
        self.eq_orth = c("earthquake_orthogonal")
        self.by = {r["id"]: r for r in self.rows}
        self.std = std

    def on(self, aid):
        r = self.by.get(aid)
        return bool(r and r["on"])

    def reg(self, aid):
        r = self.by.get(aid)
        if r is None:
            r = next(x for x in self.rows if aid.startswith(x["id"] + "_"))
        return r


def _round4(f):
    return math.floor(f * 1e4 + 0.5) / 1e4              # JS Math.round(f * 1e4) / 1e4


def _st(t, p=None):
    return {"t": list(t), "p": p}


S0 = {"t": [], "p": None}


def _cross(*ls):
    out = [S0]
    for l in ls:
        out = [{"t": x["t"] + y["t"], "p": x["p"] or y["p"]} for x in out for y in l]
    return out


def _mul(ls, f):
    return [{"t": [(i, m * (f(i) if callable(f) else f)) for i, m in s["t"]], "p": s["p"]} for s in ls]


def _sgn(aid):
    return [_st([(aid, 1)]), _st([(aid, -1)])]


def _subs(n, k):
    out = []

    def r(s, c):
        if len(c) == k:
            out.append(c)
        else:
            for i in range(s, n):
                r(i + 1, c + [i])
    r(0, [])
    return out


def generate(reg, options=None):
    o = dict(DEFAULTS, k1=reg.k1, k2=reg.k2, rf=reg.rf)
    o.update(options or {})
    on, gU, gS = reg.on, (lambda i: reg.reg(i)["u"]), (lambda i: reg.reg(i)["s"])
    rows, cnt, seq, summ = [], {"ULS": 0, "SLS": 0}, {}, {}
    state = {"capped": False}

    def push(ls, col, sub, pe, terms):
        if cnt[ls] >= o["cap"]:
            state["capped"] = True
            return
        m = {}
        for i, f in terms:
            m[i] = m.get(i, 0) + f
        t = [(i, _round4(f)) for i, f in m.items()]
        t = [x for x in t if x[1] != 0]
        if not t:
            return
        cnt[ls] += 1
        k = ls + col
        seq[k] = seq.get(k, 0) + 1
        key = ls + "|" + col
        s = summ.setdefault(key, {"ls": ls, "col": col, "n": 0, "subs": []})
        s["n"] += 1
        if sub and sub not in s["subs"]:
            s["subs"].append(sub)
        rows.append({"name": f"{ls}-{col.upper()}-{seq[k]:04d}", "ls": ls, "col": col, "clause": TYP[col][0],
                     "type": TYP[col][1] + (" – " + sub if sub else ""), "pe": pe, "t": t})

    def run(ls, col, sub, sets):
        for s in sets:
            push(ls, col, sub, s["p"], s["t"])

    R = reg.rows

    def pe_sets(ls):
        P = [r for r in R if r["on"] and r["g"] == "P"]
        if not P:
            return [{"t": [], "p": "—"}]
        if ls == "SLS":
            return [{"t": [(r["id"], r["s"]) for r in P], "p": "PE"}]
        mx = {"t": [(r["id"], r["u"]) for r in P], "p": "PE max"}
        mn = {"t": [(r["id"], r["b"]) for r in P], "p": "PE min"}
        if o["pm"] != "m":
            return [mx, mn]
        acc = [[]]
        for r in P:                     # as the JS reduce: each existing set is followed by its two extensions
            acc = [y for x in acc for y in (x + [(r["id"], r["u"], 1)], x + [(r["id"], r["b"], 0)])]
        out, seen = [], set()
        for c in acc:
            k = ",".join(_js_num(x[1]) for x in c)
            if k in seen:
                continue
            seen.add(k)
            a1, a0 = all(x[2] for x in c), not any(x[2] for x in c)
            out.append({"t": [(x[0], x[1]) for x in c],
                        "p": "PE max" if a1 else "PE min" if a0 else "PE mixed (" + "+".join(x[0] for x in c if x[2]) + " max)"})
        return out

    def veh(aid):
        return [_st([(aid, 1)])]

    def road_states(withH):
        out = []
        for L in [x for x in ("M1600", "S1600", "HLP", "A160", "W80") if on(x)]:
            hz = [S0]
            if withH and L == "M1600":
                if on("BRKR"):
                    hz += _sgn("BRKR")
                if on("CENR"):
                    hz.append(_st([("CENR", 1)]))
            out += _cross(veh(L), hz)
        return out

    def rail_states(withH):
        if not on("LA300"):
            return []
        base = veh("LA300")
        if not withH:
            return base
        lo = [S0] + (_sgn("BRKT") if on("BRKT") else [])
        la = [S0] + (_sgn("NOS") if on("NOS") else []) + ([_st([("CENT", 1)])] if on("CENT") else [])
        return _cross(base, lo, la)

    comp_road = lambda: [s for L in ("M1600", "S1600") if on(L) for s in veh(L)]

    def wind_dirs(sx):
        H = [h for h in ("WX", "WY") if on(h)]
        z = on("WZ")
        pm = lambda i: [_st([(i + "_" + sx, 1)]), _st([(i + "_" + sx, -1)])]
        if o["wm"] == "s":
            return [s for i in H + (["WZ"] if z else []) for s in pm(i)]
        if o["wm"] == "a" and len(H) == 2:
            return _cross(pm("WY"), pm("WX"), pm("WZ") if z else [S0])
        hs = [[(h + "_" + sx, sg)] for h in H for sg in (1, -1)]
        if not hs:
            return [_st([("WZ_" + sx, 1)]), _st([("WZ_" + sx, -1)])] if z else []
        if z:
            return [_st(h + [("WZ_" + sx, sg)]) for h in hs for sg in (1, -1)]
        return [_st(h) for h in hs]

    def therm01():
        U = [S0] + [_st([(i, 1)]) for i in ("TUW", "TUC") if on(i)]
        G = [S0] + [_st([(i, 1)]) for i in ("TGP", "TGN") if on(i)]
        return _cross(U, G)

    def therm_k():
        U = [i for i in ("TUW", "TUC") if on(i)]
        G = [i for i in ("TGP", "TGN") if on(i)]
        if U and G:
            return [_st([(u, 1), (g, 1)]) for u in U for g in G]
        return [_st([(i, 1)]) for i in U + G]

    def eq_states():
        x, y = on("EQX"), on("EQY")
        if x and y:
            return [_st([(a, s1), (b, reg.eq_orth * s2)]) for a, b in (("EQX", "EQY"), ("EQY", "EQX")) for s1 in (1, -1) for s2 in (1, -1)]
        return (_sgn("EQX") if x else []) + (_sgn("EQY") if y else [])

    def fl_states():
        fl = (_sgn("FLH") if o["td"] else [_st([("FLH", 1)])]) if on("FLH") else [S0]
        lift = [_st([(i, 1)]) for i in ("FLVU", "FLVD") if on(i)]
        bu = [_st([("BUOY", 1)])] if on("BUOY") else [S0]
        return [s for s in _cross(fl, lift or [S0], bu) if s["t"]]

    P = pe_sets("ULS")
    # (a)
    Pa = [r for r in R if r["on"] and r["g"] == "P" and r["id"] in reg.A1]
    if Pa:
        push("ULS", "a", "", "PE (a) max", [(r["id"], reg.A1[r["id"]]) for r in Pa])
        lack = [r["id"] for r in Pa if r["id"] not in reg.A2]
        if lack:
            raise ValueError(f"combination (a): no relieving factor for {lack} in AS5100.2:combination:min_strength_stability (the dashboard would produce NaN)")
        push("ULS", "a", "", "PE (a) min", [(r["id"], reg.A2[r["id"]]) for r in Pa])
    T01, W35, WU, WS = therm01(), wind_dirs("35"), wind_dirs("U"), wind_dirs("S")
    # (b)
    rd = _mul(road_states(True), gU)
    rl = _mul(rail_states(True), gU)
    ped = [_st([("PED", reg.ped_with_traffic)])] if on("PED") and o["pw"] else [S0]
    run("ULS", "b", "road traffic", _cross(P, rd, ped, T01, W35 or [S0]))
    run("ULS", "b", "rail traffic", _cross(P, rl, T01, W35 or [S0]))
    # (c)
    if on("PED"):
        run("ULS", "c", "", _cross(P, [_st([("PED", gU("PED"))])], T01))
    # (d)
    run("ULS", "d", "", _cross(P, _mul((_sgn("MRLH") if on("MRLH") else []) + ([_st([("MRLV", 1)])] if on("MRLV") else []), gU)))
    # (e)
    CO = _mul((_sgn("COLX") if on("COLX") else []) + (_sgn("COLY") if on("COLY") else []) + [_st([(i, 1)]) for i in ("COLS", "DERA", "DERB") if on(i)], gU)
    cR, cT = comp_road(), rail_states(False)
    comp = [S0] + cR + cT
    if CO:
        run("ULS", "e", "", _cross(P, CO, comp, [S0, _st([("PED", 1)])] if on("PED") else [S0]))
    # (f) (g)
    run("ULS", "f", "", _cross(P, _mul([_st([(i, 1)]) for i in ("BAR", "BARA", "BARD", "PBAR") if on(i)], gU)))
    if on("EPT") and gU("EPT") > 0:
        run("ULS", "g", "", _cross(P, [_st([("EPT", gU("EPT"))])]))
    # (h)
    run("ULS", "h", "", _cross(P, eq_states()))
    # (i)
    FL = fl_states()
    if FL:
        run("ULS", "i", "", _cross(P, _mul(FL, gU), T01, comp))
    # (j)
    run("ULS", "j", "wind alone", _cross(P, WU))
    if W35 and cR:
        run("ULS", "j", "with road traffic", _cross(P, W35, cR))
    if W35 and cT:
        run("ULS", "j", "with rail traffic", _cross(P, W35, _mul(cT, o["rf"])))
    # (k)
    TK = _mul(therm_k(), gU)
    if TK:
        run("ULS", "k", "", _cross(P, TK, [S0] + cT))
    # transfer
    if on("DLc") and on("PS"):
        for f in reg.transfer["DLc"]:
            push("ULS", "t", "", "—", [("DLc", f), ("PS", reg.transfer["PS"])])
    # SLS
    PS_ = pe_sets("SLS")
    push("SLS", "s", "PE only", "PE", PS_[0]["t"])
    G = []
    trS = _mul(_cross(road_states(True), [_st([("PED", 1)])] if on("PED") and o["pw"] else [S0]) + rail_states(True), gS)
    if trS:
        G.append(("traffic", trS))
    elif on("PED"):
        G.append(("pedestrian", [_st([("PED", gS("PED"))])]))
    th = [s for s in T01 if s["t"]]
    if th:
        G.append(("thermal", _mul(th, gS)))
    if WS:
        G.append(("wind", _mul(WS, gS)))
    if FL:
        G.append(("water flow", _mul(FL, gS)))
    has_rail = lambda s: any(i.startswith("LA300") for i, _ in s["t"])
    for L, ls in G:
        O = [x for x in G if x[0] != L]
        for r in range(len(O) + 1):
            for ix in _subs(len(O), r):
                k = 1 if r == 0 else o["k1"] if r == 1 else o["k2"]
                oth = [O[i] for i in ix]
                parts = [ls] + [[{"t": [(i, m * (o["rf"] if (L == "wind" and n == "traffic" and has_rail(s)) else k)) for i, m in s["t"]], "p": None} for s in l2]
                                for n, l2 in oth]
                label = "lead " + L + ((" + k=" + _js_num(k) + " × " + ", ".join(x[0] for x in oth)) if oth else "")
                for s in _cross(PS_, *parts):
                    push("SLS", "s", label, "PE", s["t"])
    return {"rows": rows, "capped": state["capped"], "summary": list(summ.values()), "options": o}


def _js_num(x):
    """Number as JavaScript's String(x) prints it (for labels / keys)."""
    return str(int(x)) if float(x).is_integer() else repr(float(x))


def combine(rows, prim):
    """rows: generate()["rows"]; prim: {action id: {"s": v} | {"max": a, "min": b}} (numpy arrays, one value per
    response). Returns {"ULS": {...}, "SLS": {...}, "missing": {id: n terms}}; per limit state max, min (arrays),
    gmax, gmin (governing row names), n (rows)."""
    nq = len(next(iter(prim.values()))["s" if "s" in next(iter(prim.values())) else "max"])
    P = {k: ({"s": np.asarray(v["s"], float)} if "s" in v else {"max": np.asarray(v["max"], float), "min": np.asarray(v["min"], float)}) for k, v in prim.items()}
    out = {ls: {"max": np.full(nq, -np.inf), "min": np.full(nq, np.inf), "gmax": [None] * nq, "gmin": [None] * nq, "n": 0} for ls in ("ULS", "SLS")}
    miss = {}
    for r in rows:
        O = out.get(r["ls"])
        if O is None:
            continue
        lo = np.zeros(nq); hi = np.zeros(nq)
        for aid, f in r["t"]:
            p = P.get(aid)
            if p is None:
                miss[aid] = miss.get(aid, 0) + 1
                continue
            if "s" in p:
                v = f * p["s"]; lo += v; hi += v
            else:
                a, b = f * p["max"], f * p["min"]
                hi += np.where(a > b, a, b); lo += np.where(a > b, b, a)
        O["n"] += 1
        up = hi > O["max"]; dn = lo < O["min"]
        O["max"] = np.where(up, hi, O["max"]); O["min"] = np.where(dn, lo, O["min"])
        for i in np.nonzero(up)[0]:
            O["gmax"][i] = r["name"]
        for i in np.nonzero(dn)[0]:
            O["gmin"][i] = r["name"]
    out["missing"] = miss
    return out


# ----------------------------------------------------------------------------------------------------------------
# platform: every P3c case on one response set, mapped to the register actions (as the dashboard's rxPrim)
SOIL_ACTIONS = ("SOo", "SOc")


def _add_loads(a, b):
    """Sum two nodal load dicts {node: (fx, fy, fz, mx, my, mz)} componentwise."""
    out = {k: tuple(v) for k, v in a.items()}
    for k, v in b.items():
        out[k] = tuple(x + y for x, y in zip(out.get(k, (0.0,) * len(v)), v))
    return out


def primitives(doc, geo, S, mdl, std, allow_proposed=False, soil_action="SOo", traffic_kw=None, eq_kw=None):
    """All P3c load cases evaluated on the response set of pdf2bim.model.responses, as combination primitives.
    Returns {"prim": {action id: {"s"} | {"max","min"}}, "names": response names, "sources": {id: text}, "not_combined":
    [(id, why)], "provisional": [...]}. soil_action: the register action that carries the earth pressure case (SOo
    other fills / SOc controlled fill) — the fill category is not in the bridge description: a provisional input."""
    from .responses import ResponseSet
    from .loads import (sdl_case, haunch_as_dead_load, HAUNCH_DEAD_PART,
                        barrier_as_dead_load, BARRIER_DEAD_PART)
    from .horizontal import horizontal_cases
    from .thermal import thermal_cases
    from .wind import wind_cases
    from .earthquake import earthquake_rsa
    from .traffic import traffic_envelope, Influence
    from ..description import Reader
    if soil_action not in SOIL_ACTIONS:
        raise ValueError(f"soil_action {soil_action!r}: one of {SOIL_ACTIONS}")
    RS = ResponseSet(mdl)
    st = lambda **kw: RS.static(**kw)
    P, src, prov, notc = {}, {}, [], []
    # A04 (opt-in, default off): the haunch concrete with the dead load at 1.2 instead of permanent SDL at 2.0.
    # Which of the two the design report uses is the designer's definition; the platform can be run either way.
    hdl = haunch_as_dead_load(doc)
    hp = HAUNCH_DEAD_PART if hdl else "SDLp"
    # A20 (opt-in, default off): the barriers with the dead load at 1.2 instead of SDLs 1.4 / SDLp 2.0. Same
    # reasoning as A04 — the engineer's ASBD export factors the barrier at 1.2; which is right is his definition.
    bdl = barrier_as_dead_load(doc)
    bp = BARRIER_DEAD_PART if bdl else None
    dead_extra, dead_why = {}, []
    if hdl:
        CH = sdl_case(doc, geo, mdl, allow_proposed=allow_proposed, part=HAUNCH_DEAD_PART, haunch_part=hp,
                      barrier_part=bp)
        dead_extra = _add_loads(dead_extra, CH["loads"])
        dead_why.append(f"haunch concrete ({CH['total_kN']:,.0f} kN, analysis.haunch_as_dead_load: A04 opt-in, out of SDLp)")
        notc.append({"item": "haunch concrete", "note": "carried with the dead load at its dead-load factor, not as "
                     "permanent SDL (ADR-054 default): analysis.haunch_as_dead_load is true in this description"})
    if bdl:
        CB = sdl_case(doc, geo, mdl, allow_proposed=allow_proposed, part=BARRIER_DEAD_PART, haunch_part=hp,
                      barrier_part=bp)
        dead_extra = _add_loads(dead_extra, CB["loads"])
        dead_why.append(f"barriers ({CB['total_kN']:,.0f} kN, analysis.barrier_as_dead_load: A20 opt-in, out of SDL)")
        notc.append({"item": "barriers", "note": "carried with the dead load at its dead-load factor, not as SDLs / "
                     "SDLp (ADR-048 default): analysis.barrier_as_dead_load is true in this description"})
    if dead_extra:
        P["DLc"] = {"s": st(gravity=(0.0, 0.0, -1.0), loads=dead_extra)}
        src["DLc"] = "self weight of every member (integrated model) + " + " + ".join(dead_why)
    else:
        P["DLc"] = {"s": st(gravity=(0.0, 0.0, -1.0))}; src["DLc"] = "self weight of every member (integrated model)"
    C = sdl_case(doc, geo, mdl, allow_proposed=allow_proposed, part="SDLp", haunch_part=hp, barrier_part=bp)
    P["SDLp"] = {"s": st(loads=C["loads"])}
    known = sorted(k for k, a_ in C["barrier_actions"].items() if a_ == "SDLs")
    src["SDLp"] = ("SDL case: surfacing, other SDL"
                   + ("" if bdl else " and barriers whose weight is not accurately known")
                   + ("" if hdl else ", and the haunch concrete (ADR-054)")
                   + ("" if bdl or not C["barrier_actions"] else
                      f" (barriers {', '.join(sorted(set(C['barrier_actions']) - set(known)))})"))
    if known:   # barriers with drawing weights: SDL special case permanent (owner rule, ADR-048)
        CS = sdl_case(doc, geo, mdl, allow_proposed=allow_proposed, part="SDLs")
        P["SDLs"] = {"s": st(loads=CS["loads"])}; src["SDLs"] = f"SDL special case: barriers with accurately known weight ({', '.join(known)})"
    H = horizontal_cases(doc, geo, mdl, std, allow_proposed=allow_proposed)
    hc = {k: st(loads=v["loads"]) for k, v in H["cases"].items()}
    P[soil_action] = {"s": hc["EP"]}; src[soil_action] = "earth pressure on both headstocks (EP)"
    prov.append({"path": "loads (earth pressure fill category)", "value": soil_action, "author": "AI", "decision": None,
                 "reason": "fill category (controlled fill SOc / other SOo) not in the description; SOo has the larger ULS factor and the smaller relieving factor"})
    z = np.zeros(len(RS.names))
    ept = [hc[k] for k in sorted(hc) if k.startswith("EPT")]          # one surcharge case per abutment (none behind a pier)
    P["EPT"] = {"max": np.maximum.reduce(ept + [z]), "min": np.minimum.reduce(ept + [z]), "parts": ept + [z]}
    src["EPT"] = "traffic surcharge behind A or behind B (envelope with zero)"
    P["BRKR"] = {"s": hc["BRKp"]}; src["BRKR"] = "braking toward B (negative factor = toward A)"
    P["CENR"] = {"s": hc["CEN"]}; src["CENR"] = "centrifugal, outward"
    T = thermal_cases(doc, geo, S, mdl, allow_proposed=allow_proposed)
    for aid, cid in (("TUW", "TU+"), ("TUC", "TU-"), ("TGP", "TGP"), ("TGN", "TGN"), ("SCR", "SCR")):
        if cid in T["cases"]:
            P[aid] = {"s": st(imposed=T["cases"][cid]["imposed"])}; src[aid] = f"thermal case {cid}"
    W = wind_cases(doc, geo, S, mdl, allow_proposed=allow_proposed)
    wc = {k: st(loads=v["loads"]) for k, v in W["cases"].items()}
    r35, rS = W["scale"]["with_traffic"], W["scale"]["sls"]
    for sx, r in (("U", 1.0), ("35", r35), ("S", rS)):
        P["WX_" + sx] = {"s": wc["WL+"] * r}
        P["WY_" + sx] = {"s": wc["WT+"] * r + (wc["WTV+"] if sx == "35" else 0.0)}
        P["WZ_" + sx] = {"max": np.maximum(wc["WVU+"], wc["WVU-"]) * r, "min": np.minimum(wc["WVU+"], wc["WVU-"]) * r, "parts": [wc["WVU+"] * r, wc["WVU-"] * r]}
    src["WX"] = "WL+ (x (V/V_uls)^2 at the with-traffic / SLS speeds)"; src["WY"] = "WT+ (+ WTV+ with traffic)"; src["WZ"] = "uplift WVU+ / WVU- envelope"
    Q = earthquake_rsa(doc, geo, mdl, std, sdl_loads=C["loads"], allow_proposed=allow_proposed, **(eq_kw or {}))
    if Q["names"] != RS.names:
        raise ValueError("earthquake responses and the response set differ")
    P["EQX"] = {"max": Q["resp"]["L"]["R"], "min": -Q["resp"]["L"]["R"], "eq": (Q, "L")}; P["EQY"] = {"max": Q["resp"]["T"]["R"], "min": -Q["resp"]["T"]["R"], "eq": (Q, "T")}
    src["EQX"] = "RSA, longitudinal direction alone"; src["EQY"] = "RSA, transverse direction alone"
    Tr = traffic_envelope(doc, geo, mdl, std, allow_proposed=allow_proposed, inf=Influence(mdl, responses=RS), **(traffic_kw or {}))
    for mn, e in Tr["env"].items():
        P[mn] = {"max": e["max"], "min": e["min"], "state": (Tr, mn)}; src[mn] = f"{mn} moving-load envelope (DLA, lane factors)"
    rd = Reader(doc, allow_proposed)
    Ld = doc.get("loads") or {}
    for key, aid in (("pedestrian", "PED"), ("flood", "FLH"), ("collision", "COLX")):
        rec = Ld.get(key)
        if rec is None or (isinstance(rec, dict) and rec.get("value") is None and "rows" not in rec):
            notc.append((aid, f"loads.{key}: {(rec or {}).get('tag', 'absent')} — not analysed, not combined"))
    return {"prim": P, "names": RS.names, "meta": RS.meta, "sources": src, "not_combined": notc,
            "provisional": rd.provisional + prov + list(H.get("provisional") or []) + list(W.get("provisional") or []) + list(Q.get("provisional") or [])
                           + list(Tr.get("provisional") or []) + list(T.get("provisional") or []) + list(C.get("provisional") or []),
            "cases": {"horizontal": H, "thermal": T, "wind": W, "earthquake": Q, "traffic": Tr, "sdl": C}, "response_set": RS}


def available_actions(prim):
    """Register actions that have a primitive (wind ids without the speed suffix)."""
    return {k.split("_")[0] if k.split("_")[0] in ("WX", "WY", "WZ") else k for k in prim}


def concurrent_row(prim, row, i, which="max"):
    """Concurrent response vector of combination row `row` at the extreme `which` ("max" / "min") of response i (P4.2):
    the same terms as combine(), with each envelope term replaced by ONE admissible state whose value at i is the one
    combine() took: traffic -> the rebuilt vehicle / lane state (traffic.governing_state); "parts" envelopes (vertical
    wind, surcharge) -> the part that governs at i; earthquake ("eq") -> the most probable concurrent responses from the
    CQC covariance (P4.3, earthquake.concurrent); any other envelope ("unsigned") -> sign x the envelope vector itself,
    flagged: not a concurrent state. Returns {"v": vector, "flags": [...], "terms": [(id, f, how)]}.
    v[i] equals the envelope value of the row at i."""
    from .traffic import governing_state, concurrent
    nq = None
    v, flags, how = None, [], []
    for aid, f in row["t"]:
        p = prim.get(aid)
        if p is None:
            how.append((aid, f, "missing")); continue
        if "s" in p:
            x = f * np.asarray(p["s"], float); how.append((aid, f, "static"))
        else:
            a, b = f * p["max"][i], f * p["min"][i]
            hi_from_max = a > b                       # as combine(): the upper bound takes the larger
            take_max = hi_from_max if which == "max" else not hi_from_max
            side = "max" if take_max else "min"
            if "state" in p:
                T, mn = p["state"]
                st = governing_state(T, mn, i, 1 if take_max else -1)
                x = f * concurrent(T, st); how.append((aid, f, f"traffic state ({side})"))
            elif "eq" in p:
                from .earthquake import concurrent as eq_concurrent
                Q_, d_ = p["eq"]
                x = f * eq_concurrent(Q_, d_, i, 1.0 if take_max else -1.0); how.append((aid, f, f"earthquake most probable concurrent ({side})"))
            elif "parts" in p:
                vals = [q[i] for q in p["parts"]]
                k = int(np.argmax(vals)) if take_max else int(np.argmin(vals))
                x = f * np.asarray(p["parts"][k], float); how.append((aid, f, f"part {k} ({side})"))
            else:
                x = f * np.asarray(p[side], float)
                how.append((aid, f, f"envelope {side}" + (" (unsigned: not concurrent)" if p.get("unsigned") else " (no state)")))
                flags.append(f"{aid}: envelope used, not a concurrent state")
        v = x if v is None else v + x
    return {"v": v if v is not None else 0.0, "flags": flags, "terms": how}


def combined_actions(doc, geo, S, mdl, std, allow_proposed=False, options=None, on=None, **kw):
    """Primitives + generated rows + ULS / SLS envelopes. on: the actions taking part (default: every action with a
    primitive). Returns the envelopes with the governing rows, the rows, the response names and the flags."""
    Pr = primitives(doc, geo, S, mdl, std, allow_proposed=allow_proposed, **kw)
    on = set(on) if on is not None else available_actions(Pr["prim"])
    reg = Register(std, on)
    G = generate(reg, options)
    Cb = combine(G["rows"], Pr["prim"])
    dedup = []
    for p in Pr["provisional"]:
        if p not in dedup:
            dedup.append(p)
    return {"case": "AS 5100.2 combined actions", "kind": "ULS / SLS envelopes of the P3c load cases", "names": Pr["names"], "envelopes": Cb,
            "rows": G["rows"], "capped": G["capped"], "on": sorted(on), "options": G["options"], "sources": Pr["sources"],
            "not_combined": Pr["not_combined"], "missing_terms": Cb["missing"], "standards_status": std.result_status(), "standards_used": std.usage(),
            "provisional": dedup, "primitives": Pr}


def _abs_gov(E, i):
    """(|value|, signed value, governing row) of the larger of max / min at response i."""
    a, b = E["max"][i], E["min"][i]
    return (abs(a), a, E["gmax"][i]) if abs(a) >= abs(b) else (abs(b), b, E["gmin"][i])


def schedule(CA):
    """Combined-action schedule from combined_actions(): per bearing, pile, girder line and sill, the ULS / SLS extremes
    with the governing rows (and positions). Values only — no capacity check, nothing design-approved."""
    names, Env = CA["names"], CA["envelopes"]
    meta = CA["primitives"]["meta"]
    ix = {n: i for i, n in enumerate(names)}
    out = {"bearings": {}, "piles": {}, "girders": {}, "sills": {}}
    for ls in ("ULS", "SLS"):
        E = Env[ls]
        for n, i in ix.items():
            if n[0] == "BL":
                d = out["bearings"].setdefault(n[1], {}).setdefault(ls, {})
                d[n[2]] = {"max": float(E["max"][i]), "gmax": E["gmax"][i], "min": float(E["min"][i]), "gmin": E["gmin"][i]}
            elif n[0] == "P" and n[2][:-1] in ("Ml", "Mt", "N") and n[2][-1] in "12":
                d = out["piles"].setdefault(n[1][0], {}).setdefault(ls, {})
                q = n[2][:-1]
                if q == "N":
                    cur = d.setdefault("N", {"max": -np.inf, "gmax": None, "min": np.inf, "gmin": None})
                    if E["max"][i] > cur["max"]:
                        cur["max"], cur["gmax"] = float(E["max"][i]), E["gmax"][i]
                    if E["min"][i] < cur["min"]:
                        cur["min"], cur["gmin"] = float(E["min"][i]), E["gmin"][i]
                    # BOTH readings, never one (ADR-100, T20). `max` is the maximum over every element of the
                    # pile and under gravity sits at the TOE, which carries the whole shaft's own weight;
                    # `head_max` is the reading at the pile HEAD, which is what drawing 0201 table 1 is stated
                    # at (ADR-094) and therefore what a comparison row against it must use. They are recorded
                    # side by side so a consumer must CHOOSE, and `head_z` says which level the head reading
                    # was taken at, so the choice can be audited. Where the response set carries no level for
                    # this element the head reading is left absent rather than defaulted to the maximum: a
                    # consumer that cannot tell the two apart must refuse the row, not print the flattering one.
                    z = meta.get(("P", n[1]), {}).get("z")
                    if z is not None and n[2] == "N1":
                        top = max(float(z[0]), float(z[1]))
                        if cur.get("head_z") is None or top > cur["head_z"]:
                            cur["head_z"] = top
                            cur["head_max"], cur["head_gmax"] = float(E["max"][i]), E["gmax"][i]
                            cur["head_min"], cur["head_gmin"] = float(E["min"][i]), E["gmin"][i]
                            cur["head_element"] = n[1][1]
                else:
                    a, v, g = _abs_gov(E, i)
                    if a > d.get(q, {"abs": -1})["abs"]:
                        d[q] = {"abs": float(a), "value": float(v), "gov": g, "element": n[1][1], "end": int(n[2][-1])}
            elif n[0] == "G":
                line, eid = n[1]; q = n[2][0]; end = int(n[2][1])
                ch = meta[("G", n[1])]["ch"][end - 1]
                d = out["girders"].setdefault(line, {}).setdefault(ls, {})
                if q == "M":
                    for k, val, g, better in (("M_sag", E["max"][i], E["gmax"][i], lambda x, y: x > y), ("M_hog", E["min"][i], E["gmin"][i], lambda x, y: x < y)):
                        if k not in d or better(val, d[k]["value"]):
                            d[k] = {"value": float(val), "gov": g, "ch": ch, "element": eid}
                else:
                    a, v, g = _abs_gov(E, i)
                    k = {"V": "V", "T": "T", "N": "N"}[q]
                    if a > d.get(k, {"abs": -1})["abs"]:
                        d[k] = {"abs": float(a), "value": float(v), "gov": g, "ch": ch, "element": eid}
            elif n[0] == "HS":
                sid, eid = n[1]; q = n[2][:-1]; end = int(n[2][-1])
                s_ = meta[("HS", n[1])]["s"][end - 1]
                d = out["sills"].setdefault(sid, {}).setdefault(ls, {})
                if q in ("My", "Mz"):
                    for k, val, g, better in ((q + "_max", E["max"][i], E["gmax"][i], lambda x, y: x > y), (q + "_min", E["min"][i], E["gmin"][i], lambda x, y: x < y)):
                        if k not in d or better(val, d[k]["value"]):
                            d[k] = {"value": float(val), "gov": g, "s": s_, "element": eid}
                else:
                    a, v, g = _abs_gov(E, i)
                    if a > d.get(q, {"abs": -1})["abs"]:
                        d[q] = {"abs": float(a), "value": float(v), "gov": g, "s": s_, "element": eid}
    out["uplift"] = sorted(b for b, d in out["bearings"].items() if min(d["ULS"]["v"]["min"], d["SLS"]["v"]["min"]) < 0)
    return out


def concurrent_schedule(CA, ls="ULS"):
    """Concurrent actions (P4.2) at the governing extremes of the schedule, for limit state ls: bearings (v max / min ->
    tr, lon), girders (M sag / hog -> V, T at the same section), piles (largest |Ml| and |Mt| -> the other moment, N and
    the concurrent resultant; N max -> Ml, Mt), sills (My max / min -> Vz, Mz, T). Each item records the governing row,
    the check value (concurrent value of the governing response = envelope value) and flags (earthquake terms are not
    concurrent states until P4.3)."""
    names, E = CA["names"], CA["envelopes"][ls]
    prim = CA["primitives"]["prim"]
    ix = {n: i for i, n in enumerate(names)}
    rows = {r["name"]: r for r in CA["rows"]}
    cache = {}

    def conc(i, which):
        g = E["g" + which][i]
        key = (g, i, which)
        if key not in cache:
            cache[key] = concurrent_row(prim, rows[g], i, which)
        c = cache[key]
        return g, c["v"], c["flags"], c["terms"]

    def item(i, which, others):
        g, v, fl, terms = conc(i, which)
        d = {"value": float(E[which][i]), "row": g, "check": float(v[i]), "flags": fl, "terms": [list(t) for t in terms]}
        for lab, j in others.items():
            d[lab] = float(v[j])
        return d, v

    out = {"limit_state": ls, "bearings": {}, "girders": {}, "piles": {}, "sills": {}}
    for b in sorted({n[1] for n in names if n[0] == "BL"}):
        i = ix[("BL", b, "v")]
        oth = {"tr": ix[("BL", b, "tr")], "lon": ix[("BL", b, "lon")]}
        out["bearings"][b] = {w: item(i, w, oth)[0] for w in ("max", "min")}
    for line in sorted({n[1][0] for n in names if n[0] == "G"}):
        G = [(n, i) for n, i in ix.items() if n[0] == "G" and n[1][0] == line and n[2][0] == "M"]
        res = {}
        for lab, w, pick in (("M_sag", "max", max), ("M_hog", "min", min)):
            n, i = pick(G, key=lambda x: E[w][x[1]])
            end = n[2][1]
            d, _ = item(i, w, {"V": ix[n[:2] + ("V" + end,)], "T": ix[n[:2] + ("T" + end,)], "N": ix[n[:2] + ("N" + end,)]})
            d.update({"element": n[1][1], "end": int(end), "ch": CA["primitives"]["meta"][n[:2]]["ch"][int(end) - 1]})
            res[lab] = d
        out["girders"][line] = res
    for pid in sorted({n[1][0] for n in names if n[0] == "P"}):
        rows_ = {q: [(n, i) for n, i in ix.items() if n[0] == "P" and n[1][0] == pid and n[2][:-1] == q and n[2][-1] in "12"] for q in ("Ml", "Mt", "N")}
        res = {}
        for q in ("Ml", "Mt"):
            n, i = max(rows_[q], key=lambda x: max(abs(E["max"][x[1]]), abs(E["min"][x[1]])))
            w = "max" if abs(E["max"][i]) >= abs(E["min"][i]) else "min"
            end = n[2][-1]
            d, v = item(i, w, {"Ml": ix[n[:2] + ("Ml" + end,)], "Mt": ix[n[:2] + ("Mt" + end,)], "N": ix[n[:2] + ("N" + end,)]})
            d.update({"element": n[1][1], "end": int(end), "resultant": float(math.hypot(d["Ml"], d["Mt"]))})
            res["max |" + q + "|"] = d
        n, i = max(rows_["N"], key=lambda x: E["max"][x[1]])
        end = n[2][-1]
        d, _ = item(i, "max", {"Ml": ix[n[:2] + ("Ml" + end,)], "Mt": ix[n[:2] + ("Mt" + end,)]})
        d.update({"element": n[1][1], "end": int(end)})
        res["N max"] = d
        amp = lambda q: max(max(abs(E["max"][j]), abs(E["min"][j])) for _, j in rows_[q])
        res["bound"] = float(math.hypot(amp("Ml"), amp("Mt")))
        out["piles"][pid] = res
    for sid in sorted({n[1][0] for n in names if n[0] == "HS"}):
        H = [(n, i) for n, i in ix.items() if n[0] == "HS" and n[1][0] == sid and n[2][:-1] == "My"]
        res = {}
        for lab, w, pick in (("My_max", "max", max), ("My_min", "min", min)):
            n, i = pick(H, key=lambda x: E[w][x[1]])
            end = n[2][-1]
            d, _ = item(i, w, {"Vz": ix[n[:2] + ("Vz" + end,)], "Mz": ix[n[:2] + ("Mz" + end,)], "T": ix[n[:2] + ("T" + end,)]})
            d.update({"element": n[1][1], "end": int(end), "s": CA["primitives"]["meta"][n[:2]]["s"][int(end) - 1]})
            res[lab] = d
        out["sills"][sid] = res
    return out


def eq_resultant(prim, row, i1, i2, n_theta=1440):
    """Largest resultant sqrt(a^2 + b^2) of the response pair (i1, i2) over combination row `row` when its earthquake
    terms range over their CQC response ellipses (Menun-Der): max over unit u of u.s0 + sum_d |f_d| sqrt(u' S_d u),
    s0 = the static terms of the row, S_d = the 2 x 2 CQC covariance of the pair in direction d. Returns None if the row
    has an envelope term other than earthquake (no ellipse defined). Exact up to the angle grid (n_theta)."""
    from .earthquake import covariance
    s0 = np.zeros(2)
    ell = []
    for aid, f in row["t"]:
        p = prim.get(aid)
        if p is None:
            continue
        if "s" in p:
            s0 += f * np.array([p["s"][i1], p["s"][i2]])
        elif "eq" in p:
            Q_, d_ = p["eq"]
            c11, c22, c12 = covariance(Q_, d_, i1, i1), covariance(Q_, d_, i2, i2), covariance(Q_, d_, i1, i2)
            ell.append((abs(f), np.array([[c11, c12], [c12, c22]])))
        else:
            return None
    th = np.linspace(0, 2 * np.pi, n_theta, endpoint=False)
    U = np.stack([np.cos(th), np.sin(th)], 1)
    h = U @ s0
    for af, Sg in ell:
        h = h + af * np.sqrt(np.maximum(np.einsum("ni,ij,nj->n", U, Sg, U), 0))
    k = int(np.argmax(h))
    return {"resultant": float(h[k]), "direction": U[k].tolist(), "static": s0.tolist()}


def pile_eq_resultants(CA, ls="ULS"):
    """Per pile: the largest earthquake-ellipse resultant of (Ml, Mt) over every row with earthquake terms and every
    element end (row, element end); the sqrt bound of the separate envelopes of the rows WITHOUT earthquake
    (non_eq_bound); resultant_upper = the larger of the two — an upper bound of the pile moment resultant over all rows
    (exact for the earthquake rows, conservative for the others); and the sqrt bound of the full envelopes ("bound")."""
    names, E = CA["names"], CA["envelopes"][ls]
    prim = CA["primitives"]["prim"]
    ix = {n: i for i, n in enumerate(names)}
    eqrows = [r for r in CA["rows"] if r["ls"] == ls and any(a in prim and "eq" in prim[a] for a, _ in r["t"])]
    other = [r for r in CA["rows"] if r["ls"] == ls and r not in eqrows]
    En = combine(other, prim)[ls] if other else None      # envelopes of the rows without earthquake
    out = {}
    for pid in sorted({n[1][0] for n in names if n[0] == "P"}):
        ends = [(n[:2], n[2][-1]) for n in names if n[0] == "P" and n[1][0] == pid and n[2][:2] == "Ml"]
        best = None
        for key, end in ends:
            i1, i2 = ix[key + ("Ml" + end,)], ix[key + ("Mt" + end,)]
            for r in eqrows:
                z = eq_resultant(prim, r, i1, i2)
                if z and (best is None or z["resultant"] > best["resultant"]):
                    best = dict(z, row=r["name"], element=key[1][1], end=int(end))
        amp = lambda q, EE: max(max(abs(EE["max"][ix[n]]), abs(EE["min"][ix[n]])) for n in names if n[0] == "P" and n[1][0] == pid and n[2][:-1] == q and n[2][-1] in "12")
        ne = math.hypot(amp("Ml", En), amp("Mt", En)) if En else 0.0
        out[pid] = {"ellipse": best, "bound": float(math.hypot(amp("Ml", E), amp("Mt", E))), "non_eq_bound": float(ne),
                    "resultant_upper": float(max(best["resultant"] if best else 0.0, ne))}
    return out
