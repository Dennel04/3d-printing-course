"""MG400 Lab 3 tool v11 (06.12.2026): Valve_holder_v4.

Valve_holder_v3 (v10) with the tube interface of the teacher's "Solenoid setup v5 (1.5 bar)" (05.12),
spread out so the bores no longer merge:

  - v5 brings three 4x2.5 tubes straight up to the three valve ports. The ports are 3.8 mm apart, so the
    v5 d4.2 tube bores overlap into one slot and the d3.2 tube stops leave 0.6 mm walls.
  - v11 keeps the v5 idea (tube right up to the valve, toothpicks lock the tubes, silicone seals the entry)
    but puts the tube bores in a row along the ports at 6.2 mm pitch: 2.0 mm wall between bores.
    A short fan (CH_L mm along the tube axis) joins each tube end to its port; that is the only place
    where air touches printed plastic.
  - Two d2.2 toothpick holes along the row, 2.7 mm off the tube axes (as in v5), press all three tubes.
  - Valve face: flat with the v10 locating rim (sealant, no recesses).
Plate, wall, pegs, M3 column screws, valve bolts and nut pockets are Valve_holder_v3 unchanged
(imported from build_v9 / build_v10, not copied).

Usage: python build_v11.py <repo>/3d-print <out> <Solenoid setup v5 STEP>
"""
import json
import math
import sys
from pathlib import Path

SRC, OUT, STEP = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
for sub in ("lab3/tool/v10/src", "lab3/tool/v9/src", "lab3/tool/v8/src", "lab3/tool/v7/src", "lab3/tool/src"):
    sys.path.insert(0, str(SRC / sub))
sys.argv = [sys.argv[0], str(SRC), str(OUT), str(STEP)]
import build_v9 as b9  # noqa: E402
import build_v10 as b10  # noqa: E402
import cadquery as cq  # noqa: E402
import numpy as np  # noqa: E402

v7 = b9.v7
NAME = "Valve_holder_v4"
FACE = b9.TEACHER_FACE                                  # -15.9, valve port face, teacher frame
PORTS = {"R": ((0.0, 7.3), 0.9), "P": ((0.0, 11.1), 0.9), "A": ((0.0, 14.9), 1.8)}   # teacher v5 valve
CH_D = {"R": 1.6, "P": 1.6, "A": 2.0}                   # fan channel d (ports 0.9 / 0.9 / 1.8)
BORE_D = 4.2                                            # teacher v5 tube_hole_d
WALL_MIN = 2.0
PITCH = BORE_D + WALL_MIN                               # 6.2
Y_P = 10.5                                              # P tube; A bore keeps ~2 mm to the y 25.1 nut pocket
STRAIGHT = 1.0                                          # channel leaves each port straight for 1 mm
CH_L = 4.0                                              # port face -> tube end (stop), along the tube axis
PICK_D, PICK_X, PICK_Z = 2.2, 2.7, -24.0                # teacher v5: d2.2 at x +-2.7 (tube ends at -16.5, picks at -22)
ENTRY_CHAMFER = 0.3
# Wall to the column: in v9/v10 it stands 0.6 mm off the mount block and joins the part only at the plate, so it
# prints as a free 6 x 20 mm fin 19 mm above everything else, with the upper peg cantilevered out of it.
SLIT_FILL = 1.6                                         # fills the 0.6 mm slit (0.5 into wall and block)
RIB_T, RIB_W, RIB_Z0 = 4.0, 10.0, 40.0                  # wedge on the fin under the block: 4 mm at the block, 0 at z 40


def wall_ties(z_block_bot, z_block_top):
    """Slit fill between the wall and the mount block, and a wedge rib below the block (tool frame)."""
    C, D, P = v7.COL_C, v7.DIR, v7.PERP
    s_in = v7.COL_W_PERP / 2 + v7.WALL_T               # wall face toward the block, along PERP from COL_C
    fill = v7.box_along(v7.WALL_W, SLIT_FILL, z_block_bot, z_block_top, C + P * (s_in + 0.3), v7.ANG)
    pts =[(s_in - 0.5, z_block_bot + 0.5), (s_in + RIB_T, z_block_bot + 0.5), (s_in - 0.5, RIB_Z0)]
    base = C - D * RIB_W / 2
    wire = cq.Wire.makePolygon([cq.Vector(*(base + P * s), z) for s, z in pts], close=True)
    rib = cq.Solid.extrudeLinear(cq.Face.makeFromWires(wire), cq.Vector(*(D * RIB_W), 0))
    return fill, rib


def tubes():
    return {"R": (0.0, Y_P - PITCH), "P": (0.0, Y_P), "A": (0.0, Y_P + PITCH)}


