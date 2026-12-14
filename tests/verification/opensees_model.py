"""Convert a pdf2bim solver Model (pdf2bim/model/solver.py) into an independent OpenSees domain (ADR-087) — test and
verification use only, never imported by the platform.  `pip install openseespy` (see requirements-dev.txt).

LICENCE: OpenSees is the University of California, Berkeley's. Free for internal and research use; commercial
REDISTRIBUTION needs a UC licence. It is a development / test dependency only and is never shipped with the platform
or imported by anything under pdf2bim/.

Mapping — no axis remapping. OpenSees is coordinate-system agnostic, so our (x, y, z) with Z up is used as it stands:
- Local axes: geomTransf Linear with vecxz = our local z. OpenSees then takes local y = z x x, which is our y, so its
  Iy / Iz are ours unchanged (Iy = vertical bending) and Avy / Avz pair with Iz / Iy as our Asy / Asz do. The local
  axes are recomputed here from the node coordinates, not imported from the solver, so an error in solver.axes would
  show up rather than cancel.
- Rigid end offsets (off) -> geomTransf '-jntOffset'. MIDAS's own behaviour, inside the transformation: no stiff dummy
  members, so nothing is added to the model and nothing is ill-conditioned (the PyNite conversion needs sized rigid
  arms and loses 1e-5 .. 7 % to them).
- End releases (rel; local dofs 4 / 10 = My at i / j, 5 / 11 = Mz) -> '-releasey' / '-releasez' codes 1 / 2 / 3.
- Elastic links -> twoNodeLink with '-orient' (link axes x, y) and '-shearDist' (dry, drz), so the shear springs act at
  a fraction of the length from n1 and couple with the end rotations, as the solver and MIDAS.
- Nodal springs -> zeroLength from a fixed twin node at the same point, one Elastic material per global dof.
- Fixed dofs -> ops.fix (our dof order is OpenSees's).
- Self weight w (kN/m along `gvec`) -> eleLoad -beamUniform in local axes, q = R (gvec w).
- Shear: elasticBeamColumn (Euler-Bernoulli) by default; timoshenko=True uses ElasticTimoshenkoBeam with Avy = Asy and
  Avz = Asz, which checks the solver's shear terms as well. PyNite cannot: it has no shear deformation.

Units are the solver's (kN, m). Node coordinates are shifted to the first node, because survey coordinates (~1e6 m)
cost the solve its precision.
"""
import copy

import numpy as np
import openseespy.opensees as ops

DOF = 6


def local_axes(p1, p2):
    """Local axes as rows (x, y, z), the solver's convention, reimplemented here: local x = n1 -> n2,
    y = Z x x (horizontal), z = x x y (up); for a vertical member y = global Y."""
    x = np.asarray(p2, float) - np.asarray(p1, float)
    L = float(np.linalg.norm(x))
    if L <= 0:
        raise ValueError("zero-length element")
    x = x / L
    Z = np.array([0.0, 0.0, 1.0])
    if np.linalg.norm(np.cross(x, Z)) < 1e-6:
        y = np.array([0.0, 1.0, 0.0]); z = np.cross(x, y); z /= np.linalg.norm(z); y = np.cross(z, x)
    else:
        y = np.cross(Z, x); y /= np.linalg.norm(y); z = np.cross(x, y)
    return L, np.array([x, y, z])


def link_axes(m, l):
    """Link axes and the shear fractions, as solver.Model.solve: returns (R rows x/y/z, shearDist or None)."""
    p1, p2 = m.nodes[l["n1"]], m.nodes[l["n2"]]
    Ll = float(np.linalg.norm(p2 - p1))
    if l["R"] is not None or Ll == 0:
        if Ll > 1e-9 and l["R"] is None:
            raise ValueError("link with no axes between separate nodes")
        return (l["R"] if l["R"] is not None else np.eye(3)), None
    x = (p2 - p1) / Ll
    b = np.radians(l["beta"] or 0.0)
    if np.hypot(x[0], x[1]) < 1e-6:
        z0 = np.array([np.cos(b), np.sin(b), 0.0]); y = np.cross(z0, x); y /= np.linalg.norm(y); z = np.cross(x, y)
    else:
        y0 = np.cross([0, 0, 1.0], x); y0 /= np.linalg.norm(y0); z1 = np.cross(x, y0)
        y = np.cos(b) * y0 + np.sin(b) * z1; z = np.cross(x, y)
    return np.array([x, y, z]), (float(l["dry"]), float(l["drz"]))


