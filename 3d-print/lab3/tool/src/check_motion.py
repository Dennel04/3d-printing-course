"""Offline sampled Lab 3 motion using the repo MG400 twin. No robot I/O."""

import argparse
import json
import math
import subprocess
import sys
import tempfile
from contextlib import nullcontext
from collections import Counter
from pathlib import Path

import fcl
import numpy as np
import trimesh

TOOL = Path(__file__).resolve().parents[1]
FLANGE_MESH = "sim/robot/meshes/mg400_end_flange.stl"
KIT_STL = "lab3/preprint-fit-tests-v2/STL"

GLASS = (30, 30, 1.2)
STEP_MM = 2.0
J4_MAX = math.degrees(3.14) - 2.0  # URDF, with the twin's 2° margin
TRAVEL_Z = -70.0
CONTACT_GAP = 0.35


def cell_point(twin, cell):
    return np.asarray(twin.grid_to_world((*twin.cell_model(cell), 0.0)))


def pocket_floor(twin, model, holder, cell):
    x, y, _ = cell_point(twin, cell)
    mesh = model.scene["holder:" + holder]
    points, _, _ = mesh.ray.intersects_location([[x, y, 300]], [[0, 0, -1]])
    if not len(points):
        raise ValueError(f"No pocket surface at {holder} / {cell}")
    return float(points[:, 2].max())


def translated_box(extents, center):
    return trimesh.creation.box(extents).apply_translation(center)


def collides(a, b):
    return bool(fcl.collide(a, b, fcl.CollisionRequest(), fcl.CollisionResult()))


def obj(model, transform):
    return fcl.CollisionObject(model, fcl.Transform(transform[:3, :3], transform[:3, 3]))


