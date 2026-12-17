#!/usr/bin/env python3
"""Independent cross-check of the grillage solver against OpenSees (ADR-087).  Run: python3 tests/verification/test_opensees_crosscheck.py
Needs `pip install openseespy` (test-only dependency; the test reports SKIP without it). OpenSees is the University of
California, Berkeley's: free for internal / research use, commercial redistribution needs a UC licence. It is never
shipped and never imported by anything under pdf2bim/.

Why a second engine after PyNite (tests/verification/test_pynite_crosscheck.py):
- PyNite is Euler-Bernoulli, so the solver's shear areas (Asy / Asz) had never been checked against anything.
- The PyNite conversion fakes rigid end offsets and link shear points with stiff dummy members, which costs it
  1e-5 .. 7 %. OpenSees carries joint offsets inside the transformation and has a link element with a shear distance,
  so for the Euler model nothing is faked and the agreement is ~1e-9 rather than ~1e-4.
- No axis remapping: OpenSees is coordinate-system agnostic, so our axes go across unchanged. PyNite is Y-up and needs
  a rotation, which is its own chance of error.

1. Closed form in both engines: cantilever tip deflection, Euler and Timoshenko, with and without rigid end offsets.
2. A known OpenSees limitation, pinned so nobody "fixes" the converter into it (see opensees_model.offset_mode).
3. BR13A superstructure grillage as a Euler model (shear stripped), offsets through '-jntOffset'.
4. BR13A superstructure grillage AS BUILT - shear areas included, offsets through explicit rigid arms. This is the
   first independent check of the solver's shear terms and of shear combined with rigid end offsets."""
import copy, json, os, sys
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import openseespy.opensees as ops  # noqa: F401
except ImportError:
    print("SKIP openseespy not installed (pip install openseespy)"); sys.exit(0)
from opensees_model import build, run_static, spring_forces, frequencies, polar_copy
from pdf2bim.model.solver import Model

res = []


def t(name, ok, info=""):
    ok = bool(ok); res.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok and not info else f"  [{info}]"))


def euler_copy(m):
    c = copy.deepcopy(m)
    for b in c.beams.values():
        b["Asy"] = b["Asz"] = None
    return c


# ----------------------------------------------------------------- 1. closed form
E, nu, A, Iy, Iz, J, L, Pz = 30e6, 0.2, 0.3, 0.004, 0.009, 0.006, 8.0, 50.0
G = E / (2 * (1 + nu))
Asy, Asz, Py = 0.20, 0.18, 30.0
OFF = (np.array([0.5, 0.0, 0.0]), np.array([-0.5, 0.0, 0.0]))    # element spans 7 m between rigid arms


def cantilever(asy=None, asz=None, off=None):
    m = Model()
    m.node(1, 0, 0, 0); m.node(2, L, 0, 0)
    m.beam(1, 1, 2, E, nu, A, Iy, Iz, J, Asy=asy, Asz=asz, off=off)
    m.fix(1)
    return m


def rel(a, b):
    return abs(a - b) / abs(b)


lz, ly = {2: (0, 0, -Pz, 0, 0, 0)}, {2: (0, Py, 0, 0, 0, 0)}
m = cantilever()
_, uo, _ = run_static(m, loads=lz, gravity=False, system="BandGeneral")
us = m.solve(gravity=(0, 0, 0), loads=lz)["u"][2]
dz = -Pz * L ** 3 / (3 * E * Iy)
t("cantilever: OpenSees and ours both give -PL^3/3EI (vertical bending uses Iy; axes need no remapping)",
  rel(uo[2][2], dz) < 1e-9 and rel(us[2], dz) < 1e-9, f"OpenSees {uo[2][2]:.6e}, ours {us[2]:.6e}, closed form {dz:.6e}")
_, uo, _ = run_static(m, loads=ly, gravity=False, system="BandGeneral")
dy = Py * L ** 3 / (3 * E * Iz)
t("cantilever: horizontal load uses Iz", rel(uo[2][1], dy) < 1e-9, f"OpenSees {uo[2][1]:.6e}, closed form {dy:.6e}")

