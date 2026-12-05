"""MG400 Lab 3 tool v9 (05.12.2026): Valve_holder_v1, one printed part that uses all 3 valve ports.

Replaces the teacher's valve mount ("mount" in Solenoid setup v4) AND the v7 Valve_adapter.
The valve stays exactly where v7 put it (motion-checked position), hanging upside down
under the plate, coil away from the forearm.

Plumbing (Raimo 05.12, ports read off the valve body: R near the coil, P middle, A far/big):
  A (y 14.9, 1.8 mm)  <- pump line (pressure / suction)
  P (y 11.1, 0.9 mm)  -> syringe
  R (y  7.3, 0.9 mm)  -> suction cup
  Unpowered: A-R, pump <-> cup, syringe sealed. Powered: P-A, pump <-> syringe, cup sealed.
  The syringe is relieved by switching the pump to suction while the valve is still powered
  (Raimo's decision 05.12: no atmosphere vent on the syringe branch).

Hardware: the teacher's clamp plate (seib), 3 x M4x40 pan head, 3 x M4 nuts, top washer
(the lower washer is no longer used: that space is now solid). Nuts drop into hex pockets
from the plate top. Column: 2 x M3x12 (05.12: M3 instead of M4, whose 4.0 thread would cut through the 4.0 peg). The holder has two pegs that go into the
bracket column's existing d4.4 holes from outside. The M3x12 goes in from the column's
inner counterbore and cuts its thread into the peg; the head pulls the holder tight against the column.

Hoses: 4/2.5 mm on all three ports, push-in sockets d4.15 x 10 with a tube stop, two keying
rings and an entry counterbore for Loctite / silicone. The valve face seals to the holder with
sealant (flat face, ports 3.8 mm apart).

Print: plate top on the bed (as v7 Valve_adapter). Wall grows up; channels <= 32 deg from
vertical; pegs are horizontal with a teardrop underside, so no supports are needed.

Usage: python build_v9.py <repo>/3d-print <out> <Solenoid setup v4 STEP>
"""
import json
import math
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
STEP = Path(sys.argv[3])
sys.path.insert(0, str(SRC / "lab3/tool/v7/src"))
sys.path.insert(0, str(SRC / "lab3/tool/v8/src"))
sys.argv = [sys.argv[0], str(SRC), str(OUT), str(STEP), "-1"]     # build_v7 reads argv at import (coil -1 as v7)
import build_v7 as v7  # noqa: E402
import cadquery as cq  # noqa: E402
import numpy as np  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402

TEACHER_FACE = -15.9                       # valve port face / mount top, teacher frame
PORTS = {"R": (0.0, 7.3, 1.6), "P": (0.0, 11.1, 1.6), "A": (0.0, 14.9, 2.0)}   # teacher xy, channel d
# Sockets in the free sectors between the 3 valve bolts (bolts at 90/210/330 deg on the 29 mm circle
# around the valve centre (0, 10.6)): 6.5 mm out at 270 (R), 150 (P) and 30 deg (A).
SOCKETS = {"R": (-0.0, 4.1), "P": (-5.63, 13.85), "A": (5.63, 13.85)}   # teacher xy, socket axis
TUBE_D, TUBE_DEPTH, GLUE_D, GLUE_DEPTH = 4.15, 10.0, 5.6, 2.0
NUT_AF, NUT_M = 7.0, 3.2
PEG_D, PEG_LEN = 4.0, 9.5                  # column hole d4.4; 10.2 from outer face to counterbore floor
PILOT_D = 2.5                              # M3 self-tapping in PLA; 0.5 mm wall left around the thread
SCREW_L = 12.0


def tz(z_teacher):
    return v7.Z_PLATE_BOT + (v7.T_EAR_FACE - z_teacher)


def txyz(x, y, z_teacher):
    xy = v7.teacher_xy(x, y)
    return np.array((xy[0], xy[1], tz(z_teacher)))


def rod(p0, p1, r):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    return cq.Solid.makeCylinder(r, float(np.linalg.norm(d)), cq.Vector(*p0), cq.Vector(*(d / np.linalg.norm(d))))


def ball(p, r):
    return cq.Solid.makeSphere(r, cq.Vector(*p), angleDegrees1=-90, angleDegrees2=90)


