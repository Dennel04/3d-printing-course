"""MG400 Lab 3 tool v10 (06.12.2026): Valve_holder_v2 = Valve_holder_v1 with the teacher's valve face.

v1 filled the teacher mount's port recesses and left a plain flat face. v2 gives the face back the
teacher mount's interface ("Solenoid setup v4", mount top, teacher z -15.9) and adds a locating rim
taken from the valve's own outline:
  - P and A: d3.2 x 0.6 recesses, as in the teacher mount (there the 4 mm tubes ended 0.6 below them).
  - R: d2.4 x 0.6 recess, the teacher's R exhaust diameter.
    The recesses take the valve's port bosses or seals, and keep sealant out of the 0.9/1.8 ports.
  - Rim 1.0 mm high, 1.2 mm wall, 0.25 mm clearance around the valve body + coil (15.0 mm wide, body end
    at y 19.5). It clips to the mount outline, so on the coil side it ends at the mount edge (y -4.5) before
    the coil steps down (y -5.0). It puts the ports over the recesses even though the M4 bolts have play.
Everything else (plate, wall, pegs, M3 screws, channels, sockets, nuts) is v1 unchanged.

06.12.26 correction: Raimo seals the valve face with sealant and has no O-rings that small. The recesses only
shrink the sealing land around each port (P-A wall 0.6 mm), so the default build is now Valve_holder_v3:
the rim only, flat face around the ports as in v1. "recess" as the 4th argument still builds v2.

Usage: python build_v10.py <repo>/3d-print <out> <Solenoid setup v4 STEP> [recess]
"""
import json
import sys
from pathlib import Path

SRC, OUT, STEP = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
WITH_RECESS = len(sys.argv) > 4 and sys.argv[4] == "recess"
NAME = "Valve_holder_v2" if WITH_RECESS else "Valve_holder_v3"
sys.path.insert(0, str(SRC / "lab3/tool/v9/src"))
sys.argv = [sys.argv[0], str(SRC), str(OUT), str(STEP)]
import build_v9 as b9  # noqa: E402
import cadquery as cq  # noqa: E402

v7 = b9.v7
FACE = b9.TEACHER_FACE                     # -15.9
RECESS = {"R": ((0.0, 7.3), 2.4), "P": ((0.0, 11.1), 3.2), "A": ((0.0, 14.9), 3.2)}
RECESS_DEPTH = 0.6
if not WITH_RECESS:
    RECESS = {}
VALVE_HALF_W, VALVE_END_Y = 7.5, 19.5      # teacher model: body + coil x +-7.5, body ends y 19.5
CLEAR, RIM_T, RIM_H = 0.25, 1.2, 1.0


def mount_top_prism(mount, h):
    top = max((f for f in mount.Faces() if f.geomType() == "PLANE" and abs(f.Center().z - FACE) < 1e-3),
              key=lambda f: f.Area())
    return cq.Solid.extrudeLinear(top, cq.Vector(0, 0, h))


def face_features(mount):
    """Rim (to fuse) and recesses (to cut), teacher frame."""
    xi, yi = VALVE_HALF_W + CLEAR, VALVE_END_Y + CLEAR
    outer = cq.Solid.makeBox(2 * (xi + RIM_T), 60, RIM_H, cq.Vector(-(xi + RIM_T), yi + RIM_T - 60, FACE))
    inner = cq.Solid.makeBox(2 * xi, 60, RIM_H + 2, cq.Vector(-xi, yi - 60, FACE - 1))
    rim = outer.cut(inner).intersect(mount_top_prism(mount, RIM_H)).clean()
    recesses = {k: v7.cyl(d / 2, FACE - RECESS_DEPTH, FACE + RIM_H + 1, xy) for k, (xy, d) in RECESS.items()}
    return rim, recesses


def make_holder_v2(mount):
    h1, uncut1, cuts, letters = b9.make_holder(mount)
    rim, rec = face_features(mount)
    T = v7.to_tool
    h = h1.fuse(T(rim)).clean()
    for c in rec.values():
        h = h.cut(T(c))
    return h.clean(), h1, T(rim), {k: T(c) for k, c in rec.items()}, cuts