def teacher_parts_v5():
    a = cq.importers.importStep(str(STEP))
    sols = [x for v in a.vals() for x in v.Solids()]
    pick = lambda vol, tol: [s for s in sols if abs(s.Volume() - vol) < tol]
    known = ((8811.1, 5), (2929.8, 5), (736.4, 2), (588.6, 2), (116.8, 2), (306.3, 2), (71.5, 2))
    mount = pick(8811.1, 5)[0]
    top_washer = max(pick(736.4, 2), key=lambda s: s.BoundingBox().zmax)
    valve = [s for s in sols if all(abs(s.Volume() - v) > t for v, t in known)]
    return mount, pick(2929.8, 5)[0], top_washer, pick(588.6, 2), valve


def solid_mount(mount):
    """The v5 mount outline as a solid block (its merged tube slot, stops and toothpick holes filled)."""
    top = max((f for f in mount.Faces() if f.geomType() == "PLANE" and abs(f.Center().z - FACE) < 1e-3),
              key=lambda f: f.Area())
    return cq.Solid.extrudeLinear(cq.Face.makeFromWires(top.outerWire()), cq.Vector(0, 0, -12.0)).clean()


def channel(k, T):
    (px, py), _ = PORTS[k]
    tx, ty = T[k]
    r = CH_D[k] / 2
    a0 = b9.txyz(px, py, FACE + 0.5)                    # starts above the face: opens cleanly
    a1 = b9.txyz(px, py, FACE - STRAIGHT)
    a2 = b9.txyz(tx, ty, FACE - CH_L - 0.2)             # 0.2 into the bore floor
    return b9.rod(a0, a1, r).fuse(b9.ball(a1, r), b9.rod(a1, a2, r), b9.ball(a2, r)).clean()


def bore(k, T):
    xy = v7.teacher_xy(*T[k])
    z_end, z_top = b9.tz(FACE - CH_L), v7.Z_PLATE_TOP
    b = v7.cyl(BORE_D / 2, z_end, z_top + 1, xy)
    return b.fuse(v7.cone(BORE_D / 2, BORE_D / 2 + ENTRY_CHAMFER, z_top - ENTRY_CHAMFER, z_top + 0.01, xy)).clean()


def toothpick(sign, T, r=PICK_D / 2, y0=-14.0, y1=None):
    y1 = T["A"][1] + 2.5 if y1 is None else y1
    return b9.rod(b9.txyz(sign * PICK_X, y0, PICK_Z), b9.txyz(sign * PICK_X, y1, PICK_Z), r)


def make_holder(mount):
    T = tubes()
    b9.filled_mount = solid_mount                       # b9.make_holder: to_tool(filled_mount(mount))
    saved = dict(b9.PORTS), dict(b9.SOCKETS)
    b9.PORTS.clear()
    b9.SOCKETS.clear()                                  # no v9 channels / sockets / letters
    try:
        _, uncut, cuts9, _ = b9.make_holder(mount)
    finally:
        b9.PORTS.update(saved[0])
        b9.SOCKETS.update(saved[1])
    rim, _ = b10.face_features(mount)
    blk = v7.to_tool(solid_mount(mount)).BoundingBox()
    fill, rib = wall_ties(blk.zmin, blk.zmax)
    body = uncut.fuse(v7.to_tool(rim), fill, rib).clean()
    cuts = dict(cuts9)                                  # valve bolts + nut pockets + peg pilots
    for k in PORTS:
        cuts[f"channel_{k}"] = channel(k, T)
        cuts[f"bore_{k}"] = bore(k, T)
    cuts["toothpick_L"] = toothpick(-1, T)
    cuts["toothpick_R"] = toothpick(1, T)
    h = body
    for c in cuts.values():
        h = h.cut(c)
    for k, (tx, ty) in T.items():
        pos = v7.teacher_xy(tx + 6.0, ty)
        t = (cq.Workplane("XY").text(k, 4.0, -0.6, combine=False, halign="center", valign="center")
             .val().translate((pos[0], pos[1], v7.Z_PLATE_TOP)))
        h = h.cut(t)
    return h.clean(), body, cuts