mt = cantilever(Asy, Asz)
_, uo, _ = run_static(mt, loads=lz, gravity=False, timoshenko=True, system="BandGeneral")
us = mt.solve(gravity=(0, 0, 0), loads=lz)["u"][2]
dzs = -(Pz * L ** 3 / (3 * E * Iy) + Pz * L / (G * Asz))
t("cantilever with shear: both engines give PL^3/3EI + PL/GAsz (Asz pairs with Iy)",
  rel(uo[2][2], dzs) < 1e-9 and rel(us[2], dzs) < 1e-9, f"OpenSees {uo[2][2]:.6e}, ours {us[2]:.6e}, closed form {dzs:.6e}")
_, uo, _ = run_static(mt, loads=ly, gravity=False, timoshenko=True, system="BandGeneral")
us = mt.solve(gravity=(0, 0, 0), loads=ly)["u"][2]
dys = Py * L ** 3 / (3 * E * Iz) + Py * L / (G * Asy)
t("cantilever with shear: horizontal shear uses Asy (pairs with Iz)",
  rel(uo[2][1], dys) < 1e-9 and rel(us[1], dys) < 1e-9, f"OpenSees {uo[2][1]:.6e}, ours {us[1]:.6e}, closed form {dys:.6e}")

# rigid end offsets: the element spans 7 m, and the node displacement carries the arm rotation
mo = cantilever(off=OFF)
uso = mo.solve(gravity=(0, 0, 0), loads=lz)["u"][2]
_, uo, _ = run_static(mo, loads=lz, gravity=False, system="BandGeneral")
# the tip load reaches the 7 m element as a force Pz and a moment Pz x 0.5 (the arm), and the node then adds the
# arm rotation: w(7) + theta(7) x 0.5, with w and theta for a cantilever under a tip force and a tip moment
_a, _Ls = 0.5, 7.0
_w = Pz * (_Ls ** 3 / 3 + _a * _Ls ** 2 / 2) / (E * Iy)
_th = Pz * (_Ls ** 2 / 2 + _a * _Ls) / (E * Iy)
arm = -(_w + _th * _a)
t("cantilever with rigid end offsets: both engines give the 7 m span plus the arm rotation",
  rel(uo[2][2], arm) < 1e-9 and rel(uso[2], arm) < 1e-9, f"OpenSees {uo[2][2]:.6e}, ours {uso[2]:.6e}, closed form {arm:.6e}")
_, ua, _ = run_static(mo, loads=lz, gravity=False, system="BandGeneral", offset_mode="arms")
t("cantilever with rigid end offsets: the explicit-arm path reaches the same answer to 1e-5",
  rel(ua[2][2], arm) < 1e-5, f"arms {ua[2][2]:.6e}, closed form {arm:.6e}, rel {rel(ua[2][2], arm):.1e}")

mto = cantilever(Asy, Asz, OFF)
usto = mto.solve(gravity=(0, 0, 0), loads=lz)["u"][2]
_, uto, _ = run_static(mto, loads=lz, gravity=False, timoshenko=True, system="BandGeneral", offset_mode="arms")
t("cantilever with shear AND rigid end offsets: ours agrees with OpenSees to 1e-5 (the combination, not just each part)",
  rel(uto[2][2], usto[2]) < 1e-5, f"OpenSees {uto[2][2]:.6e}, ours {usto[2]:.6e}, rel {rel(uto[2][2], usto[2]):.1e}")

# ----------------------------------------------------------------- 2. the pinned OpenSees limitation
try:
    build(cantilever(Asy, Asz, OFF), loads=lz, gravity=False, timoshenko=True, offset_mode="jnt")
    t("ElasticTimoshenkoBeam + '-jntOffset' is refused by the converter", False, "build() accepted it")
except ValueError as ex:
    t("ElasticTimoshenkoBeam + '-jntOffset' is refused by the converter (that element drops the rigid arms)",
      "jntOffset" in str(ex))