def _ends(m, b):
    off = b.get("off")
    o1, o2 = (np.zeros(3), np.zeros(3)) if off is None else (np.asarray(off[0], float), np.asarray(off[1], float))
    return off, o1, o2


def build(m, loads=None, gravity=True, gvec=(0.0, 0.0, -1.0), timoshenko=False, lumped_mass=None, cmass=False,
          g=9.80665, offset_mode="jnt"):
    """Build the OpenSees domain. Returns {'tag', 'gnd', 'ele', 'x0'}: our node id -> OpenSees tag, spring node ->
    ground twin tag, beam id -> element tag, and the coordinate shift. lumped_mass: {our node: translational mass (t)}
    added with ops.mass; cmass: give the beams their consistent mass (mu = w / g) for an eigen run.

    offset_mode: how rigid end offsets are carried.
      'jnt'  -> geomTransf '-jntOffset'. Exact, nothing added to the model, but ElasticTimoshenkoBeam IGNORES the
                rigid-arm kinematics of it (it shortens the element and leaves the arm out: a cantilever with axial
                offsets then returns the short-span deflection with no arm rotation term). So 'jnt' is for
                elasticBeamColumn only, and build() refuses the combination rather than return a wrong answer.
      'arms' -> an extra node at node + o joined by a stiff member, sized from its length so its axial, shear and
                torsional stiffness are 1e6 x the stiffest link or spring (absolute 'very stiff' sections
                ill-condition the solve). Works with either element; costs a little accuracy."""
    ops.wipe()
    ops.model("basic", "-ndm", 3, "-ndf", DOF)
    ids = sorted(m.nodes)
    tag = {n: i + 1 for i, n in enumerate(ids)}
    x0 = np.asarray(m.nodes[ids[0]], float).copy()
    for n in ids:
        p = np.asarray(m.nodes[n], float) - x0
        ops.node(tag[n], float(p[0]), float(p[1]), float(p[2]))
    for n, ds in m.fixed.items():
        fl = [0] * DOF
        for d in ds:
            fl[d] = 1
        ops.fix(tag[n], *fl)
    c = {"t": 0, "e": 0, "m": 0}

    def nt(k):
        c[k] += 1
        return c[k]

    gv = np.asarray(gvec, float)
    ele = {}
    if offset_mode not in ("jnt", "arms"):
        raise ValueError("offset_mode must be 'jnt' or 'arms'")
    has_off = any(b.get("off") is not None for b in m.beams.values())
    if timoshenko and offset_mode == "jnt" and has_off:
        raise ValueError("ElasticTimoshenkoBeam ignores -jntOffset's rigid arms: use offset_mode='arms' for a model "
                         "with rigid end offsets, or strip the offsets")
    stubs, arm_t = {}, {}
    nxt_node = [max(tag.values())]          # one counter for every extra node: arm stubs and spring twins
    if offset_mode == "arms" and has_off:
        kmax = max([1e6] + [float(v) for l in m.links.values() for v in l["k"]]
                   + [float(v) for k_ in m.springs.values() for v in k_])
        cstiff, Er = 1e6 * kmax, 1e9

        def arm(n_from, o):
            """A node at node + o rigidly attached to n_from by a stiff member; one stub per (node, offset)."""
            key = (n_from, tuple(np.round(np.asarray(o, float), 9)))
            if key in stubs:
                return stubs[key]
            nxt_node[0] += 1
            nid = stubs[key] = nxt_node[0]
            p = np.asarray(m.nodes[n_from], float) + np.asarray(o, float) - x0
            ops.node(nid, float(p[0]), float(p[1]), float(p[2]))
            La = float(np.linalg.norm(np.asarray(o, float)))
            Aa, Ia, Ja = cstiff * La / Er, cstiff * La ** 3 / (12 * Er), cstiff * La / (Er / 2.4)
            _, Ra = local_axes(m.nodes[n_from], m.nodes[n_from] + np.asarray(o, float))
            ta = nt("t")
            ops.geomTransf("Linear", ta, float(Ra[2][0]), float(Ra[2][1]), float(Ra[2][2]))
            ea = nt("e")
            ops.element("elasticBeamColumn", ea, tag[n_from], nid, Aa, Er, Er / 2.4, Ja, Ia, Ia, ta)
            return nid
        arm_t["f"] = arm
    for eid, b in m.beams.items():
        off, o1, o2 = _ends(m, b)
        L, R = local_axes(m.nodes[b["n1"]] + o1, m.nodes[b["n2"]] + o2)
        tt = nt("t")
        a = ["Linear", tt, float(R[2][0]), float(R[2][1]), float(R[2][2])]
        if off is not None and offset_mode == "jnt":
            a += ["-jntOffset", float(o1[0]), float(o1[1]), float(o1[2]), float(o2[0]), float(o2[1]), float(o2[2])]
        ops.geomTransf(*a)
        et = nt("e"); ele[eid] = et
        i_, j_ = tag[b["n1"]], tag[b["n2"]]
        if off is not None and offset_mode == "arms":
            if np.linalg.norm(o1) > 1e-12:
                i_ = arm_t["f"](b["n1"], o1)
            if np.linalg.norm(o2) > 1e-12:
                j_ = arm_t["f"](b["n2"], o2)
        rel = b.get("rel") or ()
        ry = (1 if 4 in rel else 0) + (2 if 10 in rel else 0)
        rz = (1 if 5 in rel else 0) + (2 if 11 in rel else 0)
        extra = []
        if ry:
            extra += ["-releasey", ry]
        if rz:
            extra += ["-releasez", rz]
        mu = (b["w"] / g) if (cmass and b["w"]) else 0.0
        if mu:
            extra += ["-mass", float(mu)] + (["-cMass"] if True else [])
        if timoshenko:
            if extra and ("-releasey" in extra or "-releasez" in extra):
                raise ValueError(f"beam {eid}: ElasticTimoshenkoBeam takes no releases")
            avy = float(b["Asy"]) if b["Asy"] else float(b["A"]) * 1e6
            avz = float(b["Asz"]) if b["Asz"] else float(b["A"]) * 1e6
            ops.element("ElasticTimoshenkoBeam", et, i_, j_, float(b["E"]), float(b["G"]), float(b["A"]),
                        float(b["J"]), float(b["Iy"]), float(b["Iz"]), avy, avz, tt, *extra)
        else:
            ops.element("elasticBeamColumn", et, i_, j_, float(b["A"]), float(b["E"]), float(b["G"]),
                        float(b["J"]), float(b["Iy"]), float(b["Iz"]), tt, *extra)
    for lid, l in m.links.items():
        R, sd = link_axes(m, l)
        mats, dirs = [], []
        for d in range(DOF):
            if l["k"][d]:
                mt = nt("m"); ops.uniaxialMaterial("Elastic", mt, float(l["k"][d]))
                mats.append(mt); dirs.append(d + 1)
        if not mats:
            continue
        et = nt("e")
        a = ["twoNodeLink", et, tag[l["n1"]], tag[l["n2"]], "-mat", *mats, "-dir", *dirs,
             "-orient", *[float(v) for v in R[0]], *[float(v) for v in R[1]]]
        if sd is not None:
            a += ["-shearDist", sd[0], sd[1]]
        ops.element(*a)
        ele[("link", lid)] = et
    gnd = {}
    for n, k in m.springs.items():
        mats, dirs = [], []
        for d in range(DOF):
            if k[d]:
                mt = nt("m"); ops.uniaxialMaterial("Elastic", mt, float(k[d]))
                mats.append(mt); dirs.append(d + 1)
        if not mats:
            continue
        nxt_node[0] += 1; gnd[n] = nxt_node[0]
        p = np.asarray(m.nodes[n], float) - x0
        ops.node(gnd[n], float(p[0]), float(p[1]), float(p[2]))
        ops.fix(gnd[n], 1, 1, 1, 1, 1, 1)
        et = nt("e")
        ops.element("zeroLength", et, gnd[n], tag[n], "-mat", *mats, "-dir", *dirs)
        ele[("spring", n)] = et
    for n, mm in (lumped_mass or {}).items():
        ops.mass(tag[n], float(mm), float(mm), float(mm), 0.0, 0.0, 0.0)
    nodal = m.loads if loads is None else loads
    if gravity or nodal:
        ops.timeSeries("Linear", 1)
        ops.pattern("Plain", 1, 1)
        if gravity:
            for eid, b in m.beams.items():
                if not b["w"]:
                    continue
                off, o1, o2 = _ends(m, b)
                L, R = local_axes(m.nodes[b["n1"]] + o1, m.nodes[b["n2"]] + o2)
                q = R @ (gv * b["w"])
                ops.eleLoad("-ele", ele[eid], "-type", "-beamUniform", float(q[1]), float(q[2]), float(q[0]))
        for n, f in (nodal or {}).items():
            ops.load(tag[n], *[float(v) for v in np.asarray(f, float)])
    return {"tag": tag, "gnd": gnd, "ele": ele, "x0": x0}


