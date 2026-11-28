"""Build the Lab 3 CAD candidate and check its solid geometry (mm)."""

import argparse
import json
import math
from itertools import combinations
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh
from OCP.gp import gp_Trsf

TOOL = Path(__file__).resolve().parents[1]
KIT = "lab3/preprint-fit-tests-v2/STEP"
FLANGE_MESH = "sim/robot/meshes/mg400_end_flange.stl"
XIAO_STEP = "models/xiao-esp32s3-sense/xiao-esp32s3-sense.step"
XIAO_MESH = "sim/scene/xiao-esp32s3-sense-in-mount-v2.stl"

# +Z towards the motor, z=0 at the underside of the factory flange disc.
ADAPTER_T = 5.0
PCD = 30.0
THREAD_PHASE = 67.5
SCREW_D = 3.4
CUP_XY = (0.0, 0.0)
CUP_Z = -(66.2 - 2 + ADAPTER_T)  # Lab 2 twin point + candidate stack change
SYRINGE_XY = (51.0, 24.0)
TIP_Z = -53.0
CLIP_Z = 0.0
UV_XY = (-55.0, 0.0)
SHROUD_ROOF_Z = -21.0
SHROUD_BOTTOM_Z = -39.0
UV_Z = SHROUD_ROOF_Z - 1.6
APERTURE_Z = -47.0
APERTURE_R = 7.5
SOURCE_R = 2.0  # conservative source package envelope, no optical calibration
CURE_Z = -82.0
CAMERA_PLANE_Z = -82.0
BARREL_OD = 18.26
BARREL_ID = 15.75
BARREL_LENGTH = 91.4
LENGTH_WITH_TIP = 128.35
STRAIGHT = 73.8
FLANGE_T = 3.3
CUP_R = 22.25 / 2


def box(dx, dy, dz, x, y, z):
    return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z)).val()


def cyl(radius, z0, z1, xy=(0, 0)):
    return cq.Solid.makeCylinder(radius, z1 - z0, cq.Vector(*xy, z0))


def cone(r0, r1, z0, z1, xy):
    return cq.Solid.makeCone(r0, r1, z1 - z0, cq.Vector(*xy, z0))


def step(src, name):
    return cq.importers.importStep(str(src / name)).val()


def polar(angle, radius=PCD / 2):
    a = math.radians(angle)
    return np.array((radius * math.cos(a), radius * math.sin(a)))


def flange_interface(src):
    flange = trimesh.load_mesh(src / FLANGE_MESH)
    # In the Dobot mesh y=0 is the mounting face; (x,z) maps to tool (x,y).
    section = flange.section(plane_origin=(0, -3, 0), plane_normal=(0, 1, 0))
    holes = []
    for loop in section.discrete:
        xy = loop[:, [0, 2]]
        bounds = np.array((xy.min(axis=0), xy.max(axis=0)))
        diameter = float(np.ptp(bounds, axis=0).mean())
        if 2.45 < diameter < 2.55:
            holes.append(bounds.mean(axis=0))
    centers = [polar(THREAD_PHASE + 90 * i) for i in range(4)]
    assert len(holes) == 4
    errors = [min(np.linalg.norm(p - q) for q in holes) for p in centers]
    assert max(errors) < 0.05
    # Analytic interchange geometry. The original mesh is also used by the twin.
    solid = cyl(20, 0, 4).fuse(cyl(11, 4, 14))
    for i in range(4):
        solid = solid.cut(cyl(1.25, 0, 4, centers[i]))
        solid = solid.cut(cyl(1.6, 0, 4, polar(22.5 + 90 * i)))
    solid = solid.cut(cyl(4, 0, 14), cyl(1.5, 0, 4, (15, 0)))
    return solid, centers, errors


def camera_at_lab2_position(src):
    # Compare the manufacturer's STEP tessellation against the placed Lab 2 mesh.
    from scipy.spatial import cKDTree

    model = step(src, XIAO_STEP)
    lab2 = trimesh.load_mesh(src / XIAO_MESH)
    mesh = to_mesh(model)
    target = cKDTree(lab2.vertices)
    best = None
    for sx, sy, sz in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        rotation = np.eye(3)[[2, 0, 1]] * np.array((sx, sy, sz))[:, None]
        vertices = mesh.vertices @ rotation.T
        translation = lab2.bounds.mean(axis=0) - (vertices.min(0) + vertices.max(0)) / 2
        distances = target.query(vertices + translation)[0]
        error = float(np.median(distances))
        if best is None or error < best[0]:
            best = error, rotation, translation
    error, rotation, translation = best
    assert error < 0.4, error
    motor_to_tool = np.diag((-1, -1, 1))
    rotation = motor_to_tool @ rotation
    translation = motor_to_tool @ translation + (0, 0, 27)
    coefficients = np.column_stack((rotation, translation)).ravel().tolist()
    rigid = gp_Trsf()
    rigid.SetValues(*coefficients)
    return model.moved(cq.Location(rigid)), error