def teacher_parts():
    a = cq.importers.importStep(str(STEP))
    sols = [x for v in a.vals() for x in v.Solids()]
    pick = lambda vol, tol: [s for s in sols if abs(s.Volume() - vol) < tol]
    mount = pick(9728, 20)[0]
    washers = pick(736.4, 2)
    top_washer = max(washers, key=lambda s: s.BoundingBox().zmax)
    bolts = pick(588.6, 2)
    valve = [s for s in sols if all(abs(s.Volume() - v) > t for v, t in
                                    ((9728, 20), (2930, 10), (736.4, 2), (588.6, 2), (116.8, 2)))]
    return mount, pick(2930, 10)[0], top_washer, bolts, valve


def filled_mount(mount):
    """Teacher's mount with its two tube bores, toothpick holes, bottom recess, R vent and seats filled."""
    fills = [v7.cyl(2.3, -31.0, -16.4, (0, 11.0)), v7.cyl(2.3, -31.0, -16.4, (0, 15.0)),
             v7.cyl(6.3, -31.0, -27.8, (0, 10.5)), v7.cyl(3.3, -31.0, -27.8, (0, 13.0)),
             v7.cyl(1.75, -16.6, -15.9, (0, 11.1)),
             v7.cyl(1.4, -28.0, -15.9, (0, 7.3)),            # d2.4 exhaust vent under R
             v7.cyl(1.8, -16.6, -15.9, (0, 14.9))]           # d3.2 seat under A
    for y, half in ((9.0, 15.09), (16.53, 14.31)):
        fills.append(cq.Solid.makeCylinder(1.2, 2 * half, cq.Vector(-half, y, -25.8), cq.Vector(1, 0, 0)))
    bb = mount.BoundingBox()
    lim = cq.Solid.makeBox(bb.xlen, bb.ylen, bb.zlen, cq.Vector(bb.xmin, bb.ymin, bb.zmin))
    m = mount
    for f in fills:
        m = m.fuse(f.intersect(lim))
    return m.clean()


def peg_profile_solid(zz):
    """Peg along PERP from the column's outer face inward; teardrop flat toward tool +z
    (that is down when printed plate-top-down)."""
    r = PEG_D / 2
    pts = [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(math.radians(-45), math.radians(225), 40)]
    tip = r * math.sqrt(2)
    cut_at = 1.95                                   # flat corners at r 2.14 < hole r 2.2
    w = tip - cut_at
    pts = pts + [(-w, -cut_at), (w, -cut_at)]       # arc -45..225 deg, then the truncated point
    poly = Polygon(pts).buffer(0)
    # local (u, v): u along DIR, v along -z (teardrop point down in local v = toward tool +z)
    s0, s1 = v7.COL_W_PERP / 2 - PEG_LEN, v7.COL_W_PERP / 2 + 0.5
    wire = cq.Wire.makePolygon([cq.Vector(*(v7.COL_C + v7.DIR * u + v7.PERP * s0), zz - v) for u, v in poly.exterior.coords],
                               close=True)
    return cq.Solid.extrudeLinear(cq.Face.makeFromWires(wire), cq.Vector(*(v7.PERP * (s1 - s0)), 0))