def check(src, out, mesh_folder=None, yaw=None, input_cell=None, output_cell=None, travel_z=TRAVEL_Z):
    sys.path.insert(0, str(src / "sim"))
    import twin
    import mg400_kin as kin

    twin.use_lab(src / "lab2")
    # Separate processes prevent OpenCascade and python-fcl from loading
    # different native TBB libraries into the same process on macOS.
    meshes_context = (tempfile.TemporaryDirectory(prefix="lab3-motion-")
                      if mesh_folder is None else nullcontext(mesh_folder))
    with meshes_context as scratch:
        folder = Path(scratch)
        if mesh_folder is None:
            subprocess.run([sys.executable, str(Path(__file__).with_name("build.py")),
                            "--source", str(src), "--output", scratch, "--motion-meshes-only"],
                           check=True)
        geom = json.loads((folder / "geometry-v1.json").read_text())
        moving = {f.stem: trimesh.load_mesh(f) for f in folder.glob("*.stl")
                  if f.stem not in ("Flange_reference", "XIAO_camera", "optical")}
        cone_mesh = trimesh.load_mesh(folder / "optical.stl")
    moving["Dobot_flange"] = trimesh.load_mesh(src / FLANGE_MESH)
    moving["Dobot_flange"].apply_transform(
        trimesh.transformations.rotation_matrix(-math.pi / 2, (1, 0, 0)))
    meshes = {n: twin.Twin._bvh(m) for n, m in moving.items()}
    # Square glass collides with the scene in its actual modeled dimensions.
    carry_shape = translated_box(GLASS, (0, 0, geom["offsets_mm"]["cup"][2] - GLASS[2] / 2))
    envelope = envelope_bvh = None
    cone_bvh = twin.Twin._bvh(cone_mesh)
    lab2_layout = json.loads((twin.LAB / "slot-picker/layout.json").read_text())
    model = twin.Twin(layout=lab2_layout)
    model.scene["robot base"] = model.arm.meshes["base_link"].copy().apply_translation((model.arm.J1_X, 0, 0))
    holders = {name: next(h for h in lab2_layout["holders"] if h["name"] == holder)
               for name, holder in lab2_layout["cycle"]["roles"].items()}
    workspace_cell = lab2_layout["cycle"]["workstation_cell"]
    workspace_xy = cell_point(twin, workspace_cell)[:2]
    ws_floor = pocket_floor(twin, model, holders["workstation"]["name"], workspace_cell)
    # Same CAD stack heights as sim/dry_run.py. Battery measured-height case
    # is evaluated separately below, with the whole robot path recomputed.
    occupied = {cell for holder in lab2_layout["holders"] for cell in holder["cells"]}
    auxiliary = {"purge cup holder": ("F+2", "03_Gridfinity_1x1_Purge_Cup_Sarstedt_30ml.stl"),
                 "nozzle park": ("F+3", "04_Gridfinity_1x1_Nozzle_Dark_Park_PROTOTYPE.stl")}
    for name, (cell, filename) in auxiliary.items():
        if cell in occupied:
            raise ValueError(f"Proposed auxiliary cell is occupied: {cell}")
        fixture = trimesh.load_mesh(src / KIT_STL / filename)
        x, y = twin.cell_model(cell)
        fixture.apply_translation((x, y, twin.GRID_TOP))
        fixture.apply_transform(twin.grid_matrix())
        model._settle(fixture)
        model.scene[name] = fixture
    original_scene = dict(model.scene)
    model_origin_shift = model.HZ - twin.MOTOR_LEN - 14

    def site(name, role, cell, feature, z, yaw):
        xy = cell_point(twin, cell)[:2]
        off = np.asarray(geom["offsets_mm"][feature])
        rot = trimesh.transformations.rotation_matrix(math.radians(yaw), (0, 0, 1))
        xy -= rot[:2, :2] @ off[:2]
        return {"name": name, "pose": [*xy, z - model_origin_shift - off[2], yaw],
                "z_surface_mm": z, "cell": cell, "role": role}

    grid = twin.grid_matrix()
    grid_yaw = math.atan2(grid[1, 0], grid[0, 0])

    def glass_mesh(x, y, base_z):
        transform = trimesh.transformations.rotation_matrix(grid_yaw, (0, 0, 1))
        transform[:3, 3] = (x, y, base_z + GLASS[2] / 2)
        return trimesh.creation.box(GLASS, transform=transform)

    def inspect(pose, carried, pickup_glass, curing):
        x, y, z, r = pose
        ok, reason, joints = kin.check(x, y, z)
        if not ok:
            return ["kin: " + reason], [], None
        if abs(r - joints[0]) > J4_MAX:
            return [f"kin: J4 {r-joints[0]:.1f} deg"], [], None
        arm_parts = model.pose_meshes(x, y, z, r, joints)
        arm_parts.pop("cup")
        flange_pose = arm_parts["arm link5"][1].copy()
        flange_pose[:3, 3] = (x, y, z + model_origin_shift)
        rotating = {n: (m, flange_pose, meshes[n]) for n, m in moving.items()}
        if carried:
            rotating["carried_glass"] = (envelope, flange_pose, envelope_bvh)
        parts = rotating | {n: (m, tf, model._arm_bvh[n]) for n, (m, tf) in arm_parts.items()}
        hits, optical_hits = [], []
        for n, (m, tf, geom_bvh) in parts.items():
            lo, hi = model._aabb(m, tf)
            moving_obj = None
            for target, other in model._scene_obj.items():
                if carried and target == pickup_glass:
                    continue
                # Base is fixed, and its intended mating to proximal links is built in.
                if target == "robot base" and n.startswith("arm "):
                    continue
                slo, shi = model.scene[target].bounds
                if (lo > shi).any() or (hi < slo).any():
                    continue
                moving_obj = moving_obj or obj(geom_bvh, tf)
                if collides(moving_obj, other):
                    hits.append(n + " / " + target)
        for n, (m, tf, geom_bvh) in rotating.items():
            if n == "Dobot_flange":
                continue  # intended interface at J4
            lo, hi = model._aabb(m, tf)
            for target, (other, otf) in arm_parts.items():
                if target == "arm link5" and n == "Adapter":
                    # The adapter's flange connection is evaluated in build.py.
                    continue
                olo, ohi = model._aabb(other, otf)
                if (lo > ohi).any() or (hi < olo).any():
                    continue
                if collides(obj(geom_bvh, tf), obj(model._arm_bvh[target], otf)):
                    hits.append(n + " / " + target)
        if curing:
            uv = obj(cone_bvh, flange_pose)
            sample_glass = translated_box(GLASS, (*workspace_xy, model.scene["AtomS3"].bounds[1, 2] + GLASS[2] / 2))
            for target, other in model._scene_obj.items():
                if target in ("AtomS3", "workstation glass"):
                    continue  # intended illumination target
                if collides(uv, other):
                    optical_hits.append(target)
            # Verify the axis lands in the intended glass footprint at cure height.
            spot = trimesh.transformations.transform_points(
                [geom["offsets_mm"]["uv_spot"]], flange_pose)[0]
            if not np.allclose(spot[:2], sample_glass.bounds.mean(axis=0)[:2], atol=0.02):
                optical_hits.append("UV axis target mismatch")
        return sorted(set(hits)), optical_hits, joints

    def move(start, end, carrying, glass, curing=False):
        a, b = np.array(start), np.array(end)
        steps = max(1, math.ceil(np.linalg.norm(a[:3] - b[:3]) / STEP_MM),
                    math.ceil(abs(a[3] - b[3]) / 2))
        counts = Counter()
        first = {}
        optical = []
        for i in range(steps + 1):
            pose = a + (b - a) * i / steps
            hits, blocked, _ = inspect(pose, carrying, glass, curing and i == steps)
            for hit in hits:
                counts[hit] += 1
                first.setdefault(hit, pose.round(3).tolist())
            optical += blocked
        return {"samples": steps + 1, "hits": dict(counts), "first_pose": first,
                "cure_obstacles": optical}

    def evaluate(battery_height, yaw, input_cell, output_cell, travel_z):
        model.scene = dict(original_scene)
        atom_top = ws_floor + battery_height + 12.9
        model.scene["battery"] = translated_box((24.04, 24.01, battery_height),
                                                (*workspace_xy, ws_floor + battery_height / 2))
        model.scene["AtomS3"] = translated_box((24, 24, 12.9),
                                               (*workspace_xy, ws_floor + battery_height + 12.9 / 2))
        inp = holders["input"]["name"]
        for cell in holders["input"]["cells"]:
            pt = cell_point(twin, cell)
            floor = pocket_floor(twin, model, inp, cell)
            model.scene["glass " + cell] = glass_mesh(*pt[:2], floor)
        # Fixed-yaw scans keep the glass aligned with its original pocket.
        carrying_turn = trimesh.transformations.rotation_matrix(
            grid_yaw - math.radians(yaw), (0, 0, 1))
        nonlocal envelope, envelope_bvh
        envelope = carry_shape.copy().apply_transform(carrying_turn)
        envelope_bvh = twin.Twin._bvh(envelope)
        pickup = "glass " + input_cell
        surface_in = pocket_floor(twin, model, inp, input_cell)
        surface_out = pocket_floor(twin, model, holders["output"]["name"], output_cell)
        work_glass_top = atom_top + GLASS[2]
        stations = [
            site("dispense dry +20 mm", "workstation", workspace_cell, "nozzle", atom_top + 20, yaw),
            site("pick glass at gap", "input", input_cell, "cup", surface_in + GLASS[2] + CONTACT_GAP, yaw),
            site("place on Atom at gap", "workstation", workspace_cell, "cup", work_glass_top + CONTACT_GAP, yaw),
            site("UV spot", "workstation", workspace_cell, "uv_spot", work_glass_top, yaw),
            site("pick from Atom at gap", "workstation", workspace_cell, "cup", work_glass_top + CONTACT_GAP, yaw),
            site("output at gap", "output", output_cell, "cup", surface_out + GLASS[2] + CONTACT_GAP, yaw),
        ]
        moves = []
        last = None
        carried = False
        model._build_fcl()
        for index, station in enumerate(stations):
            pose = station["pose"]
            above = [pose[0], pose[1], max(travel_z, pose[2] + 20), pose[3]]
            if last is not None:
                moves.append({"label": "travel to " + station["name"],
                              **move(last, above, carried, pickup)})
            moves.append({"label": "approach " + station["name"],
                          **move(above, pose, carried, pickup, index == 3)})
            if index == 1:
                model.scene.pop(pickup)
                carried = True
            elif index == 2:
                model.scene["workstation glass"] = glass_mesh(*workspace_xy, atom_top)
                carried = False
            elif index == 4:
                model.scene.pop("workstation glass")
                carried = True
            elif index == 5:
                xy = cell_point(twin, output_cell)[:2]
                model.scene["output glass"] = glass_mesh(*xy, surface_out)
                carried = False
            if index in (1, 2, 4, 5):
                model._build_fcl()
            moves.append({"label": "retreat " + station["name"],
                          **move(pose, above, carried, pickup)})
            last = above
        return {"battery_mm": battery_height, "yaw_deg": yaw, "travel_z": travel_z,
                "stations": stations, "moves": moves}

    routes = [(twin.TOOL_R, "D-1", "D+3"), (50.0, "D-2", "D+4")]
    if yaw is not None:
        routes = [(yaw, input_cell or "D-2", output_cell or "D+4")]
    cases = [evaluate(height, r, entry, exit_, travel_z)
             for r, entry, exit_ in routes for height in (18.0, 21.97)]
    for case in cases:
        n = sum(m["samples"] for m in case["moves"])
        hits = Counter(h for m in case["moves"] for h in m["hits"])
        print(case["yaw_deg"], case["battery_mm"], n, dict(hits), flush=True)
    result = {"sampling_step_mm": STEP_MM, "j4_limit_with_margin_deg": J4_MAX,
              "pickup_and_release_gap_mm": CONTACT_GAP,
              "auxiliary_cells": {n: cell for n, (cell, _) in auxiliary.items()},
              "scenarios": cases}
    (out / "motion-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", type=Path, default=TOOL.parents[1])
    ap.add_argument("--output", type=Path, default=TOOL)
    ap.add_argument("--mesh-folder", type=Path)
    ap.add_argument("--yaw", type=float)
    ap.add_argument("--input-cell")
    ap.add_argument("--output-cell")
    ap.add_argument("--travel-z", type=float, default=TRAVEL_Z)
    args = ap.parse_args()
    check(args.source.resolve(), args.output.resolve(), args.mesh_folder, args.yaw,
          args.input_cell, args.output_cell, args.travel_z)