def to_mesh(shape, tolerance=0.12):
    vertices, faces = shape.tessellate(tolerance, 0.12)
    return trimesh.Trimesh([v.toTuple() for v in vertices], faces, process=True)


def make_tool(src):
    print("Flange and purchased parts", flush=True)
    flange, holes, errors = flange_interface(src)
    sx, sy = SYRINGE_XY
    ux, uy = UV_XY
    clip = step(src, KIT + "/02_Metcal_910B_Syringe_C_Clip_FIT_TEST.step")
    clip = clip.translate((sx, sy - 12, CLIP_Z))
    shroud = step(src, KIT + "/01_UV_Shroud_405nm_PROTOTYPE.step")
    shroud = shroud.rotate((0, 0, 0), (1, 0, 0), 180).translate((*UV_XY, SHROUD_ROOF_Z))
    # Keep the real v2 top and aperture, and trim the skirt that fouled the
    # workstation during glass pickup. The trim needs its own light test.
    shroud = shroud.cut(box(100, 100, 40, ux, uy, SHROUD_BOTTOM_Z - 20)).clean()
    adapter = cyl(20, -ADAPTER_T, 0)
    adapter = adapter.fuse(
        box(sx, 16, ADAPTER_T, (sx + 30) / 2, sy - 18, -ADAPTER_T / 2),
        box(15, 18, ADAPTER_T, sx - 17, sy - 20, -ADAPTER_T / 2),
        box(15, 18, ADAPTER_T, sx + 17, sy - 20, -ADAPTER_T / 2),
        box(24, 10, ADAPTER_T, -25, 0, -ADAPTER_T / 2),
        box(8, 10, 20, -34, 0, -11),
        box(26, 10, 3, ux + 13, 0, SHROUD_ROOF_Z + 1.5),
        cyl(21, SHROUD_ROOF_Z, SHROUD_ROOF_Z + 3, UV_XY),
    ).clean()
    assert len(adapter.Solids()) == 1, "Disconnected adapter plate"
    cup_top = -ADAPTER_T
    rubber_top = CUP_Z + 13.8
    cup_metal = cyl(20, cup_top - 4, cup_top).fuse(cyl(8, rubber_top, cup_top - 4))
    for xy in holes:
        adapter = adapter.cut(cyl(SCREW_D / 2, -ADAPTER_T, 0, xy))
        cup_metal = cup_metal.cut(cyl(SCREW_D / 2, cup_top - 4, cup_top, xy))
    for x in (sx - 17, sx + 17):
        adapter = adapter.cut(cyl(2.25, -ADAPTER_T, 0, (x, sy - 25)))
    adapter = adapter.cut(cyl(17.3, SHROUD_ROOF_Z, SHROUD_ROOF_Z + 3, UV_XY)).clean()
    metal_fitting = cq.Solid.makeCylinder(4.5, 12, cq.Vector(7.9, 0, rubber_top + 12),
                                         cq.Vector(1, 0, 0))
    cup_metal = cup_metal.fuse(metal_fitting).clean()
    cup = cone(CUP_R, 5.6, CUP_Z, rubber_top, CUP_XY)

    # Component envelope based on the 15.11 physical measurements.
    barrel_top = TIP_Z + LENGTH_WITH_TIP
    barrel_bottom = barrel_top - STRAIGHT
    body_bottom = barrel_top - BARREL_LENGTH
    barrel = cyl(BARREL_OD / 2, barrel_bottom, barrel_top, SYRINGE_XY)
    shoulder = cone(3.6, BARREL_OD / 2, body_bottom, barrel_bottom, SYRINGE_XY)
    collar = box(34.4, 22.6, FLANGE_T, sx, sy, barrel_top - FLANGE_T / 2)
    syringe = barrel.fuse(shoulder, collar).cut(cyl(BARREL_ID / 2, barrel_bottom, barrel_top, SYRINGE_XY))
    nozzle = cone(0.7, 3.6, TIP_Z, body_bottom, SYRINGE_XY)
    head_space = box(39, 34, 18, sx, sy, barrel_top + 9)
    led = cyl(9.95, UV_Z, UV_Z + 1.6, UV_XY)
    sink = box(24, 24, 9, ux, uy, UV_Z + 1.6 + 4.5)
    baffle = cyl(10.85, APERTURE_Z, SHROUD_ROOF_Z, UV_XY)
    # Limit outgoing rays while leaving the LED board and heat sink outside the tube.
    baffle = baffle.cut(cyl(APERTURE_R, APERTURE_Z, SHROUD_ROOF_Z, UV_XY),
                        cyl(10.2, UV_Z, SHROUD_ROOF_Z, UV_XY))
    print("Registering XIAO STEP", flush=True)
    camera, camera_registration = camera_at_lab2_position(src)
    parts = {
        "Flange_reference": flange, "Adapter": adapter, "Cup_metal_envelope": cup_metal,
        "Cup_rubber_envelope": cup, "C_clip_v2": clip, "Syringe_envelope": syringe,
        "Tip_envelope": nozzle, "Head_keepout": head_space, "LED_envelope": led,
        "Heat_sink_envelope": sink, "UV_shroud_candidate": shroud, "Aperture_candidate": baffle,
        "XIAO_camera": camera,
    }

    # The conservative cone beyond the exit aperture includes the opposite
    # emitter edge. The bare FWHM comparison uses the LED's 130° datasheet value.
    length = APERTURE_Z - CURE_Z
    slope = (SOURCE_R + APERTURE_R) / (UV_Z - APERTURE_Z)
    direct = cone(APERTURE_R + length * slope, APERTURE_R, CURE_Z, APERTURE_Z, UV_XY)
    bare = cone(SOURCE_R + (UV_Z - CURE_Z) * math.tan(math.radians(65)),
                SOURCE_R, CURE_Z, UV_Z, UV_XY)
    targets = ("Cup_metal_envelope", "Cup_rubber_envelope", "Tip_envelope", "Syringe_envelope")
    optical = {name: {"bare_overlap_mm3": volume(bare, parts[name]),
                      "exit_overlap_mm3": volume(direct, parts[name]),
                      "exit_clearance_mm": direct.distance(parts[name])}
               for name in targets}
    # Coarse vertical servicing tests. The side-in snap path needs physical deformation.
    print("Checking access and solid intersections", flush=True)
    access = {}
    for name, direction, distance, check_against in (
        ("Head_keepout", (0, 0, 1), 25, ("Adapter", "C_clip_v2", "XIAO_camera")),
        ("Syringe_envelope", (0, 0, 1), 30, ("Adapter", "C_clip_v2", "XIAO_camera")),
    ):
        samples = [(z, other, volume(parts[name].translate(tuple(z * q for q in direction)), parts[other]))
                   for z in range(1, distance + 1) for other in check_against]
        access[name] = [{"step_mm": z, "obstacle": other, "overlap_mm3": v}
                        for z, other, v in samples if v > 0.05][:10]
    access["Flange_driver_clearance"] = {
        "tested_diameter_mm": 6.0,
        "overlaps_mm3": [volume(cyl(3, -25, -9, xy), adapter.fuse(cup_metal)) for xy in holes],
    }

    # Camera aim at the default orientation of the J4 shaft relative to the housing.
    # Center of the lens is estimated from the lower face of the registered CAD.
    cam_mesh = to_mesh(camera)
    lower_face = cam_mesh.vertices[cam_mesh.vertices[:, 2] < cam_mesh.bounds[0, 2] + 0.5]
    lens_xy = (lower_face[:, :2].min(axis=0) + lower_face[:, :2].max(axis=0)) / 2
    offsets = {"cup": [*CUP_XY, CUP_Z], "nozzle": [*SYRINGE_XY, TIP_Z],
               "uv_spot": [*UV_XY, CURE_Z], "camera_center": [*lens_xy, CAMERA_PLANE_Z]}
    overlaps = []
    # XIAO contains many intricate vendor bodies. Filter by bounding boxes
    # before evaluating its intersections with the larger tool bodies.
    for (a, sa), (b, sb) in combinations(parts.items(), 2):
        v = volume(sa, sb)
        if v > 0.05:
            overlaps.append({"a": a, "b": b, "mm3": v})
    plastic = {n: 0.00124 * parts[n].Volume() for n in
               ("Adapter", "C_clip_v2", "UV_shroud_candidate", "Aperture_candidate")}
    # Use reference mass plus solid-volume plastic estimate, separately from
    # unfinished assembly and load-budget fields.
    measured = {"cup_assembly": 42.03, "empty_barrel": 6.33, "xiao": 4.05, "glass": 1.70}
    result = {"offsets_mm": offsets, "flange_hole_centers_mm": [p.tolist() for p in holes],
              "flange_max_center_error_mm": max(errors), "camera_registration_median_mm": camera_registration,
              "overlaps": overlaps, "access": access, "optical_comparison": optical,
              "led_to_tip_mm": math.dist((*UV_XY, UV_Z), (*SYRINGE_XY, TIP_Z)),
              "exit_radius_on_cure_plane_mm": APERTURE_R + length * slope,
              "measured_subtotal_g": sum(measured.values()), "measured_g": measured,
              "reference_head_g": 24.05, "table_valve_g": 68.84,
              "solid_pla_estimate_g": plastic, "nominal_payload_limit_g": 500,
              "payload_g": None}
    return parts, direct, bare, result