def run_static(m, loads=None, gravity=True, gvec=(0.0, 0.0, -1.0), timoshenko=False, system="UmfPack", offset_mode="jnt"):
    """Build, solve the linear static case, and return (info, displacements {our node: 6}, reactions {our node: 6})."""
    info = build(m, loads=loads, gravity=gravity, gvec=gvec, timoshenko=timoshenko, offset_mode=offset_mode)
    ops.system(system)
    ops.numberer("RCM")
    ops.constraints("Transformation")
    ops.integrator("LoadControl", 1.0)
    ops.algorithm("Linear")
    ops.analysis("Static")
    if ops.analyze(1) != 0:
        raise RuntimeError("OpenSees static analysis did not converge")
    ops.reactions()
    u = {n: np.array(ops.nodeDisp(t), float) for n, t in info["tag"].items()}
    r = {n: np.array(ops.nodeReaction(info["tag"][n]), float) for n in m.fixed}
    return info, u, r


def spring_forces(m, info):
    """Force each nodal spring exerts on its node (same sign as solver.solve's 'spring_forces'), after run_static.
    The twin is a fixed support, so its reaction is the force entering the structure through the spring: no sign
    flip. (With one, the global equilibrium check fails by exactly twice the applied horizontal load.)"""
    return {n: np.array(ops.nodeReaction(gt), float) for n, gt in info["gnd"].items()}