def make_holder(mount):
    # Plate + wall as v7 make_adapter (outline, thickness, wall), without its cuts.
    from shapely.geometry import Point
    from shapely.ops import unary_union
    ears = [Point(*v7.teacher_xy(x, y)).buffer(5.1 + 1.5, 32) for x, y in v7.T_BOLTS]
    puck = Point(*v7.P_VALVE).buffer(15.1 + 1.5, 64)
    C, D, Pp = v7.COL_C, v7.DIR, v7.PERP
    wall_top = Polygon([tuple(C + D * a * v7.WALL_W / 2 + Pp * b) for a, b in
                        ((-1, v7.COL_W_PERP / 2), (1, v7.COL_W_PERP / 2), (1, v7.COL_W_PERP / 2 + v7.WALL_T),
                         (-1, v7.COL_W_PERP / 2 + v7.WALL_T))])
    outline = v7.rounded(unary_union(ears + [puck, wall_top]).convex_hull, 2.0, 2.0)
    keep = Polygon([tuple(C + D * a * 200 + Pp * b) for a, b in
                    ((-1, v7.COL_W_PERP / 2), (1, v7.COL_W_PERP / 2), (1, 200), (-1, 200))])
    # 2.1 mm deeper than v7: fills the gap between the mount underside (teacher z -27.9) and the plate.
    plate = v7.poly_solid(outline.intersection(keep).simplify(0.1), v7.Z_PLATE_BOT - 2.1, v7.Z_PLATE_TOP)
    wall = v7.box_along(v7.WALL_W, v7.WALL_T, v7.WALL_BOT, v7.Z_PLATE_TOP, C + Pp * (v7.COL_W_PERP / 2 + v7.WALL_T / 2), v7.ANG)
    body = v7.to_tool(filled_mount(mount)).fuse(plate, wall).clean()
    for zz in v7.WALL_BOLT_Z:
        body = body.fuse(peg_profile_solid(zz))
    uncut = body.clean()

    cuts = {}
    # Valve bolts: through, nuts dropped into hex pockets from the plate top (M4x40 unchanged).
    nut_floor = tz(-30.35) - 0.1
    for i, (x, y) in enumerate(v7.T_BOLTS):
        xy = v7.teacher_xy(x, y)
        cuts[f"bolt_{i}"] = v7.cyl(2.2, tz(TEACHER_FACE) - 1, v7.Z_PLATE_TOP + 1, xy).fuse(
            v7.hex_prism(NUT_AF + 0.3, nut_floor, v7.Z_PLATE_TOP + 1, xy, v7.PHI))
    # Channels and sockets.
    z_face = tz(TEACHER_FACE)
    z_sb = v7.Z_PLATE_TOP - TUBE_DEPTH
    for k, (px, py, cd) in PORTS.items():
        sx, sy = SOCKETS[k]
        a0 = txyz(px, py, TEACHER_FACE + 0.5)                 # 0.5 below the face (tool z is flipped)
        a1 = txyz(px, py, TEACHER_FACE - 2.0)                 # 2 mm straight in
        a2 = np.array((*v7.teacher_xy(sx, sy), z_sb + 0.2))
        ch = rod(a0, a1, cd / 2).fuse(ball(a1, cd / 2), rod(a1, a2, cd / 2), ball(a2, cd / 2))
        sxy = v7.teacher_xy(sx, sy)
        sock = v7.cyl(TUBE_D / 2, z_sb, v7.Z_PLATE_TOP + 1, sxy)
        for zz in (z_sb + 3.0, z_sb + 6.0):
            sock = sock.fuse(v7.cyl(TUBE_D / 2 + 0.45, zz, zz + 1.2, sxy))
        sock = sock.fuse(v7.cyl(GLUE_D / 2, v7.Z_PLATE_TOP - GLUE_DEPTH, v7.Z_PLATE_TOP + 1, sxy))
        sock = sock.fuse(v7.cone(GLUE_D / 2, GLUE_D / 2 + 0.8, v7.Z_PLATE_TOP - 0.8, v7.Z_PLATE_TOP + 0.01, sxy))
        cuts[f"channel_{k}"] = ch.clean()
        cuts[f"socket_{k}"] = sock.clean()
    # Peg pilots: screw from the column's inner counterbore floor.
    s_floor = -v7.COL_W_PERP / 2 + v7.CB_DEPTH
    for i, zz in enumerate(v7.WALL_BOLT_Z):
        cuts[f"pilot_{i}"] = v7.along_perp(PILOT_D / 2, s_floor + 0.5, s_floor + SCREW_L + 0.9, zz)
    h = uncut
    for c in cuts.values():
        h = h.cut(c)
    # Port letters engraved 0.6 mm in the plate top next to each socket.
    letters = []
    try:
        for k, (sx, sy) in SOCKETS.items():
            off = np.array(v7.teacher_xy(sx, sy)) - np.array(v7.P_VALVE)
            pos = np.array(v7.teacher_xy(sx, sy)) + 4.6 * (off / np.linalg.norm(off) if np.linalg.norm(off) > 1 else -v7.PERP)
            t = (cq.Workplane("XY").text(k, 4.0, -0.6, combine=False, halign="center", valign="center")
                 .val().translate((pos[0], pos[1], v7.Z_PLATE_TOP)))
            letters.append(t)
            h = h.cut(t)
    except Exception as e:  # font missing: no letters, everything else unchanged
        print("letters skipped:", e)
    return h.clean(), uncut, cuts, letters


