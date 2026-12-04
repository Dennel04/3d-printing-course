"""Linear-elastic check of Bracket_v3 + Head_v4 (fused: the M3 joint treated as rigid).

Units mm, N, MPa. PLA isotropic E 3500, nu 0.35 (print anisotropy is judged afterwards:
the column and the head ear are printed standing, so their vertical normal stress
crosses the layers). Fixed: bracket top face under the flange disc (r < 20).
Load cases on the head ceiling annulus the syringe top pushes on:
  push_up   50 N up      (pushing the syringe up past the O-ring, a firm hand)
  side_perp 20 N along PERP, side_dir 20 N along DIR (pushing it sideways while inserting)
  twist     0.5 N m about the syringe axis (quarter-turn lock)
usage: fea.py <out-v6 folder> <result folder> [h_max]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

OUTV = Path(sys.argv[1])
RES = Path(sys.argv[2])
H = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
RES.mkdir(parents=True, exist_ok=True)

SX, SY, S_TOP = 51.0, 24.0, 75.35
ANG = math.atan2(SY, SX)
DIR = np.array((math.cos(ANG), math.sin(ANG), 0.0))
PERP = np.array((-DIR[1], DIR[0], 0.0))
E, NU = 3500.0, 0.35


def fused_step():
    import cadquery as cq
    b = cq.importers.importStep(str(OUTV / "Bracket_v3.step")).val()
    h = cq.importers.importStep(str(OUTV / "Head_v4.step")).val()
    f = b.fuse(h).clean()
    p = RES / "bracket_head_fused.step"
    cq.exporters.export(f, str(p))
    return p, f.Volume()


def mesh(step):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(str(step))
    gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", H)
    gmsh.option.setNumber("Mesh.MeshSizeMin", H / 3)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 12)
    gmsh.model.mesh.generate(3)
    tags, coords, _ = gmsh.model.mesh.getNodes()
    p = coords.reshape(-1, 3)
    idx = {t: i for i, t in enumerate(tags)}
    et, en = gmsh.model.mesh.getElementsByType(4)
    t = np.vectorize(idx.get)(en.reshape(-1, 4))
    gmsh.finalize()
    used = np.unique(t)
    remap = -np.ones(len(p), int)
    remap[used] = np.arange(len(used))
    return p[used], remap[t]


def main():
    from skfem import (Basis, ElementTetP2, ElementVector, FacetBasis, LinearForm, MeshTet, asm,
                       condense)
    from skfem.models.elasticity import lame_parameters, linear_elasticity
    import pyamg

    step, vol = fused_step()
    p, t = mesh(step)
    m = MeshTet(p.T, t.T)
    e = ElementVector(ElementTetP2())
    ib = Basis(m, e, intorder=2)
    lam, mu = lame_parameters(E, NU)
    K = asm(linear_elasticity(lam, mu), ib)
    print(f"mesh {m.nelements} tets, {ib.N} dofs", flush=True)

    fixed = m.facets_satisfying(lambda x: (np.abs(x[2]) < 0.05) & (np.hypot(x[0], x[1]) < 20.0))
    D = ib.get_dofs(fixed).all()
    load_f = m.facets_satisfying(lambda x: (np.abs(x[2] - S_TOP) < 0.05) &
                                 (np.hypot(x[0] - SX, x[1] - SY) > 7.9) & (np.hypot(x[0] - SX, x[1] - SY) < 17.4))
    fb = FacetBasis(m, e, facets=load_f, intorder=3)
    area = asm(LinearForm(lambda v, w: 1.0 + 0 * v[0]), FacetBasis(m, ElementTetP2(), facets=load_f)).sum()
    r2 = asm(LinearForm(lambda v, w: ((w.x[0] - SX) ** 2 + (w.x[1] - SY) ** 2) * v),
             FacetBasis(m, ElementTetP2(), facets=load_f)).sum()

    def traction(kind):
        @LinearForm
        def f(v, w):
            x, y = w.x[0] - SX, w.x[1] - SY
            if kind == "push_up":
                g = (0 * x, 0 * x, 50.0 / area + 0 * x)
            elif kind == "side_perp":
                g = tuple(20.0 / area * PERP[i] + 0 * x for i in range(3))
            elif kind == "side_dir":
                g = tuple(20.0 / area * DIR[i] + 0 * x for i in range(3))
            else:   # 500 N mm about +z: tangential traction tau*r with tau = T / (int r^2 dA)
                c = 500.0 / r2
                g = (-c * y, c * x, 0 * x)
            return g[0] * v[0] + g[1] * v[1] + g[2] * v[2]
        return asm(f, fb)

    # element centroids for regions
    cen = p[t].mean(axis=1)
    col_c = np.array((SX, SY, 0)) + PERP * (19.875 + 1 + 7)
    rel = cen - col_c
    in_col = (np.abs(rel @ DIR) < 9.5) & (np.abs(rel @ PERP) < 7.5) & (cen[:, 2] > 0.5) & (cen[:, 2] < S_TOP - 0.5)
    in_head = cen[:, 2] >= S_TOP - 6.5
    in_plate = cen[:, 2] <= 0.0
    uv_side = cen[:, 0] < -20
    rr = np.hypot(cen[:, 0], cen[:, 1])
    regions = {
        "hub (r<23, plate)": in_plate & (rr < 23),
        "UV arm (plate, x<-20)": in_plate & uv_side & (rr >= 23),
        "syringe/column arm (plate)": in_plate & ~uv_side & (rr >= 23),
        "guide + gusset (0<z<30, not column)": ~in_plate & ~in_col & (cen[:, 2] < 30) & ~in_head,
        "column": in_col,
        "head + ear": in_head,
    }
    vols = np.abs(np.einsum("ij,ij->i", np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]]),
                            p[t[:, 3]] - p[t[:, 0]])) / 6

    A, _ = K, None
    results = {}
    ml = None
    for kind in ("push_up", "side_perp", "side_dir", "twist"):
        f = traction(kind)
        Kc, fc, x0, I = condense(K, f, D=D)
        if ml is None:
            ml = pyamg.smoothed_aggregation_solver(Kc.tocsr(), B=None, max_coarse=2000)
        xi = ml.solve(fc, tol=1e-8, accel="cg", maxiter=400)
        u = np.zeros(ib.N)
        u[I] = xi
        w = ib.interpolate(u)
        G = w.grad                                   # (3, 3, nel, nqp)
        eps = 0.5 * (G + G.transpose(1, 0, 2, 3))
        tr = eps[0, 0] + eps[1, 1] + eps[2, 2]
        sig = 2 * mu * eps + lam * tr * np.eye(3)[:, :, None, None]
        vm = np.sqrt(0.5 * ((sig[0, 0] - sig[1, 1]) ** 2 + (sig[1, 1] - sig[2, 2]) ** 2 + (sig[2, 2] - sig[0, 0]) ** 2)
                     + 3 * (sig[0, 1] ** 2 + sig[1, 2] ** 2 + sig[0, 2] ** 2)).max(axis=1)
        szz = sig[2, 2].max(axis=1)                  # tension across horizontal layers
        disp = u[ib.nodal_dofs].T                    # (nverts, 3)
        tipn = np.argmin(np.hypot(p[:, 0] - SX, p[:, 1] - SY) + np.abs(p[:, 2] - S_TOP))
        res = {"max_disp_mm": round(float(np.linalg.norm(disp, axis=1).max()), 4),
               "head_disp_mm": [round(float(v), 4) for v in disp[tipn]],
               "max_vm_MPa": round(float(vm.max()), 2),
               "where_max_vm": [round(float(v), 1) for v in cen[vm.argmax()]],
               "regions": {}}
        for n, mask in regions.items():
            if not mask.any():
                continue
            res["regions"][n] = {"max_vm": round(float(vm[mask].max()), 2),
                                 "p99_vm": round(float(np.percentile(vm[mask], 99)), 2),
                                 "max_szz_tension": round(float(max(szz[mask].max(), 0)), 2),
                                 "where": [round(float(v), 1) for v in cen[mask][vm[mask].argmax()]]}
        results[kind] = res
        np.save(RES / f"vm_{kind}.npy", vm)
        print(kind, json.dumps({k: v for k, v in res.items() if k != "regions"}), flush=True)
    results["region_volume_mm3"] = {n: round(float(vols[mask].sum())) for n, mask in regions.items()}
    results["total_volume_mm3"] = round(float(vols.sum()))
    results["cad_volume_mm3"] = round(vol)
    np.save(RES / "centroids.npy", cen)
    np.save(RES / "elem_vol.npy", vols)
    (RES / "fea.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