# ----------------------------------------------------------------- 3 and 4. BR13A superstructure grillage
from pdf2bim.geometry.bridge import build_geometry
from pdf2bim.sections.girder import build_sections
from pdf2bim.model.builder import build_superstructure
d = json.load(open(os.path.join(R, "projects", "BR13A", "BR13A.bridge.0.2.json")))
g = build_geometry(d, allow_proposed=True); S = build_sections(d, g, allow_proposed=True)
B = build_superstructure(d, g, S, allow_proposed=True)
gn = sorted(x["n1"] for x in B["members"] if x["role"] == "girder")
loads = {gn[len(gn) // 2]: (0, 0, -400.0, 0, 0, 0), gn[len(gn) // 3]: (0, 0, -250.0, 120.0, 0, 0), gn[-5]: (20.0, -15.0, -100.0, 0, 0, 0)}


def compare(model, timo, mode, label, tol):
    ro = model.solve(gravity=(0, 0, -1), loads=loads)
    _, up, _ = run_static(model, loads=loads, gravity=True, timoshenko=timo, offset_mode=mode)
    ns = sorted(up)
    du = max(np.abs(up[n][:3] - ro["u"][n][:3]).max() for n in ns)
    umax = max(np.abs(ro["u"][n][:3]).max() for n in ns)
    dr = max(np.abs(up[n][3:] - ro["u"][n][3:]).max() for n in ns)
    rmax = max(np.abs(ro["u"][n][3:]).max() for n in ns)
    t(f"{label}: translations agree within {tol:.0e} of the largest", du < tol * umax, f"max diff {du:.3e} of {umax:.3e} m")
    t(f"{label}: rotations agree within {tol:.0e} of the largest", dr < tol * rmax, f"max diff {dr:.3e} of {rmax:.3e} rad")
    k = {l["n2"]: l["k"][2] for l in model.links.values()}
    Rp = {n: -kk * up[n][2] for n, kk in k.items()}
    Ro = {l["n2"]: ro["reactions"][l["n1"]][2] for l in model.links.values()}
    dR = max(abs(Rp[n] - Ro[n]) for n in k); Rm = max(abs(v) for v in Ro.values())
    t(f"{label}: bearing vertical reactions within {tol:.0e} of the largest", dR < tol * Rm, f"max diff {dR:.4f} of {Rm:.1f} kN")
    t(f"{label}: total vertical reaction equal (statics, both engines)",
      abs(sum(Rp.values()) - sum(Ro.values())) < 1e-3 * abs(sum(Ro.values())),
      f"{sum(Rp.values()):.2f} vs {sum(Ro.values()):.2f} kN")
    print(f"     max |u| {umax * 1000:.2f} mm, diff {du * 1000:.6f} mm; bearings "
          f"{', '.join(f'{Ro[n]:.0f}/{Rp[n]:.0f}' for n in sorted(k))} kN (ours / OpenSees)")


me = euler_copy(B["model"])
compare(me, False, "jnt", f"BR13A grillage, Euler, joint offsets ({len(me.beams)} beams, {len(me.nodes)} nodes, {len(me.links)} bearings)", 1e-7)
ns_ = sum(1 for b in B["model"].beams.values() if b["Asy"] or b["Asz"])
compare(B["model"], True, "arms", f"BR13A grillage as built, shear on {ns_} of {len(B['model'].beams)} beams, offsets as arms", 1e-4)

# ----------------------------------------------------------------- 5. BR13A integrated model
# bearing links with a real length (0.175 - 0.202 m) and their shear springs at mid-height, sills, rigid arms, piles,
# soil / rock springs, pile toes. The links go across as twoNodeLink with '-shearDist' 0.5 / 0.5 and the springs as
# zeroLength to a fixed twin, so again nothing is faked.
from pdf2bim.model.substructure import build_integrated
from standards.accessor import Standards
MI = build_integrated(d, g, S, Standards(), allow_proposed=True)
gi = sorted(x["n1"] for x in MI["members"] if x["role"] == "girder")
li = {gi[len(gi) // 2]: (35.0, -20.0, -400.0, 0, 0, 0), gi[len(gi) // 3]: (0, 0, -250.0, 120.0, 0, 0)}   # horizontal: engages the links and the piles
toes = [p_["toe"] for s_ in MI["supports"].values() for p_ in s_["piles"]]


def compare_integrated(model, timo, mode, label, tol):
    ro = model.solve(gravity=(0, 0, -1), loads=li)
    info, up, rp = run_static(model, loads=li, gravity=True, timoshenko=timo, offset_mode=mode)
    ns = sorted(up)
    du = max(np.abs(up[n][:3] - ro["u"][n][:3]).max() for n in ns)
    umax = max(np.abs(ro["u"][n][:3]).max() for n in ns)
    t(f"{label}: translations agree within {tol:.0e} of the largest", du < tol * umax, f"max diff {du:.3e} of {umax:.3e} m")
    dR = max(abs(rp[n][2] - ro["reactions"][n][2]) for n in toes)
    Rm = max(abs(ro["reactions"][n][2]) for n in toes)
    t(f"{label}: pile toe vertical reactions within {tol:.0e} of the largest", dR < tol * Rm, f"max diff {dR:.4f} of {Rm:.1f} kN")
    # the force each soil / rock spring puts on its node, against the solver's own spring_forces
    sp = spring_forces(model, info)
    ds = max(np.abs(sp[n][:3] - ro["spring_forces"][n][:3]).max() for n in sp)
    sm = max(np.abs(ro["spring_forces"][n][:3]).max() for n in sp)
    t(f"{label}: {len(sp)} soil / rock spring forces within {tol:.0e} of the largest", ds < tol * sm, f"max diff {ds:.4f} of {sm:.1f} kN")
    # statics: applied + toe reactions + spring forces = 0 in both engines
    appl = np.array(ro["applied"], float)
    Rtot = sum((rp[n][:3] for n in toes), np.zeros(3)) + sum((sp[n][:3] for n in sp), np.zeros(3))
    t(f"{label}: OpenSees is in global equilibrium with the same applied load",
      np.abs(appl + Rtot).max() < 1e-3 * max(np.abs(appl).max(), 1.0), f"residual {np.abs(appl + Rtot).max():.4f} kN of {np.abs(appl).max():.1f}")
    print(f"     max |u| {umax * 1000:.2f} mm, diff {du * 1000:.6f} mm; pile toes "
          f"{', '.join(f'{ro[chr(114) + chr(101) + chr(97) + chr(99) + chr(116) + chr(105) + chr(111) + chr(110) + chr(115)][n][2]:.0f}/{rp[n][2]:.0f}' for n in toes)} kN (ours / OpenSees)")


mi = euler_copy(MI["model"])
compare_integrated(mi, False, "jnt",
                   f"BR13A integrated, Euler ({len(mi.beams)} beams, {len(mi.links)} bearing links, {len(mi.springs)} spring nodes)", 1e-6)
compare_integrated(MI["model"], True, "arms",
                   f"BR13A integrated as built, shear on {sum(1 for b in MI['model'].beams.values() if b['Asy'] or b['Asz'])} beams", 1e-4)

# ----------------------------------------------------------------- 6. modes and the mass conventions
# A. torsional rotary inertia of the consistent mass. A fixed-free shaft whose J is far from the polar Iy + Iz: the
#    first torsional frequency is (1 / 4L) sqrt(G J / Ip), and the two candidate Ip values are 70 Hz apart.
Es, nus, As, Iys, Izs, Js, Ls, ws = 30e6, 0.2, 0.5, 0.05, 0.004, 0.0008, 10.0, 12.0
Gs = Es / (2 * (1 + nus)); mus = ws / 9.80665
f_polar = (1 / (4 * Ls)) * np.sqrt(Gs * Js / (mus * (Iys + Izs) / As))
f_J = (1 / (4 * Ls)) * np.sqrt(Gs * Js / (mus * Js / As))
NS = 20
shaft = Model()
for i in range(NS + 1):
    shaft.node(i + 1, i * Ls / NS, 0, 0)
for i in range(NS):
    shaft.beam(i + 1, i + 1, i + 2, Es, nus, As, Iys, Izs, Js, w=ws)
shaft.fix(1, "111111")
fo_s = [md["f"] for md in shaft.modes(n=14)["modes"]]
fp_s = frequencies(shaft, 14, system="BandGeneral")
t("fixed-free shaft: our torsional mode matches the closed form with the POLAR inertia (Iy + Iz), the physical one",
  min(abs(v - f_polar) for v in fo_s) < 1e-3 * f_polar, f"closest of ours {min(fo_s, key=lambda v: abs(v - f_polar)):.4f} to {f_polar:.4f} Hz")
t("fixed-free shaft: OpenSees' torsional mode matches the closed form with J instead (a convention difference, pinned)",
  min(abs(v - f_J) for v in fp_s) < 1e-3 * f_J and min(abs(v - f_J) for v in fo_s) > 0.03 * f_J,
  f"OpenSees has {min(fp_s, key=lambda v: abs(v - f_J)):.4f} at the J frequency {f_J:.4f} Hz; our nearest is "
  f"{min(fo_s, key=lambda v: abs(v - f_J)):.4f}")

# B. consistent mass with rigid offsets. A rigid arm at a fully fixed end and at a free end cannot change the
#    dynamics, and our solver and the statics of both engines agree that it does not.
OFFZ = (np.array([0.0, 0.0, 0.4]), np.array([0.0, 0.0, 0.4]))


def cant_mass(off):
    mm = Model()
    for i in range(NS + 1):
        mm.node(i + 1, i * Ls / NS, 0, 0)
    for i in range(NS):
        mm.beam(i + 1, i + 1, i + 2, Es, nus, As, Iys, Izs, Js, w=ws, off=off)
    mm.fix(1, "111111")
    return mm


f_plain = [md["f"] for md in cant_mass(None).modes(n=5)["modes"]]
f_off = [md["f"] for md in cant_mass(OFFZ).modes(n=5)["modes"]]
t("our consistent mass is unchanged by a rigid offset at both ends of a cantilever (as it must be)",
  max(abs(a_ - b_) for a_, b_ in zip(f_plain, f_off)) < 1e-9, f"max diff {max(abs(a_ - b_) for a_, b_ in zip(f_plain, f_off)):.2e} Hz")
def fixed_both(off):
    """Held at both ends, so the rigid arms act as stub columns: the case where a mass that ignores the offset shows."""
    mm = Model()
    for i in range(NS + 1):
        mm.node(i + 1, i * Ls / NS, 0, 0)
    for i in range(NS):
        mm.beam(i + 1, i + 1, i + 2, Es, nus, As, Iys, Izs, Js, w=ws, off=off)
    mm.fix(1, "111111"); mm.fix(NS + 1, "011111")
    return mm


g_plain = [md["f"] for md in fixed_both(None).modes(n=4)["modes"]]
g_off = [md["f"] for md in fixed_both(OFFZ).modes(n=4)["modes"]]
t("held at both ends too, our consistent mass is unchanged by the offset (both end sections are fully restrained)",
  max(abs(a_ - b_) for a_, b_ in zip(g_plain, g_off)) < 1e-9, f"max diff {max(abs(a_ - b_) for a_, b_ in zip(g_plain, g_off)):.2e} Hz")
# OpenSees against itself on one model, so nothing else can explain the gap: the only difference is how the same
# rigid offsets are carried. 'arms' puts the mass on the real element; '-jntOffset' does not.
j_jnt = frequencies(fixed_both(OFFZ), 4, system="BandGeneral", offset_mode="jnt")
j_arm = frequencies(fixed_both(OFFZ), 4, system="BandGeneral", offset_mode="arms")
t("OpenSees' consistent mass is NOT consistent with '-jntOffset' (pinned: OpenSees against itself, over 10 % apart)",
  abs(j_jnt[0] - j_arm[0]) > 0.1 * j_arm[0], f"jntOffset {j_jnt[0]:.4f} vs arms {j_arm[0]:.4f} Hz")
f_ref = [md["f"] for md in polar_copy(fixed_both(OFFZ)).modes(n=4)["modes"]]
f_arm = frequencies(polar_copy(fixed_both(OFFZ)), 4, system="BandGeneral", offset_mode="arms")
t("with explicit massless arms OpenSees agrees with us again, so offset_mode='arms' is the one to use for modes",
  max(abs(a_ - b_) / b_ for a_, b_ in zip(f_arm, f_ref)) < 1e-4,
  f"max rel {max(abs(a_ - b_) / b_ for a_, b_ in zip(f_arm, f_ref)):.1e}")

# C. the whole models, with both conventions made to agree (J = Iy + Iz in a copy, arms for the offsets)
for lbl, mm in (("BR13A grillage", me), ("BR13A integrated", mi)):
    mp = polar_copy(mm)
    fo_ = [md["f"] for md in mp.modes(n=6)["modes"]]
    fp_ = frequencies(mp, 6, offset_mode="arms")
    dmax = max(abs(a_ - b_) / b_ for a_, b_ in zip(fp_, fo_))
    t(f"{lbl}: first 6 natural frequencies agree within 1e-4 once both engines use the same torsional inertia",
      dmax < 1e-4, f"max rel {dmax:.1e}")
    print(f"     {lbl} (Hz, ours / OpenSees): " + ", ".join(f"{a_:.4f}/{b_:.4f}" for a_, b_ in zip(fo_, fp_)))

print(f"\n{sum(res)} passed, {len(res) - sum(res)} failed")
sys.exit(0 if all(res) else 1)