def main():
    import build_v8 as v8
    parts, direct, bare, report = v7.v1.make_tool(SRC)
    holes = [b9.np.array(q) for q in report["flange_hole_centers_mm"]]
    mount, clamp, top_washer, bolts, valve = b9.teacher_parts()
    holder, h1, rim, rec, cuts = make_holder_v2(mount)
    assert holder.isValid() and len(holder.Solids()) == 1, "holder not one valid solid"
    hw = b9.hardware(bolts, top_washer, clamp, valve)
    hs = b9.hoses()
    others = {"Bracket_v3": v7.make_bracket(holes), "Head_v5": v8.make_head_v5(),
              "UV_lamp_holder_v3": v7.make_lamp_holder(), "UV_lamp_keeper": v7.make_keeper()}
    led, sink = v7.lamp_envelopes()
    others.update({"LED_envelope": led, "Heat_sink_envelope": sink,
                   **{n: s for n, s in parts.items() if n in ("Cup_metal_envelope", "Cup_rubber_envelope",
                                                               "Tip_envelope", "XIAO_camera", "Flange_reference")}})
    ov = v7.ov
    valve_s = hw["Valve"]
    body = [s for s in valve_s.Solids()]
    overlaps = {f"{NAME} x {n}": round(ov(holder, s), 3)
                for n, s in {**others, **{k: hw[k] for k in ("Valve", "Valve_clamp_teacher", "Washer_top_teacher",
                                                             "Valve_bolts_M4x40")}}.items()}
    checks = {
        "date": "2026-12-06", "part": NAME,
        "base": "Valve_holder_v1 (v9) unchanged except the valve face",
        "holder_valid_single_solid": True,
        "overlaps_mm3": overlaps,
        "rim": {"height": RIM_H, "wall": RIM_T, "clearance_per_side": CLEAR,
                "inner_x": round(2 * (VALVE_HALF_W + CLEAR), 2), "inner_end_y_teacher": VALVE_END_Y + CLEAR,
                "gap_rim_to_valve_mm": round(rim.distance(valve_s), 3),
                "gap_rim_to_bolts_mm": round(rim.distance(hw["Valve_bolts_M4x40"]), 2),
                "gap_rim_to_clamp_mm": round(rim.distance(hw["Valve_clamp_teacher"]), 2)},
        "recesses": {k: {"d": d, "depth": RECESS_DEPTH, "teacher_xy": xy} for k, (xy, d) in RECESS.items()},
        "wall_between_recesses_mm": ({"R-P": round(rec["R"].distance(rec["P"]), 2),
                                      "P-A": round(rec["P"].distance(rec["A"]), 2)} if rec else None),
        "valve_solids_touching_face": len(body),
        "camera_fov_overlap_mm3": round(ov(v7.fov_cone(), holder), 3),
        "uv_direct_ray_overlap_mm3": round(ov(direct, holder), 3),
        "solid_pla_g": round(0.00124 * holder.Volume(), 1),
        "solid_pla_g_v1": round(0.00124 * h1.Volume(), 1),
    }
    for d in ("step", "stl"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    cq.exporters.export(holder, str(OUT / f"step/{NAME}.step"))
    p = holder.rotate((0, 0, 0), (1, 0, 0), 180)                 # plate top on the bed, as v1
    bb = p.BoundingBox()
    p = p.translate((125 - (bb.xmin + bb.xmax) / 2, 110 - (bb.ymin + bb.ymax) / 2, -bb.zmin))
    cq.exporters.export(p, str(OUT / f"stl/{NAME}.stl"), tolerance=0.03, angularTolerance=0.1)
    asm = cq.Assembly(name="MG400_Lab3_v10_valve")
    col = {NAME: (0.93, 0.45, 0.10), "Valve": (0.12, 0.12, 0.13), "Valve_clamp_teacher": (0.25, 0.25, 0.27)}
    for n, s in {NAME: holder, **others, **hw, **hs}.items():
        asm.add(s, name=n, color=cq.Color(*col.get(n, (0.7, 0.7, 0.72))))
    sfx = "" if WITH_RECESS else "-flat"
    asm.export(str(OUT / f"step/mg400-tool-v10{sfx}.step"))
    (OUT / f"geometry-v10{sfx}.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