def hardware(bolts, top_washer, clamp, valve):
    nuts = [v7.hex_prism(NUT_AF, tz(-30.35), tz(-30.35) + NUT_M, v7.teacher_xy(x, y), v7.PHI)
            .cut(v7.cyl(2.0, 0, 200, v7.teacher_xy(x, y))) for x, y in v7.T_BOLTS]
    screws = []
    s_floor = -v7.COL_W_PERP / 2 + v7.CB_DEPTH
    for zz in v7.WALL_BOLT_Z:
        screws.append(v7.along_perp(2.75, s_floor - 3.0, s_floor, zz).fuse(v7.along_perp(1.5, s_floor, s_floor + SCREW_L, zz)))
    T = v7.to_tool
    return {"Valve": T(cq.Compound.makeCompound(valve)), "Valve_clamp_teacher": T(clamp),
            "Washer_top_teacher": T(top_washer), "Valve_bolts_M4x40": T(cq.Compound.makeCompound(bolts)),
            "Valve_nuts_M4": cq.Compound.makeCompound(nuts), "Column_screws_M3x12": cq.Compound.makeCompound(screws)}


def hoses():
    head = np.array((v7.SX, v7.SY))
    z0 = v7.Z_PLATE_TOP - TUBE_DEPTH
    p = np.array(v7.teacher_xy(*SOCKETS["P"]))
    a = np.array(v7.teacher_xy(*SOCKETS["A"]))
    r = np.array(v7.teacher_xy(*SOCKETS["R"]))
    top = v7.rel(v7.BOSS_TOP)
    to_head = v7.hose([(*p, v7.Z_PLATE_TOP), (*((p + head) / 2), top + 32), (*head, top)],
                      z_in=z0, z_out=v7.rel(v7.BOSS_TOP - v7.TUBE_DEPTH))
    centre = np.array(v7.P_VALVE)

    def out(q):                     # stub: straight up, then away from the valve centre
        d = (q - centre) / np.linalg.norm(q - centre)
        return v7.hose([(*q, v7.Z_PLATE_TOP), (*q, v7.Z_PLATE_TOP + 20), (*(q + d * 8), v7.Z_PLATE_TOP + 45)], z_in=z0)
    return {"Hose_P_to_syringe": to_head, "Hose_A_pump_stub": out(a), "Hose_R_cup_stub": out(r)}


