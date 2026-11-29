"""Build draft Fusion study STEP bodies from the published Lab 2 v3 STL (mm)."""

import json
import runpy
from itertools import product
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh

SRC = Path(__file__).resolve().parent
LAB = SRC.parents[1]
LAB2 = LAB.parent / "lab2"
ORIGINAL = LAB2 / "glass-input-holder/stl/glass-input-holder.stl"
CENTRES = tuple(product((-21.0, 21.0), repeat=2))
FLOOR, RIM = 4.0, 5.5
GLASS_WIDTH = 30.0
GLASS_THICKNESS = 1.2
GLASS_CLEARANCE = 0.15  # Draft, per side.
CUP_DIAMETER = 22.25
ATTACHMENT = 0.90  # Two nominal 0.45 mm extrusion roads, draft attachment stock.


def bounds_box(x0, y0, z0, x1, y1, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def square(x, y, width, bottom, top):
    h = width / 2
    return bounds_box(x - h, y - h, bottom, x + h, y + h, top)


def original_solid():
    mesh = trimesh.load_mesh(ORIGINAL)
    assert mesh.is_volume
    points = [cq.Vector(*point) for point in mesh.vertices]
    faces = [
        cq.Face.makeFromWires(cq.Wire.makePolygon([points[i] for i in tri], close=True))
        for tri in mesh.faces
    ]
    solid = cq.Solid.makeSolid(cq.Shell.makeShell(faces)).clean()
    assert solid.isValid()
    assert abs(solid.Volume() - mesh.volume) < 0.001
    return solid


def pocket_name(x, y):
    return ("Xplus" if x > 0 else "Xminus") + ("_Yplus" if y > 0 else "_Yminus")


def preserve_bodies(original):
    # Keep the feet, the midline seating ridges, and a continuous attachment layer.
    foot_band = square(0, 0, 84, -5, ATTACHMENT)
    body = original.intersect(foot_band).clean()
    assert len(body.Solids()) == 1
    pockets = {
        "Pocket_" + pocket_name(x, y): original.intersect(
            square(x, y, 37, FLOOR - ATTACHMENT, RIM + 0.1)
        ).clean()
        for x, y in CENTRES
    }
    return {"Gridfinity_feet_and_seating_ridges": body, **pockets}


def socket_wire(half_width, x, y, z):
    # Lab 2 socket CAD: same corner centre offset (17 mm) at every depth.
    section = cq.Sketch().rect(2 * half_width, 2 * half_width).vertices().fillet(half_width - 17)
    wafer = cq.Workplane("XY").placeSketch(section).extrude(0.05)
    return wafer.faces("<Z").val().outerWire().translate((x, y, z))


def grid_obstacle():
    levels = [(20.99, 0), (18.84, -2.15), (18.84, -3.95), (18.14, -4.65), (18.14, -6)]
    sockets = [
        cq.Solid.makeLoft([socket_wire(half, x, y, z) for half, z in levels], ruled=True)
        for x, y in CENTRES
    ]
    return square(0, 0, 84, -6, 0).cut(*sockets).clean()


def neighbour_envelopes():
    # Use the same nominal planar frame as Lab 2 cells.model; omit robot calibration.
    model = runpy.run_path(str(LAB2 / "calibration/cells.py"))["model"]

    layout = json.loads((LAB2 / "slot-picker/layout.json").read_text())["holders"]
    by_type = {item["type"]: item["cells"] for item in layout}
    reference = np.mean([model(cell) for cell in by_type["glass"]], axis=0)
    neighbours = {
        "atom": ("Neighbor_AtomS3", "atoms3-input-holder/stl/atoms3-input-holder.stl"),
        "workstation": ("Neighbor_workstation", "ready-parts-input-holder/stl/ready-parts-input-holder.stl"),
        "calibration": ("Neighbor_calibration", "gridfinity-calibration/stl/gridfinity-calibration.stl"),
    }
    result = {}
    for kind, (label, relative) in neighbours.items():
        x, y = np.mean([model(cell) for cell in by_type[kind]], axis=0) - reference
        lo, hi = trimesh.load_mesh(LAB2 / relative).bounds
        dx, dy = (hi - lo)[:2] / 2
        # The calibration STL already has rig-model Z. Its local origin is 7.28 mm higher.
        offset = 7.28 if kind == "calibration" else 0.0
        result[label] = bounds_box(x - dx, y - dy, lo[2] - offset, x + dx, y + dy, hi[2] - offset)
    return result


def obstacle_bodies():
    sweep = {}
    for x, y in CENTRES:
        glass = square(x, y, GLASS_WIDTH + 2 * GLASS_CLEARANCE, FLOOR, 20)
        cup = cq.Solid.makeCylinder(
            CUP_DIAMETER / 2 + 2.0, 72 - FLOOR - GLASS_THICKNESS, cq.Vector(x, y, FLOOR + GLASS_THICKNESS)
        )
        sweep["Glass_and_cup_" + pocket_name(x, y)] = glass.fuse(cup).clean()
    neighbours = neighbour_envelopes()
    # A local envelope limit outside the assigned four cells. Remove duplicates at neighbours.
    outer = square(0, 0, 94, 0, 16).cut(square(0, 0, 84, -1, 17), *neighbours.values()).clean()
    return {
        **sweep,
        "Grid_sockets_and_installation_boundary": grid_obstacle(),
        **neighbours,
        "Outside_assigned_2x2": outer,
    }


def export_and_check(name, named_shapes):
    assembly = cq.Assembly(name=name)
    solids = []
    for label, shape in named_shapes.items():
        assert shape.isValid(), label
        assert shape.Solids() and shape.Volume() > 0, label
        assembly.add(shape, name=label)
        solids.extend(shape.Solids())
    file = SRC / (name + ".step")
    assembly.export(str(file), "STEP")
    imported = cq.importers.importStep(str(file)).val()
    assert imported.isValid()
    assert len(imported.Solids()) == len(solids)
    assert abs(imported.Volume() - sum(s.Volume() for s in solids)) < 0.01
    return len(solids)


def main():
    source = original_solid()
    preserve = preserve_bodies(source)
    obstacles = obstacle_bodies()
    for label, shape in obstacles.items():
        overlap = source.intersect(shape).Volume()
        assert overlap < 0.01, (label, overlap)
        print(f"{label}: kattuvus originaaliga {overlap:.6f} mm³")
    for name, bodies in (("v3-preserve-draft", preserve), ("v3-obstacles-draft", obstacles)):
        print(f"{name}: {len(bodies)} rühma, {export_and_check(name, bodies)} tahkist")


if __name__ == "__main__":
    main()
