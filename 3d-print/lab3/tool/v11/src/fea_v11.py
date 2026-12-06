"""Linear-elastic check of Valve_holder_v4 (v11), same method as v7/src/fea.py (gmsh + scikit-fem, P2 tets).

Units mm, N, MPa. PLA isotropic E 3500, nu 0.35 (as v7). Layer weakness is judged afterwards from the
tension across the layers: the part prints plate-top down, so layers are horizontal in the tool frame too and
sigma_zz > 0 pulls layers apart.
Support: everything on the column side of the wall's contact plane (the two pegs and the wall face) is fixed
(the M3 screws clamp the wall to the column; the pegs sit in the column holes).
Load cases (each alone, linear, so results scale):
  preload  3 x F_BOLT on the nut-pocket floors (-z) balanced by the valve face (+z): bolt clamping
  weight   5 N -z on the nut-pocket floors: ~100 g valve + hardware at 5 g robot acceleration
  tug_perp / tug_dir  20 N sideways on the three tube bores (someone pulls a hose sideways)
  pull_out 20 N +z on the toothpick holes (hose pulled straight out, held by the toothpicks)
  pressure 0.15 MPa (1.5 bar, teacher v5) on all bore walls
usage: fea_v11.py <repo>/3d-print <result folder> <setup_v5.step> [h_max]
"""
import json
import sys
from pathlib import Path

import numpy as np

SRC, RES, STEP = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
H = float(sys.argv[4]) if len(sys.argv) > 4 else 1.6
RES.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0], str(SRC), str(SRC / "lab3/tool/v11"), STEP]
sys.path.insert(0, str(SRC / "lab3/tool/v11/src"))
import build_v11 as b  # noqa: E402

v7, b9 = b.v7, b.b9
E, NU = 3500.0, 0.35
F_BOLT = 300.0
C, D, P = v7.COL_C, v7.DIR, v7.PERP
S_CONTACT = v7.COL_W_PERP / 2                       # wall face on the column, along PERP from COL_C
Z_FACE = b9.tz(b.FACE)
Z_NUT = b9.tz(-30.35) - 0.1
Z_PICK = b9.tz(b.PICK_Z)
BOLTS = [np.array(v7.teacher_xy(x, y)) for x, y in v7.T_BOLTS]
TUBES = {k: np.array(v7.teacher_xy(*xy)) for k, xy in b.tubes().items()}
PORTS = [np.array(v7.teacher_xy(*xy)) for xy, _ in b.PORTS.values()]


def mesh(step):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(str(step))
    gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", H)
    gmsh.option.setNumber("Mesh.MeshSizeMin", H / 4)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 10)
    gmsh.model.mesh.generate(3)
    tags, coords, _ = gmsh.model.mesh.getNodes()
    p = coords.reshape(-1, 3)
    idx = {t: i for i, t in enumerate(tags)}
    _, en = gmsh.model.mesh.getElementsByType(4)
    t = np.vectorize(idx.get)(en.reshape(-1, 4))
    gmsh.finalize()
    used = np.unique(t)
    remap = -np.ones(len(p), int)
    remap[used] = np.arange(len(used))
    return p[used], remap[t]


def near_xy(x, pts, r):
    return np.any([np.hypot(x[0] - q[0], x[1] - q[1]) < r for q in pts], axis=0)