def volume(a, b):
    a_box, b_box = a.BoundingBox(), b.BoundingBox()
    if any(min(getattr(a_box, axis + "max"), getattr(b_box, axis + "max"))
           <= max(getattr(a_box, axis + "min"), getattr(b_box, axis + "min")) + 1e-6
           for axis in "xyz"):
        return 0.0
    return sum(v.Volume() for v in a.intersect(b).Solids())


def export(src, out, motion_meshes_only=False, motion_mesh_dir=None):
    parts, direct, bare, report = make_tool(src)
    out.mkdir(parents=True, exist_ok=True)
    if motion_meshes_only or motion_mesh_dir is not None:
        scratch = out if motion_meshes_only else motion_mesh_dir
        scratch.mkdir(parents=True, exist_ok=True)
        for name, shape in parts.items():
            if name not in ("Flange_reference", "XIAO_camera"):
                to_mesh(shape).export(scratch / f"{name}.stl")
        to_mesh(direct).export(scratch / "optical.stl")
        (scratch / "geometry-v1.json").write_text(json.dumps(report), encoding="utf-8")
        if motion_meshes_only:
            return
    assembly = cq.Assembly(name="MG400_Lab3_v1")
    for name, body in parts.items():
        assert body.isValid() and body.Solids(), name
        color = cq.Color(0.72, 0.72, 0.75)
        if name == "Head_keepout":
            color = cq.Color(0.8, 0.6, 0.1, 0.35)
        elif name in ("UV_shroud_candidate", "Aperture_candidate"):
            color = cq.Color(0.22, 0.22, 0.25)
        elif name == "Adapter":
            color = cq.Color(0.22, 0.55, 0.75)
        assembly.add(body, name=name, color=color)
    assembly.export(str(out / "mg400-tool-v1.step"))
    mesh = trimesh.util.concatenate([to_mesh(part) for part in parts.values()])
    stl = out / "stl"
    stl.mkdir(exist_ok=True)
    mesh.export(stl / "mg400-tool-v1.stl")
    cq.exporters.export(parts["Adapter"], str(out / "adapter-v1.step"))
    adapter_mesh = to_mesh(parts["Adapter"])
    assert adapter_mesh.is_watertight and adapter_mesh.is_winding_consistent
    assert len(parts["Adapter"].Solids()) == 1
    adapter_mesh.export(stl / "adapter-v1.stl")
    optical = cq.Assembly(name="Optical_check")
    optical.add(direct, name="Exit_aperture_envelope", color=cq.Color(0.5, 0.3, 0.9, 0.35))
    optical.add(bare, name="Bare_LED_comparison", color=cq.Color(0.8, 0.3, 0.5, 0.2))
    optical.export(str(out / "uv-envelopes-v1.step"))
    (out / "geometry-v1.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=TOOL.parents[1])
    parser.add_argument("--output", type=Path, default=TOOL)
    parser.add_argument("--motion-meshes-only", action="store_true")
    parser.add_argument("--motion-mesh-dir", type=Path)
    options = parser.parse_args()
    export(options.source.resolve(), options.output.resolve(),
           options.motion_meshes_only, options.motion_mesh_dir)