def polar_copy(m):
    """A copy with J = Iy + Iz on every beam, so that OpenSees' torsional rotary inertia (which it takes from J)
    equals ours (the polar Iy + Iz). Both the stiffness and the mass change, in both engines alike, so the models
    stay comparable: it takes the convention difference out as a cause without hiding anything else."""
    c = copy.deepcopy(m)
    for b in c.beams.values():
        b["J"] = b["Iy"] + b["Iz"]
    return c


def frequencies(m, n=6, g=9.80665, system="UmfPack", offset_mode="arms"):
    """First n natural frequencies (Hz) with the beams' consistent mass (mu = w / g), links and springs massless.

    offset_mode defaults to 'arms' here, unlike run_static: OpenSees' consistent mass is NOT consistent with
    '-jntOffset' (a cantilever's frequencies move by 29 % when a perpendicular offset is added at both ends, which
    cannot change the dynamics - a rigid arm at a fully fixed end and at a free end changes nothing, and our solver
    and the statics in both engines agree that it does not). Explicit massless arms put the mass on the real element.

    Known convention difference, not an error in either engine: OpenSees takes the torsional rotary inertia of the
    consistent mass from J, our solver from the polar (Iy + Iz). On a fixed-free shaft with J = 0.0008 and
    Iy + Iz = 0.054 the closed form is 6.877 Hz with the polar inertia and 56.500 Hz with J; ours gives 6.879 and
    OpenSees 56.515. The mass's polar inertia is rho (Iy + Iz) - J is a stiffness property - so ours is the physical
    one, which is also what the PyNite cross-check concluded. To compare whole models, give both engines the same
    convention by setting J = Iy + Iz in a copy (see polar_copy)."""
    build(m, gravity=False, cmass=True, g=g, offset_mode=offset_mode)
    ops.system(system)
    ops.numberer("RCM")
    ops.constraints("Transformation")
    lam = ops.eigen("-genBandArpack", n)
    return sorted(float(np.sqrt(abs(v)) / (2 * np.pi)) for v in lam)