def main():
    import build_v8 as v8
    parts, direct, bare, report = v7.v1.make_tool(SRC)
    holes = [np.array(q) for q in report["flange_hole_centers_mm"]]
    mount, clamp, top_washer, bolts, valve = teacher_parts()
    holder, uncut, cuts, letters = make_holder(mount)
    assert holder.isValid() and len(holder.Solids()) == 1, "holder not one valid solid"
    hw = hardware(bolts, top_washer, clamp, valve)
    hs = hoses()
    bracket = v7.make_bracket(holes)
    head = v8.make_head_v5()
    housing, keeper = v7.make_lamp_holder(), v7.make_keeper()
    led, sink = v7.lamp_envelopes()
    others = {"Bracket_v3": bracket, "Head_v5": head, "UV_lamp_holder_v3": housing, "UV_lamp_keeper": keeper,
              "LED_envelope": led, "Heat_sink_envelope": sink,
              **{n: s for n, s in parts.items() if n in ("Cup_metal_envelope", "Cup_rubber_envelope", "Tip_envelope",
                                                          "XIAO_camera", "Flange_reference")}}
    ov = v7.ov
    valve_group = ("Valve", "Valve_clamp_teacher", "Washer_top_teacher", "Valve_bolts_M4x40")
    overlaps = {}
    for n, s in {**others, **{k: hw[k] for k in valve_group}}.items():
        overlaps[f"Valve_holder_v1 x {n}"] = round(ov(holder, s), 3)
    for hn, hsol in hs.items():
        for n, s in {**others, **hw}.items():
            if n == "Head_v5" and hn == "Hose_P_to_syringe":
                continue                                     # pushed into the head's bore
            v = ov(hsol, s)
            if v > 0.05:
                overlaps[f"{hn} x {n}"] = round(v, 2)
    for i in range(2):
        overlaps[f"Column_screw_{i} outside peg pilot+column holes"] = None
    screws_vs = round(ov(hw["Column_screws_M3x12"], bracket), 3)
    # Wall thickness between internal cuts (sockets with rings, channels, bolt+nut pockets).
    names = [n for n in cuts if not n.startswith("pilot")]
    gaps = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a.split("_")[1] == b.split("_")[1] and a[:4] != b[:4] and {a[:4], b[:4]} == {"chan", "sock"}:
                continue                                     # a channel opens into its own socket
            gaps[f"{a} - {b}"] = round(cuts[a].distance(cuts[b]), 2)
    # Each channel must stay inside the part except at its two open ends.
    inside = {}
    for k in PORTS:
        ch = cuts[f"channel_{k}"]
        inside[k] = round(ov(ch, uncut) / ch.Volume(), 3)
    # Nut pocket floor vs. bolt tip: the M4x40 must reach through the nut.
    bolt_top = max(b.BoundingBox().zmax for b in v7.to_tool(cq.Compound.makeCompound(bolts)).Solids())
    checks = {
        "date": "2026-12-05",
        "ports": {"A": "pump line", "P": "syringe", "R": "suction cup"},
        "holder_valid_single_solid": True,
        "overlaps_mm3": overlaps,
        "column_screws_vs_bracket_mm3": screws_vs,
        "camera_fov_overlap_mm3": round(ov(v7.fov_cone(), holder), 3),
        "uv_direct_ray_overlap_mm3": round(ov(direct, holder), 3),
        "min_wall_between_cuts_mm": gaps,
        "channel_fraction_inside_part": inside,
        "nut_pocket_floor_z": round(tz(-30.35) - 0.1, 2), "nut_top_z": round(tz(-30.35) + NUT_M, 2),
        "bolt_tip_z": round(bolt_top, 2), "plate_top_z": round(v7.Z_PLATE_TOP, 2),
        "peg": {"d": PEG_D, "len": PEG_LEN, "pilot_d": PILOT_D,
                "screw_in_peg_and_wall_mm": round(SCREW_L - (v7.COL_W_PERP - v7.CB_DEPTH - PEG_LEN) - 0.0, 2),
                "screw_tip_into_wall_mm": round(SCREW_L - (v7.COL_W_PERP - v7.CB_DEPTH), 2)},
        "channel_angle_from_vertical_deg": {
            k: round(math.degrees(math.atan2(math.dist(PORTS[k][:2], SOCKETS[k]),
                                             (v7.Z_PLATE_TOP - TUBE_DEPTH) - tz(TEACHER_FACE - 2.0))), 1) for k in PORTS},
        "letters_engraved": bool(letters),
        "solid_pla_g": round(0.00124 * holder.Volume(), 1),
        "replaces": {"Valve_adapter_v7_g": 13.3, "Valve_mount_teacher_g": 12.1},
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "step").mkdir(exist_ok=True)
    (OUT / "stl").mkdir(exist_ok=True)
    cq.exporters.export(holder, str(OUT / "step/Valve_holder_v1.step"))
    p = holder.rotate((0, 0, 0), (1, 0, 0), 180)                 # plate top on the bed
    bb = p.BoundingBox()
    p = p.translate((125 - (bb.xmin + bb.xmax) / 2, 110 - (bb.ymin + bb.ymax) / 2, -bb.zmin))
    cq.exporters.export(p, str(OUT / "stl/Valve_holder_v1.stl"), tolerance=0.03, angularTolerance=0.1)
    asm = cq.Assembly(name="MG400_Lab3_v9_valve")
    col = {"Valve_holder_v1": (0.93, 0.45, 0.10), "Bracket_v3": (0.93, 0.45, 0.10), "Head_v5": (0.93, 0.45, 0.10),
           "Valve": (0.12, 0.12, 0.13), "Valve_clamp_teacher": (0.25, 0.25, 0.27)}
    for n, s in {"Valve_holder_v1": holder, **others, **hw, **hs}.items():
        asm.add(s, name=n, color=cq.Color(*col.get(n, (0.7, 0.7, 0.72))))
    asm.export(str(OUT / "step/mg400-tool-v9.step"))
    (OUT / "geometry-v9.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