def main():
    from skfem import Basis, ElementTetP2, ElementVector, FacetBasis, LinearForm, MeshTet, asm, condense
    from skfem.models.elasticity import lame_parameters, linear_elasticity
    import pyamg

    p, t = mesh(SRC / "lab3/tool/v11/step/Valve_holder_v4.step")
    m = MeshTet(p.T, t.T)
    e = ElementVector(ElementTetP2())
    ib = Basis(m, e, intorder=2)
    lam, mu = lame_parameters(E, NU)
    K = asm(linear_elasticity(lam, mu), ib)
    print(f"mesh {m.nelements} tets, {ib.N} dofs", flush=True)

    s_of = lambda x: (x[0] - C[0]) * P[0] + (x[1] - C[1]) * P[1]
    fixed = m.facets_satisfying(lambda x: s_of(x) < S_CONTACT + 0.05)
    Dd = ib.get_dofs(fixed).all()
    sets = {
        "nut": m.facets_satisfying(lambda x: (np.abs(x[2] - Z_NUT) < 0.06) & near_xy(x, BOLTS, 4.4), boundaries_only=True),
        "face": m.facets_satisfying(lambda x: (np.abs(x[2] - Z_FACE) < 0.06) & near_xy(x, PORTS, 9.0), boundaries_only=True),
        "bore_top": m.facets_satisfying(lambda x: near_xy(x, TUBES.values(), b.BORE_D / 2 + 0.05)
                                        & ~near_xy(x, TUBES.values(), b.BORE_D / 2 - 0.05) & (x[2] > v7.Z_PLATE_TOP - 6), boundaries_only=True),
        "bore_all": m.facets_satisfying(lambda x: near_xy(x, TUBES.values(), b.BORE_D / 2 + 0.05)
                                        & ~near_xy(x, TUBES.values(), b.BORE_D / 2 - 0.05), boundaries_only=True),
        "pick": m.facets_satisfying(lambda x: (np.abs(x[2] - Z_PICK) < b.PICK_D / 2 + 0.05)
                                    & near_xy(x, TUBES.values(), 4.5) & ~near_xy(x, TUBES.values(), 1.9), boundaries_only=True),
    }
    sc = ElementTetP2()
    area = {k: asm(LinearForm(lambda v, w: v), FacetBasis(m, sc, facets=f)).sum() for k, f in sets.items()}
    print("areas mm2", {k: round(v, 1) for k, v in area.items()}, flush=True)

    def surf(name, vec_per_area):
        fb = FacetBasis(m, e, facets=sets[name], intorder=3)

        @LinearForm
        def f(v, w):
            g = vec_per_area(w)
            return g[0] * v[0] + g[1] * v[1] + g[2] * v[2]
        return asm(f, fb)

    def uniform(name, F):
        F = np.asarray(F, float) / area[name]
        return surf(name, lambda w: (F[0] + 0 * w.x[0], F[1] + 0 * w.x[0], F[2] + 0 * w.x[0]))

    def pressure(name, pr):                         # outward from the bore axis (radial in xy)
        def g(w):
            gx = np.zeros_like(w.x[0])
            gy = np.zeros_like(w.x[0])
            for q in TUBES.values():
                dx, dy = w.x[0] - q[0], w.x[1] - q[1]
                r = np.hypot(dx, dy)
                on = r < b.BORE_D / 2 + 0.1
                gx = np.where(on, -pr * dx / np.maximum(r, 1e-9), gx)   # fluid pushes the wall away from the axis
                gy = np.where(on, -pr * dy / np.maximum(r, 1e-9), gy)
            return (-gx, -gy, 0 * gx)
        return surf(name, g)

    loads = {
        "preload": uniform("nut", (0, 0, -3 * F_BOLT)) + uniform("face", (0, 0, 3 * F_BOLT)),
        "weight": uniform("nut", (0, 0, -5.0)),
        "tug_perp": uniform("bore_top", (20.0 * P[0], 20.0 * P[1], 0.0)),
        "tug_dir": uniform("bore_top", (20.0 * D[0], 20.0 * D[1], 0.0)),
        "pull_out": uniform("pick", (0, 0, 20.0)),
        "pressure": pressure("bore_all", 0.15),
    }
    cen = p[t].mean(axis=1)
    s_c = (cen[:, 0] - C[0]) * P[0] + (cen[:, 1] - C[1]) * P[1]
    in_tie = s_c < S_CONTACT + v7.WALL_T + 0.6
    regions = {"pegs+wall": in_tie & (cen[:, 2] < v7.Z_PLATE_BOT),
               "plate (nuts)": cen[:, 2] >= v7.Z_PLATE_BOT - 2.1,
               "block (bores, face)": ~in_tie & (cen[:, 2] < v7.Z_PLATE_BOT - 2.1)}
    results, ml = {}, None
    for kind, f in loads.items():
        Kc, fc, _, I = condense(K, f, D=Dd)
        if ml is None:
            ml = pyamg.smoothed_aggregation_solver(Kc.tocsr(), max_coarse=2000)
        xi = ml.solve(fc, tol=1e-8, accel="cg", maxiter=600)
        u = np.zeros(ib.N)
        u[I] = xi
        G = ib.interpolate(u).grad
        eps = 0.5 * (G + G.transpose(1, 0, 2, 3))
        tr = eps[0, 0] + eps[1, 1] + eps[2, 2]
        sig = 2 * mu * eps + lam * tr * np.eye(3)[:, :, None, None]
        vm = np.sqrt(0.5 * ((sig[0, 0] - sig[1, 1]) ** 2 + (sig[1, 1] - sig[2, 2]) ** 2 + (sig[2, 2] - sig[0, 0]) ** 2)
                     + 3 * (sig[0, 1] ** 2 + sig[1, 2] ** 2 + sig[0, 2] ** 2)).max(axis=1)
        szz = sig[2, 2].max(axis=1)
        smin = np.minimum(np.minimum(sig[0, 0], sig[1, 1]), sig[2, 2]).min(axis=1)
        disp = np.linalg.norm(u[ib.nodal_dofs].T, axis=1)
        res = {"max_disp_mm": round(float(disp.max()), 4), "max_vm_MPa": round(float(vm.max()), 2),
               "p99_vm_MPa": round(float(np.percentile(vm, 99)), 2),
               "max_layer_tension_MPa": round(float(max(szz.max(), 0)), 2),
               "p99_layer_tension_MPa": round(float(max(np.percentile(szz, 99), 0)), 2),
               "max_compression_MPa": round(float(-smin.min()), 2),
               "where_max_vm": [round(float(v), 1) for v in cen[vm.argmax()]], "regions": {}}
        for n, mask in regions.items():
            if mask.any():
                res["regions"][n] = {"max_vm": round(float(vm[mask].max()), 2),
                                     "p99_vm": round(float(np.percentile(vm[mask], 99)), 2),
                                     "max_layer_tension": round(float(max(szz[mask].max(), 0)), 2)}
        results[kind] = res
        print(kind, json.dumps({k: v for k, v in res.items() if k != "regions"}), flush=True)
    results["setup"] = {"E_MPa": E, "nu": NU, "F_bolt_N": F_BOLT, "h_max_mm": H, "tets": int(m.nelements),
                        "load_areas_mm2": {k: round(v, 1) for k, v in area.items()}}
    (RES / "fea-v11.json").write_text(json.dumps(results, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