def main():
    import build_v8 as v8
    T = tubes()
    parts, direct, bare, report = v7.v1.make_tool(SRC)
    holes = [np.array(q) for q in report["flange_hole_centers_mm"]]
    mount, clamp, top_washer, bolts, valve = teacher_parts_v5()
    holder, body, cuts = make_holder(mount)
    assert holder.isValid() and len(holder.Solids()) == 1, "holder not one valid solid"
    hw = b9.hardware(bolts, top_washer, clamp, valve)
    tube_s = {f"Tube_{k}": v7.cyl(2.0, b9.tz(FACE - CH_L), v7.Z_PLATE_TOP + 30, v7.teacher_xy(*T[k]))
              .cut(v7.cyl(1.25, 0, 200, v7.teacher_xy(*T[k]))) for k in T}
    picks = {f"Toothpick_{s}": toothpick(sg, T, r=1.0, y0=-18.0, y1=T["A"][1] + 2.2) for s, sg in (("L", -1), ("R", 1))}
    others = {"Bracket_v3": v7.make_bracket(holes), "Head_v5": v8.make_head_v5(),
              "UV_lamp_holder_v3": v7.make_lamp_holder(), "UV_lamp_keeper": v7.make_keeper()}
    led, sink = v7.lamp_envelopes()
    others.update({"LED_envelope": led, "Heat_sink_envelope": sink,
                   **{n: s for n, s in parts.items() if n in ("Cup_metal_envelope", "Cup_rubber_envelope",
                                                               "Tip_envelope", "XIAO_camera", "Flange_reference")}})
    ov = v7.ov
    overlaps = {f"{NAME} x {n}": round(ov(holder, s), 3)
                for n, s in {**others, **{k: hw[k] for k in ("Valve", "Valve_clamp_teacher", "Washer_top_teacher",
                                                             "Valve_bolts_M4x40")}}.items()}
    for n, s in {**tube_s, **picks}.items():
        for m, o in {**others, **hw}.items():
            v = ov(s, o)
            if v > 0.05:
                overlaps[f"{n} x {m}"] = round(v, 2)
    names = [n for n in cuts if not n.startswith("pilot")]
    gaps = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ka, kb = a.split("_")[-1], b.split("_")[-1]
            pair = {a.split("_")[0], b.split("_")[0]}
            if ka == kb and pair == {"channel", "bore"}:
                continue                                 # a channel opens into its own bore
            if pair == {"toothpick", "bore"}:
                continue                                 # the toothpicks press the tubes on purpose
            gaps[f"{a} - {b}"] = round(cuts[a].distance(cuts[b]), 2)
    inside = {k: round(ov(cuts[f"channel_{k}"], body) / cuts[f"channel_{k}"].Volume(), 3) for k in PORTS}
    pick_open = {s: round(1 - ov(cuts[f"toothpick_{s}"], body) / cuts[f"toothpick_{s}"].Volume(), 3) for s in ("L", "R")}
    checks = {
        "date": "2026-12-06", "part": NAME,
        "teacher_source": "Solenoid setup v5 (1.5 bar).f3z, KKallas/Narva-subjects 94b9a66 (05.12.2026)",
        "teacher_v5_problem": {"port_pitch": 3.8, "tube_hole_d": 4.2, "bores_overlap_mm": 0.4,
                               "tube_stop_d": 3.2, "wall_between_stops_mm": 0.6},
        "holder_valid_single_solid": True,
        "tube_pitch_mm": PITCH, "tubes_teacher_xy": T,
        "tube_depth_mm": round(v7.Z_PLATE_TOP - b9.tz(FACE - CH_L), 2),
        "air_in_print_path_mm": CH_L,
        "fan_angle_from_axis_deg": {k: round(math.degrees(math.atan2(math.dist(PORTS[k][0], T[k]), CH_L - STRAIGHT)), 1)
                                    for k in PORTS},
        "port_face_walls_mm": {"R-P": round(3.8 - (CH_D["R"] + CH_D["P"]) / 2, 2),
                               "P-A": round(3.8 - (CH_D["P"] + CH_D["A"]) / 2, 2)},
        "toothpick": {"d": PICK_D, "x": PICK_X, "teacher_z": PICK_Z,
                      "press_into_tube_mm": round(2.0 + PICK_D / 2 - PICK_X, 2), "open_fraction": pick_open},
        "min_wall_between_cuts_mm": dict(sorted(gaps.items(), key=lambda x: x[1])[:12]),
        "channel_fraction_inside_part": inside,
        "overlaps_mm3": overlaps,
        "camera_fov_overlap_mm3": round(ov(v7.fov_cone(), holder), 3),
        "uv_direct_ray_overlap_mm3": round(ov(direct, holder), 3),
        "solid_pla_g": round(0.00124 * holder.Volume(), 1),
    }
    for d in ("step", "stl"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    cq.exporters.export(holder, str(OUT / f"step/{NAME}.step"))
    p = holder.rotate((0, 0, 0), (1, 0, 0), 180)                 # plate top on the bed, as v1-v3
    bb = p.BoundingBox()
    p = p.translate((125 - (bb.xmin + bb.xmax) / 2, 110 - (bb.ymin + bb.ymax) / 2, -bb.zmin))
    cq.exporters.export(p, str(OUT / f"stl/{NAME}.stl"), tolerance=0.03, angularTolerance=0.1)
    asm = cq.Assembly(name="MG400_Lab3_v11_valve")
    col = {NAME: (0.93, 0.45, 0.10), "Valve": (0.12, 0.12, 0.13), "Valve_clamp_teacher": (0.25, 0.25, 0.27)}
    for n, s in {NAME: holder, **others, **hw, **tube_s, **picks}.items():
        c = (0.85, 0.85, 0.9) if n.startswith("Tube") else (0.86, 0.72, 0.5) if n.startswith("Tooth") \
            else col.get(n, (0.7, 0.7, 0.72))
        asm.add(s, name=n, color=cq.Color(*c))
    asm.export(str(OUT / "step/mg400-tool-v11.step"))
    (OUT / "geometry-v11.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
