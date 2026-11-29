"""Reproduce the original v3's normalized, linear-elastic screening in N and mm."""

import argparse
import json
import subprocess
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib
import numpy as np
import shapely
import trimesh
from scipy.sparse.linalg import splu
from shapely.geometry import Polygon, box
from skfem import Basis, ElementTetP1, ElementVector, MeshTet
from skfem.models.elasticity import lame_parameters, linear_elasticity

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.colors import Normalize
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

LAB = Path(__file__).resolve().parents[2]
ORIGINAL = LAB.parent / "lab2/glass-input-holder/stl/glass-input-holder.stl"
YOUNG, POISSON = 2300.0, 0.35
LAMBDA, MU = lame_parameters(YOUNG, POISSON)
TOL = 2e-5


def tetrahedralize(tetgen, source, directory):
    # Preserve the published triangle boundary and disable TetGen's facet merging.
    poly = directory / "original.poly"
    with poly.open("w") as out:
        print(len(source.vertices), 3, 0, 0, file=out)
        for i, point in enumerate(source.vertices):
            print(i, *point, file=out)
        print(len(source.faces), 0, file=out)
        for face in source.faces:
            print(1, 0, file=out)
            print(3, *face, file=out)
        print("0\n0", file=out)

    result = subprocess.run(
        [tetgen, "-pMYa1C", poly.name], cwd=directory, check=True, timeout=90,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    assert "Mesh boundaries connected correctly" in result.stdout
    nodes = np.loadtxt(poly.with_suffix(".1.node"), skiprows=1)
    elements = np.loadtxt(poly.with_suffix(".1.ele"), skiprows=1, dtype=np.int64)
    assert np.array_equal(nodes[:, 0], np.arange(len(nodes)))
    mesh = MeshTet(np.ascontiguousarray(nodes[:, 1:4].T), np.ascontiguousarray(elements[:, 1:5].T))
    assert mesh.is_valid()
    return mesh


def refine(mesh, volume_limit, edge_limit):
    for _ in range(12):
        points = mesh.p.T[mesh.t.T]
        volumes = np.abs(np.linalg.det(points[:, 1:] - points[:, [0]])) / 6
        edge_sq = np.zeros(mesh.nelements)
        for a, b in combinations(range(4), 2):
            delta = points[:, a] - points[:, b]
            edge_sq = np.maximum(edge_sq, np.einsum("ij,ij->i", delta, delta))
        marked = np.flatnonzero((volumes > volume_limit) | (edge_sq > edge_limit**2))
        if not marked.size:
            return mesh
        mesh = mesh.refined(marked)
    raise RuntimeError("Adaptive refinement did not meet the requested size limits.")


def facet_data(mesh):
    boundary = mesh.boundary_facets()
    faces = mesh.facets[:, boundary].T
    points = mesh.p.T
    triangles = points[faces]
    adjacent = mesh.f2t[0, boundary]
    inside = points[mesh.t.T[adjacent]].mean(axis=1)
    centers = triangles.mean(axis=1)
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    normals *= np.sign(np.einsum("ij,ij->i", normals, centers - inside))[:, None]
    areas = np.linalg.norm(normals, axis=1) * 0.5
    return faces, triangles, centers, normals / (2 * areas[:, None]), areas, adjacent


def same_plane(triangles, axis, value):
    return np.all(np.abs(triangles[:, :, axis] - value) < TOL, axis=1)


def surface_load(basis, faces, triangles, mask, plane_axes, patch, direction, expected_area):
    """Integrate uniform traction using exact clipping and linear face shape functions."""
    weights = np.zeros(basis.mesh.nvertices)
    total_area = 0.0
    for face, triangle in zip(faces[mask], triangles[mask]):
        points_2d = triangle[:, plane_axes]
        overlap = Polygon(points_2d).intersection(patch)
        if overlap.area <= 1e-14:
            continue
        centroid = np.array([overlap.centroid.x, overlap.centroid.y])
        linear_coordinates = np.linalg.solve(
            np.vstack((points_2d.T, np.ones(3))), np.append(centroid, 1)
        )
        weights[face] += overlap.area * linear_coordinates
        total_area += overlap.area
    assert np.isclose(total_area, expected_area, atol=0.005), (total_area, expected_area)
    force = basis.zeros()
    force[basis.nodal_dofs] = np.outer(direction, weights / total_area)
    assert np.allclose(force[basis.nodal_dofs].sum(axis=1), direction)
    return force


def factorize(basis, stiffness, constraints):
    fixed = np.unique(np.concatenate([basis.nodal_dofs[axis, ids] for axis, ids in constraints]))
    free = np.setdiff1d(np.arange(basis.N), fixed)
    return free, splu(stiffness[free, :][:, free].tocsc())


def solve(basis, stiffness, factor, load):
    free, lu = factor
    u = basis.zeros()
    u[free] = lu.solve(load[free])
    residual = stiffness @ u - load
    assert np.linalg.norm(residual[free], np.inf) < 2e-7
    net = load[basis.nodal_dofs] + residual[basis.nodal_dofs]
    assert np.linalg.norm(net.sum(axis=1), np.inf) < 2e-7
    assert np.linalg.norm(np.cross(basis.mesh.p.T, net.T).sum(axis=0), np.inf) < 2e-6
    np.testing.assert_allclose(u @ (stiffness @ u), u @ load, rtol=1e-7, atol=1e-13)
    return u


def element_stress(basis, u):
    gradient = basis.interpolate(u).grad[:, :, :, 0]
    strain = 0.5 * (gradient + gradient.swapaxes(0, 1))
    identity = np.eye(3)[:, :, None]
    stress = LAMBDA * np.einsum("iik->k", strain) * identity + 2 * MU * strain
    deviator = stress - np.einsum("iik->k", stress) * identity / 3
    return np.sqrt(1.5 * np.einsum("ijk,ijk->k", deviator, deviator))


def benchmark():
    # Exact uniaxial bar solution with lateral Poisson contraction.
    mesh = MeshTet.init_tensor(np.linspace(0, 10, 5), np.linspace(0, 2, 3), np.linspace(0, 2, 3))
    basis = Basis(mesh, ElementVector(ElementTetP1()))
    faces, triangles, _, _, _, _ = facet_data(mesh)
    traction = surface_load(
        basis, faces, triangles, same_plane(triangles, 0, 10), (1, 2), box(0, 0, 2, 2),
        (1, 0, 0), 4,
    )
    stiffness = linear_elasticity(LAMBDA, MU).assemble(basis)
    constraints = [(axis, np.flatnonzero(mesh.p[axis] == 0)) for axis in range(3)]
    solution = solve(basis, stiffness, factorize(basis, stiffness, constraints), traction)
    expected = mesh.p * np.array([1, -POISSON, -POISSON])[:, None] / (4 * YOUNG)
    np.testing.assert_allclose(solution[basis.nodal_dofs], expected, atol=1e-12)
    np.testing.assert_allclose(element_stress(basis, solution), 0.25, atol=1e-10)


def percentile(values, volumes, p):
    order = np.argsort(values)
    return float(values[order[np.searchsorted(np.cumsum(volumes[order]), p * volumes.sum())]])


def seating_region(source):
    centers = source.triangles_center
    bottom = same_plane(source.triangles, 2, 0) & (source.face_normals[:, 2] < -0.99)
    bottom &= (np.abs(centers[:, 0]) <= 0.25 + TOL) | (np.abs(centers[:, 1]) <= 0.25 + TOL)
    return shapely.union_all(shapely.polygons(source.triangles[bottom, :, :2]))


def analyze(mesh, source_volume, seat):
    basis = Basis(mesh, ElementVector(ElementTetP1()))
    stiffness = linear_elasticity(LAMBDA, MU).assemble(basis)
    faces, triangles, centers, normals, area, adjacent = facet_data(mesh)
    floor = same_plane(triangles, 2, 4) & (normals[:, 2] > 0.99)
    wall = same_plane(triangles, 0, 36.3) & (normals[:, 0] < -0.99)
    wall_patches = box(6.5, 4.25, 14.5, 5.25).union(box(27.5, 4.25, 35.5, 5.25))
    loads = (
        surface_load(basis, faces, triangles, floor, (0, 1), box(16, 16, 26, 26), (0, 0, -1), 100),
        surface_load(basis, faces, triangles, wall, (1, 2), wall_patches, (1, 0, 0), 16),
    )

    flat_feet = same_plane(triangles, 2, -4.75) & (normals[:, 2] < -0.99)
    ridge = same_plane(triangles, 2, 0) & (normals[:, 2] < -0.99)
    ridge[ridge] = shapely.covers(seat, shapely.points(centers[ridge, :2]))
    np.testing.assert_allclose(area[ridge].sum(), seat.area, atol=1e-6)
    side_band = (centers[:, 2] > -3.95) & (centers[:, 2] < -2.15)
    walls = [side_band & (np.abs(normals[:, axis]) > 0.99999) for axis in (0, 1)]
    indicators = [flat_feet, ridge, *walls]
    assert all(mask.any() for mask in indicators)
    constraints = [[(axis, faces[flat_feet].ravel()) for axis in range(3)]]
    constraints.append([(axis, faces[mask].ravel()) for axis, mask in enumerate([*walls, ridge])])

    volumes = basis.dx.sum(axis=1)
    assert np.all(volumes > 0)
    assert np.isclose(volumes.sum(), source_volume, rtol=1e-7)
    c = mesh.p[:, mesh.t].mean(axis=1)
    near_midline = np.minimum(np.abs(c[0]), np.abs(c[1])) < 4
    inside_plate = (c[2] > 1.2) & (c[2] < 3.1)
    zones = {
        "loaded_pocket": (np.abs(c[0] - 21) < 18) & (np.abs(c[1] - 21) < 18) & (c[2] > 3.1),
        "foot_roots": (c[2] > -1.2) & (c[2] < 1.2)
        & (np.maximum(np.abs(np.abs(c[0]) - 21), np.abs(np.abs(c[1]) - 21)) > 17.5),
        "plate_between_feet": near_midline & inside_plate,
        "remote_outer_plate": (np.maximum(np.abs(c[0]), np.abs(c[1])) > 36)
        & ((c[0] < -5) | (c[1] < -5)) & inside_plate,
    }
    result = {"nodes": int(mesh.nvertices), "elements": int(mesh.nelements), "volume_mm3": float(volumes.sum()),
              "max_tet_volume_mm3": float(volumes.max()),
              "support_areas_mm2": [float(area[mask].sum()) for mask in indicators], "cases": []}
    fields = []
    for model, steps in zip(("A", "B"), constraints):
        factor = factorize(basis, stiffness, steps)
        for load_name, load in zip(("Z", "X"), loads):
            u = solve(basis, stiffness, factor, load)
            stress = element_stress(basis, u)
            magnitude = np.linalg.norm(u[basis.nodal_dofs], axis=0)
            result["cases"].append({
                "case": model + load_name,
                "u_max_mm": float(magnitude.max()),
                "stress_p99_mpa": percentile(stress, volumes, 0.99),
                "stress_max_mpa": float(stress.max()),
                "zone_p95_mpa": {name: percentile(stress[ids], volumes[ids], 0.95)
                                 for name, ids in zones.items()},
            })
            fields.append((stress[adjacent], magnitude[faces].mean(axis=1)))
    return result, triangles, fields


def render(figure, result, triangles, fields):
    fig, axes = plt.subplots(4, 3, figsize=(13.2, 14.2), subplot_kw={"projection": "3d"})
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle("Gridfinity v3 · normaliseeritud staatiline FEA", fontsize=23, y=0.968, weight="bold")
    fig.text(0.5, 0.94, "1 N koormusjuhtumi kohta · avaldatud v3 STL · isotroopne PLA · moondumata pind",
             ha="center", fontsize=11)
    fig.subplots_adjust(left=0.12, right=0.95, top=0.91, bottom=0.12, wspace=-0.07, hspace=-0.23)
    color_scales = (
        Normalize(0, 1.5 * max(case["stress_p99_mpa"] for case in result["cases"]), clip=True),
        Normalize(0, 1000 * max(case["u_max_mm"] for case in result["cases"]), clip=True),
    )
    palettes = plt.get_cmap("inferno"), plt.get_cmap("viridis")
    for i, ((s, u), row, case) in enumerate(zip(fields, axes, result["cases"])):
        for col, (ax, values, scale, angle) in enumerate(zip(
            row, (s, s, 1000 * u), (0, 0, 1), (37, -37, 37)
        )):
            ax.set_proj_type("ortho")
            ax.add_collection3d(Poly3DCollection(
                triangles, facecolors=palettes[scale](color_scales[scale](values)),
                edgecolor="none", linewidth=0, antialiased=False,
            ))
            ax.set(xlim=(-43, 43), ylim=(-43, 43), zlim=(-5, 6))
            ax.set_box_aspect((1, 1, 0.17), zoom=1.00)
            ax.view_init(elev=angle, azim=-45, roll=0)
            ax.set_axis_off()
            if i == 0:
                ax.set_title(("von Mises · ülalt", "von Mises · alt", "Nihke suurus · ülalt")[col],
                             fontsize=13, pad=0)
        bounds = row[0].get_position()
        model, load = case["case"]
        label = f"{model} · 1 N / {'−Z' if load == 'Z' else '+X'}"
        z = bounds.y0 + bounds.height / 2
        fig.text(0.024, z + 0.014, label, fontsize=11, weight="bold")
        fig.text(0.024, z - 0.008, f"max {1000 * case['u_max_mm']:.3f} µm", fontsize=9)

    for i, label in enumerate(("von Mises (MPa), skaala kärbitud", "Nihke suurus (µm)")):
        cax = fig.add_axes((0.16 + 0.43 * i, 0.082, 0.30, 0.017))
        fig.colorbar(plt.cm.ScalarMappable(norm=color_scales[i], cmap=palettes[i]),
                     cax=cax, orientation="horizontal", extend="max" if i == 0 else "neither", label=label)
    fig.text(0.5, 0.032, "A · jalgade tallad fikseeritud   |   B · Z sisemistel harjadel, X/Y jalgade külgtasanditel",
             ha="center", fontsize=10)
    fig.savefig(figure, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tetgen", required=True, help="path to the TetGen 1.6.0 executable")
    parser.add_argument("--figure", type=Path, default=LAB / "docs/original-static-1n.png")
    args = parser.parse_args()
    benchmark()
    source = trimesh.load_mesh(ORIGINAL)
    assert source.is_volume
    with TemporaryDirectory() as work:
        mesh = tetrahedralize(str(Path(args.tetgen).resolve()), source, Path(work))
    seat = seating_region(source)
    for label, volume_limit, edge_limit in (("coarse", 4.0, 8.0), ("refined", 1.5, 5.0)):
        mesh = refine(mesh, volume_limit, edge_limit)
        result, triangles, fields = analyze(mesh, source.volume, seat)
        print(json.dumps({label: result}, indent=2), flush=True)
    render(args.figure, result, triangles, fields)


if __name__ == "__main__":
    main()
