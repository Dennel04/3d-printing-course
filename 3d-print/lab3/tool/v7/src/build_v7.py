"""MG400 Lab 3 tool v7 candidate (mm): v4 head + the teacher's valve mount (Solenoidklapi kinnitus)
hung from a printed adapter on the column.

Printed parts
  Bracket_v3     plate (flange hub, UV arm), open lower guide for the barrel,
                 column carrying the head and the valve. Prints flat, no supports.
  Head_v3        fixed syringe holder: ceiling the syringe top seats against,
                 O-ring plug hanging into the bore, M5 port for the 4 mm line,
                 ear bolted to the column top. Prints ceiling-down.
  Lock_ring_v3   keyhole ring screwed under the head: the two finger flanges
                 pass the keyhole, a 1/4 turn of the syringe puts them on the ledges.
  UV_lamp_holder_v3  black PLA: light tube below, LED board on a narrow ring, heatsink on top in
                 open air (assignment: "radiaator jääb katte välja, õhu kätte"); hangs from the
                 bracket on 3 posts.
Functional points (cup, nozzle, UV spot, camera) are the v1 values.
"""
import json
import math
import sys
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

SRC = Path(sys.argv[1])            # .../3d-print
OUT = Path(sys.argv[2])
TEACHER_STEP = Path(sys.argv[3]) if len(sys.argv) > 3 else None   # Solenoid setup v4, exported from Fusion
COIL_SIGN = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0       # +1: coil outward (+DIR); -1 hits forearm link4 at yaw 50
sys.path.insert(0, str(SRC / "lab3/tool/src"))
import build as v1  # noqa: E402
# 04.12 measurement: needle tip 38.0 mm below the end of the Luer collar; body without tip 91.40.
NEEDLE_FROM_COLLAR = 38.0
_S_TOP = v1.TIP_Z + v1.LENGTH_WITH_TIP                 # 75.35, head position unchanged
v1.LENGTH_WITH_TIP = v1.BARREL_LENGTH + NEEDLE_FROM_COLLAR
v1.TIP_Z = _S_TOP - v1.LENGTH_WITH_TIP                 # -54.05

T = v1.ADAPTER_T
SX, SY = v1.SYRINGE_XY
UX, UY = v1.UV_XY
ANG = math.atan2(SY, SX)
DIR = np.array((math.cos(ANG), math.sin(ANG)))
PERP = np.array((-DIR[1], DIR[0]))
S_TOP = v1.TIP_Z + v1.LENGTH_WITH_TIP          # syringe top edge, z 75.35
LENS = np.array((36.85, -7.12, 13.04))
FOV_HALF = 36.0

# Syringe (user 04.12 + 15.11)
BORE, BARREL_OD = 15.73, 18.30
LUG_SPAN, LUG_W, LUG_T = 34.05, 22.6, 3.3
# O-ring 11 x 2.5, 20 % squeeze (same calc as head_v2)
OR_ID, OR_CS, SQUEEZE = 11.0, 2.5, 0.20
LAND_D = BORE - 0.25
ROOT_D = BORE - 2 * OR_CS * (1 - SQUEEZE)
GROOVE_W = 3.5
PLUG_LEN, GROOVE_Z = 8.0, -4.0               # relative to the syringe top
R_CAV = LUG_SPAN / 2 + 0.45
R_HEAD = R_CAV + 2.4
CEIL_T, BOSS_TOP = 7.0, 21.0
LEDGE_T, LEDGE_GAP = 2.5, 0.15                # snug; ledges print as bridges (allow sag)
HALF_KEY = LUG_W / 2 + 0.35
TUBE_D, TUBE_DEPTH, GLUE_D, GLUE_DEPTH, AIR_D = 4.15, 12.0, 6.5, 3.0, 2.5
COLLAR_D = 10.68
COLLAR_LEN = v1.BARREL_LENGTH - v1.STRAIGHT   # collar end = measured body end (91.40); shape below the barrel assumed

COL_W_PERP, COL_W_DIR = 14.0, 18.0
COL_C = np.array((SX, SY)) + PERP * (R_HEAD + 1.0 + COL_W_PERP / 2)
VALVE = (16.0, 26.0, 42.0)                    # thickness (PERP), width (DIR), height
GUIDE_TOP = 14.0
R_GUIDE_IN, R_GUIDE_OUT = BARREL_OD / 2 + 0.35, 12.5


# ---------- helpers ----------
def cyl(r, z0, z1, xy=(0, 0)):
    return cq.Solid.makeCylinder(r, z1 - z0, cq.Vector(xy[0], xy[1], z0))


def cone(r0, r1, z0, z1, xy=(0, 0)):
    return cq.Solid.makeCone(r0, r1, z1 - z0, cq.Vector(xy[0], xy[1], z0))


def box_along(length, width, z0, z1, center, angle):
    b = cq.Workplane("XY").box(length, width, z1 - z0, centered=(True, True, False)).val()
    return b.rotate((0, 0, 0), (0, 0, 1), math.degrees(angle)).translate((center[0], center[1], z0))


def slab(half_w, z0, z1, angle=ANG, xy=(SX, SY)):
    return box_along(200, 2 * half_w, z0, z1, xy, angle)


def poly_solid(poly, z0, z1, smooth=False):
    pts = [tuple(p) for p in list(poly.exterior.coords)[:-1]]
    wp = cq.Workplane("XY").workplane(offset=z0)
    wp = wp.spline(pts, periodic=True, includeCurrent=False) if smooth else wp.polyline(pts)
    return wp.close().extrude(z1 - z0).val()


def rounded(poly, convex=3.0, concave=7.0):
    return poly.buffer(concave, 32).buffer(-concave, 32).buffer(-convex, 32).buffer(convex, 32)


def fov_cone(z_bottom=-100):
    r = (LENS[2] - z_bottom) * math.tan(math.radians(FOV_HALF))
    return cone(r, 0.01, z_bottom, LENS[2] - 0.5, LENS[:2])


def rel(z):
    return S_TOP + z


# ---------- bracket ----------
def plate_outline():
    hub = Point(0, 0).buffer(22, 64)
    syr_arm = unary_union([Point(0, 0).buffer(5), Point(SX, SY).buffer(R_GUIDE_OUT)]).convex_hull
    uv_arm = unary_union([Point(0, 0).buffer(11), Point(UX, UY).buffer(24.5)]).convex_hull
    col = Polygon([tuple(COL_C + DIR * a * COL_W_DIR / 2 + PERP * b * COL_W_PERP / 2)
                   for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]).buffer(4)
    col_arm = unary_union([Point(*(np.array((SX, SY)) * 0.55)).buffer(6), col]).convex_hull
    return rounded(unary_union([hub, syr_arm, uv_arm, col_arm])).simplify(0.15)


def make_bracket(holes):
    import shapely
    outline = Polygon(shapely.segmentize(plate_outline().exterior, 1.0).coords)
    b = poly_solid(outline, -T, 0)
    # Column up to the head ear, filleted vertical edges.
    col = (cq.Workplane("XY").box(COL_W_DIR, COL_W_PERP, S_TOP + T, centered=(True, True, False))
           .edges("|Z").fillet(3.0).val())
    col = col.rotate((0, 0, 0), (0, 0, 1), math.degrees(ANG)).translate((COL_C[0], COL_C[1], -T))
    # Gusset from the syringe arm into the column foot.
    GL = (R_HEAD + 1.0) - R_GUIDE_OUT + 1.0
    g_pts = [cq.Vector(0, 0, 0), cq.Vector(GL, 0, 0), cq.Vector(GL, 0, 30)]
    g = cq.Solid.extrudeLinear(cq.Face.makeFromWires(cq.Wire.makePolygon(g_pts, close=True)),
                               cq.Vector(0, 5, 0)).translate((0, -2.5, 0))
    g = g.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(PERP[1], PERP[0]))).translate(
        (*(COL_C - PERP * (COL_W_PERP / 2 + GL - 0.5)), 0))
    # Open lower guide: keeps the barrel straight, no snap force needed.
    half = math.radians(90)
    a = np.linspace(ANG + half, ANG + 2 * math.pi - half, 120)
    outer = [(SX + R_GUIDE_OUT * math.cos(t), SY + R_GUIDE_OUT * math.sin(t)) for t in a]
    inner = [(SX + R_GUIDE_IN * math.cos(t), SY + R_GUIDE_IN * math.sin(t)) for t in a[::-1]]
    guide = poly_solid(Polygon(outer + inner).buffer(0), -0.01, GUIDE_TOP)
    b = b.fuse(col, g, guide).clean()
    # Barrel channel through plate + guide, open outward (+DIR) for side entry.
    b = b.cut(cyl(R_GUIDE_IN, -T - 1, GUIDE_TOP + 1, (SX, SY)))
    b = b.cut(box_along(40, 2 * R_GUIDE_IN, -T - 1, GUIDE_TOP + 1, np.array((SX, SY)) + DIR * 20, ANG))
    b = b.cut(cone(R_GUIDE_IN, R_GUIDE_IN + 1.5, GUIDE_TOP - 1.5, GUIDE_TOP + 0.01, (SX, SY)))
    # Flange screws, centre relief, UV inserts and vents, lightening window.
    for xy in holes:
        b = b.cut(cyl(1.7, -T - 1, 1, xy))
    b = b.cut(cyl(4.0, -T - 1, 1))
    for k in range(3):
        a_ = math.radians(90 + 120 * k)
        b = b.cut(cyl(2.0, -T - 1, -1.0, (UX + 21.5 * math.cos(a_), UY + 21.5 * math.sin(a_))))
    # Open over the heatsink: hot air rises straight out, and the arm carries < 0.2 MPa (FEA v6).
    b = b.cut(cyl(16.0, -T - 1, 1, (UX, UY)))
    win = rounded(Polygon([(-20, -5), (-31, -8), (-31, 8), (-20, 5)]), 1.5, 1.5)
    b = b.cut(poly_solid(win, -T - 1, 1))
    # Column top: 2 x M3 heat-set inserts for the head ear.
    for s in (-1, 1):
        b = b.cut(cyl(2.0, S_TOP - 6, S_TOP + 1, COL_C + DIR * s * 5.5))
    # Valve adapter wall on the column's outer face: 2 x M4x16, heads in counterbores
    # on the inner face, nuts captured in the adapter wall.
    for zz in WALL_BOLT_Z:
        b = b.cut(along_perp(2.2, -COL_W_PERP / 2 - 1, COL_W_PERP / 2 + 1, zz))
        b = b.cut(along_perp(4.3, -COL_W_PERP / 2 - 1, -COL_W_PERP / 2 + CB_DEPTH, zz))
    b = b.cut(fov_cone())
    return b.clean()


# ---------- head ----------
def lug_shape(r, half_w, z0, z1, angle=ANG):
    return cyl(r, z0, z1, (SX, SY)).intersect(slab(half_w, z0 - 1, z1 + 1, angle))


def make_head():
    """One printed part. Print ceiling-down (tube boss on the bed): the plug points
    up and the two ledges at the top print as ~26 mm bridges."""
    xy = (SX, SY)
    z_led_top = rel(-LUG_T - LEDGE_GAP)
    z_bot = z_led_top - LEDGE_T
    h = cyl(R_HEAD, z_bot, rel(CEIL_T), xy)
    h = h.cut(cyl(R_CAV, z_led_top, rel(0), xy))                              # flange cavity
    key = cyl(R_CAV, z_bot - 1, z_led_top + 0.01, xy).intersect(slab(HALF_KEY, z_bot - 2, z_led_top + 1))
    h = h.cut(key).cut(cyl(BARREL_OD / 2 + 0.5, z_bot - 1, z_led_top + 0.01, xy))
    for sgn in (-1, 1):                                                       # lead-in bevels onto the ledges
        h = h.cut(box_along(2 * R_CAV, 1.6, z_led_top - 0.6, z_led_top + 0.01,
                            np.array(xy) + PERP * sgn * (HALF_KEY + 0.5), ANG))
    h = h.fuse(cyl(7.0, rel(CEIL_T - 0.01), rel(BOSS_TOP), xy))              # tube boss
    # Ear to the column, full height so it grows from the bed when printed inverted.
    ear = box_along(COL_W_DIR, R_HEAD + 1.0 + COL_W_PERP, rel(0), rel(BOSS_TOP),
                    np.array(xy) + PERP * (R_HEAD + 1.0 + COL_W_PERP) / 2, ANG)
    h = h.fuse(ear)
    # O-ring plug hanging from the ceiling into the bore.
    plug = cyl(LAND_D / 2, rel(-PLUG_LEN), rel(0.01), xy)
    plug = plug.cut(cyl(LAND_D, rel(-PLUG_LEN - 1), rel(-PLUG_LEN + 0.8), xy).cut(
        cone(LAND_D / 2 - 0.8, LAND_D / 2 + 0.2, rel(-PLUG_LEN), rel(-PLUG_LEN + 1.0), xy)))
    groove = cyl(LAND_D, rel(GROOVE_Z - GROOVE_W / 2), rel(GROOVE_Z + GROOVE_W / 2), xy).cut(
        cyl(ROOT_D / 2, rel(GROOVE_Z - GROOVE_W), rel(GROOVE_Z + GROOVE_W), xy))
    h = h.fuse(plug.cut(groove)).clean()
    # 4 mm line: push-in bore with a tube stop, two keying rings for the sealant,
    # and a counterbore at the entry for a silicone fillet.
    top = rel(BOSS_TOP)
    h = h.cut(cyl(AIR_D / 2, rel(-PLUG_LEN - 1), top - TUBE_DEPTH + 0.1, xy))
    h = h.cut(cyl(TUBE_D / 2, top - TUBE_DEPTH, top + 1, xy))
    for zz in (top - TUBE_DEPTH + 3, top - TUBE_DEPTH + 6.5):
        h = h.cut(cyl(TUBE_D / 2 + 0.45, zz, zz + 1.2, xy))
    h = h.cut(cyl(GLUE_D / 2, top - GLUE_DEPTH, top + 1, xy))
    h = h.cut(cone(GLUE_D / 2, GLUE_D / 2 + 1.0, top - 1.0, top + 0.01, xy))
    for sgn in (-1, 1):                                                       # M3 to the column
        c = COL_C + DIR * sgn * 5.5
        h = h.cut(cyl(1.7, rel(-1), rel(BOSS_TOP + 1), c)).cut(cyl(3.1, rel(BOSS_TOP - 3.5), rel(BOSS_TOP + 1), c))
    return h.clean()


def tube():
    return cyl(2.0, rel(BOSS_TOP - TUBE_DEPTH), rel(BOSS_TOP + 8), (SX, SY)).cut(
        cyl(1.25, rel(BOSS_TOP - TUBE_DEPTH - 1), rel(BOSS_TOP + 9), (SX, SY)))


def syringe_v3(angle):
    barrel = cyl(BARREL_OD / 2, rel(-v1.STRAIGHT), rel(0), (SX, SY))
    lugs = lug_shape(LUG_SPAN / 2, LUG_W / 2, rel(-LUG_T), rel(0), angle)
    bottom = rel(-v1.STRAIGHT)
    collar = cyl(COLLAR_D / 2, bottom - COLLAR_LEN, bottom, (SX, SY)).cut(
        cyl(COLLAR_D / 2 - 1.0, bottom - COLLAR_LEN - 1, bottom - 1.5, (SX, SY)))
    luer = cone(2.0, 2.3, bottom - COLLAR_LEN + 1, bottom - 1.4, (SX, SY))
    end_wall = cyl(BARREL_OD / 2, bottom - 1.5, bottom, (SX, SY))
    s = barrel.fuse(end_wall, collar, luer, lugs).cut(cyl(BORE / 2, bottom, rel(1), (SX, SY)))
    return s.clean()




# ---------- UV lamp: New Energy LST1-01G01-UV04-00 on Wurth WE-HIC 24x24x9 ----------
# Starboard: Ø19.9 (.783 in), 1.2 or 1.7 mm (.047/.067 in), SST-10 in the centre, 6 slots.
# Heatsink 24.0 x 24.9 (measured) x 9.0, base 2.5, fins 1.2. LED tip to fin top: 12.4 (measured).
BOARD_R, BOARD_T = 19.9 / 2, 1.7
HS_X, HS_Y, HS_H = 24.0, 24.9, 9.0
LED_H = 12.4 - HS_H - BOARD_T                  # dome below the board, 1.7
Z_BOARD = v1.UV_Z                              # board underside (LED plane), -22.6
Z_FIN_TOP = Z_BOARD + BOARD_T + HS_H           # -11.9
SEAT_TOP = Z_BOARD - 0.6                       # plate surface: 0.6 air gap under the board
SEAT_T = 2.4
RING_IN, RING_OUT = 8.6, 10.4                  # only this ring touches the board
POST_R, POST_PCD_R = 3.5, 21.5                 # matches the bracket's 3 heat-set inserts
KEEPER_GAP = 0.5                               # keeper frame stops the lamp lifting; no contact at rest
Z_KEEPER = Z_FIN_TOP + KEEPER_GAP              # keeper frame underside / post tops
TUBE_WALL = 3.2


def lamp_envelopes():
    xy = (UX, UY)
    board = cyl(BOARD_R, Z_BOARD, Z_BOARD + BOARD_T, xy)
    led = box_along(3.5, 3.5, Z_BOARD - LED_H, Z_BOARD + 0.01, np.array(xy), 0)
    sink = box_along(HS_X, HS_Y, Z_BOARD + BOARD_T, Z_FIN_TOP, np.array(xy), 0)
    return board.fuse(led).clean(), sink


def make_lamp_holder():
    xy = np.array((UX, UY))
    posts = [xy + POST_PCD_R * np.array((math.cos(a), math.sin(a)))
             for a in (math.radians(90 + 120 * k) for k in range(3))]
    # Seat plate: disc under the heatsink + three spokes to the posts.
    shape = unary_union([Point(*xy).buffer(19.0, 64)] + [Point(*p).buffer(POST_R + 1.0, 32) for p in posts] +
                        [Polygon([tuple(xy + n * 3.5), tuple(xy - n * 3.5), tuple(p - n * 3.5), tuple(p + n * 3.5)])
                         for p in posts for n in [np.array((-(p - xy)[1], (p - xy)[0])) / POST_PCD_R]])
    h = poly_solid(rounded(shape, 1.0, 2.0), SEAT_TOP - SEAT_T, SEAT_TOP)
    h = h.fuse(cyl(RING_OUT, SEAT_TOP - 0.01, Z_BOARD, xy).cut(cyl(RING_IN, SEAT_TOP - 1, Z_BOARD + 1, xy)))
    # Corner stops locate the heatsink base (0.3 clearance); 2 mm above the board.
    z_stop = Z_BOARD + BOARD_T + 2.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (HS_X / 2 + 0.3), sy * (HS_Y / 2 + 0.3)
            leg_x = box_along(5.0, 1.6, SEAT_TOP - 0.01, z_stop, xy + (cx - sx * 2.5 + sx * 1.6, cy + sy * 0.8), 0)
            leg_y = box_along(1.6, 5.0, SEAT_TOP - 0.01, z_stop, xy + (cx + sx * 0.8, cy - sy * 2.5 + sy * 1.6), 0)
            h = h.fuse(leg_x, leg_y)
    # Light tube: thick black wall (several perimeters + infill), exit aperture, baffle.
    z_tube_top = SEAT_TOP - SEAT_T
    r_in_top = 12.0
    h = h.fuse(cone(v1.APERTURE_R + 0.8 + TUBE_WALL + 1.0, r_in_top + TUBE_WALL, v1.APERTURE_Z, z_tube_top + 0.01, xy))
    h = h.cut(cone(v1.APERTURE_R + 0.8, r_in_top, v1.APERTURE_Z + 2, z_tube_top + 0.02, xy))
    h = h.cut(cyl(8.5, z_tube_top, Z_BOARD + 1, xy))                                    # LED window
    h = h.cut(cyl(v1.APERTURE_R, v1.APERTURE_Z - 1, v1.APERTURE_Z + 2.1, xy))            # Ø15 exit
    zb = (v1.APERTURE_Z + z_tube_top) / 2
    rb = v1.APERTURE_R + 0.8 + (r_in_top - v1.APERTURE_R - 0.8) * (zb - v1.APERTURE_Z - 2) / (z_tube_top - v1.APERTURE_Z - 2)
    h = h.fuse(cyl(rb + 0.1, zb - 1, zb + 1, xy).cut(cyl(9.0, zb - 2, zb + 2, xy)))
    # Wire notch through the ring (the star's pads are on the LED side): seal with black silicone.
    h = h.cut(box_along(8.0, 3.0, SEAT_TOP - 0.3, Z_BOARD + 0.1, xy + (RING_IN + 2.5, 0), 0))
    # 45-degree flare under the seat: no overhang when printed aperture-down.
    z_sb = SEAT_TOP - SEAT_T
    r_top = POST_PCD_R + POST_R + 1.0
    flare = poly_solid(rounded(shape, 1.0, 2.0), max(z_sb - r_top, v1.APERTURE_Z), z_sb + 0.01).intersect(
        cone(0.01, r_top, z_sb - r_top, z_sb + 0.01, xy))
    flare = flare.cut(cone(v1.APERTURE_R + 0.8, r_in_top, v1.APERTURE_Z + 2, z_tube_top + 0.02, xy))  # keep the bore clear
    flare = flare.cut(cyl(8.5, z_tube_top - 1, Z_BOARD + 1, xy))
    flare = flare.cut(cyl(v1.APERTURE_R, v1.APERTURE_Z - 1, v1.APERTURE_Z + 2.1, xy))
    h = h.fuse(flare)
    # Posts up to the keeper frame; one M3 per post from below, through post + frame into the bracket insert.
    for p in posts:
        h = h.fuse(cyl(POST_R, z_sb - 1, Z_KEEPER, p))
        h = h.cut(cyl(1.7, z_sb - 30, Z_KEEPER + 1, p)).cut(cyl(3.1, z_sb - 30, z_sb - 1.5, p))
    return h.clean()


def make_keeper():
    """Flat triangle frame on the post tops, KEEPER_GAP above the fin tops: the lamp cannot lift
    or slide out, nothing presses on it, fins stay open. Prints flat, bosses up."""
    xy = np.array((UX, UY))
    posts = [xy + POST_PCD_R * np.array((math.cos(a), math.sin(a)))
             for a in (math.radians(90 + 120 * k) for k in range(3))]
    tri = Polygon([tuple(q) for q in posts])
    frame = unary_union([tri.exterior.buffer(2.5, 16)] + [Point(*q).buffer(POST_R, 32) for q in posts])
    k = poly_solid(frame.difference(tri.buffer(-2.5)) if False else frame, Z_KEEPER, Z_KEEPER + 2.0)
    for q in posts:
        k = k.fuse(cyl(POST_R, Z_KEEPER + 1.9, -T, q)).cut(cyl(1.7, Z_KEEPER - 1, -T + 1, q))
    return k.clean()


def keeper_pads():
    """Two pads under the bracket's UV arm, KEEPER_GAP above the fin tops (on a diagonal,
    so they land on fins whichever way the fins run)."""
    pads = [cyl(2.5, Z_FIN_TOP + KEEPER_GAP, -T + 0.01, (UX + s_ * 6.5, UY + s_ * 6.5)) for s_ in (-1, 1)]
    return pads[0].fuse(pads[1])


# ---------- teacher's valve mount (Solenoidklapi kinnitus.f3z) ----------
# Teacher frame: puck axis +z, centre (0, 10.6), mount ear face z -29.9 (tubes leave there),
# clamp plate (seib) on top, M4x40 bolts on a 29 mm circle, coil out along -y.
# On the tool the stack hangs upside down from the adapter plate: tubes and spade
# terminals point up, bolts carry the weight in tension, the prints only see compression.
T_CENTER_Y, T_EAR_FACE, T_BOLT_END = 10.6, -29.9, -35.4
T_BOLTS = ((0.0, 25.1), (12.56, 3.35), (-12.56, 3.35))
# Mount tube holes. Valve face below them: 14.9 -> 1.8 mm port (2, open common, to the syringe);
# 11.1 -> 0.9 mm seat (1, supply); 7.3 -> 0.9 mm seat (3, exhaust, vents through the 2.4 mm hole).
T_PORTS = ((0.0, 14.9), (0.0, 11.1))          # (to syringe, supply)
P_PLATE = 8.0                                  # adapter plate thickness
Z_PLATE_TOP = S_TOP                            # plate top level with the column top
Z_PLATE_BOT = Z_PLATE_TOP - P_PLATE            # = mount ear face
BOLT_EXTRA = 5.0                               # M4x40 -> M4x45
NUT_AF, NUT_M, NUT_POCKET = 7.0, 3.2, 3.6      # ISO 4032 M4
WALL_T, WALL_W, WALL_BOT = 6.0, 20.0, 36.0
WALL_BOLT_Z = (42.0, 60.0)
CB_DEPTH = 3.8                                 # M4x16 heads 0.7 below the column inner face
REACH = 17.66                                  # mount ear tip from the puck centre
P_VALVE = COL_C + PERP * (COL_W_PERP / 2 + WALL_T + 0.6 + REACH)
COIL_DIR = COIL_SIGN * DIR
PHI = math.atan2(-COIL_DIR[0], COIL_DIR[1])    # local +y (coil, after the flip) -> COIL_DIR


def along_perp(r, s0, s1, z, at=None):
    """Cylinder along PERP from COL_C + PERP*s0 to COL_C + PERP*s1 at height z."""
    c = COL_C if at is None else at
    return cq.Solid.makeCylinder(r, s1 - s0, cq.Vector(*(c + PERP * s0), z), cq.Vector(PERP[0], PERP[1], 0))


def to_tool(shape):
    """Teacher frame -> tool frame (flip, centre, turn, hang under the plate)."""
    return (shape.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, T_CENTER_Y, 0))
            .rotate((0, 0, 0), (0, 0, 1), math.degrees(PHI))
            .translate((P_VALVE[0], P_VALVE[1], Z_PLATE_BOT + T_EAR_FACE)))


def local_xy(x, y):
    """Point in the flipped, centred teacher frame -> tool XY."""
    c, s_ = math.cos(PHI), math.sin(PHI)
    return P_VALVE + np.array((c * x - s_ * y, s_ * x + c * y))


def teacher_xy(x, y):
    return local_xy(x, -(y - T_CENTER_Y))


def load_teacher():
    a = cq.importers.importStep(str(TEACHER_STEP))
    sols = [x for v in a.vals() for x in v.Solids()]
    groups = {"Valve_mount_teacher": [], "Valve_clamp_teacher": [], "Washers_teacher": [],
              "Valve_bolts_M4x45": [], "Valve": []}
    for x in sols:
        v = x.Volume()
        if abs(v - 9728) < 20:
            groups["Valve_mount_teacher"].append(x)
        elif abs(v - 2930) < 10:
            groups["Valve_clamp_teacher"].append(x)
        elif abs(v - 736.4) < 2:
            groups["Washers_teacher"].append(x)
        elif abs(v - 588.6) < 2:
            bb = x.BoundingBox()
            ext = cq.Solid.makeCylinder(2.0, BOLT_EXTRA + 0.2, cq.Vector((bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2,
                                                                       T_BOLT_END - BOLT_EXTRA))
            groups["Valve_bolts_M4x45"].append(x.fuse(ext).clean())
        elif abs(v - 116.8) < 2:
            continue                                # teacher's nuts replaced by captured ISO 4032 nuts
        else:
            groups["Valve"].append(x)
    assert all(groups.values()), {k: len(v) for k, v in groups.items()}
    return {k: to_tool(cq.Compound.makeCompound(v)) for k, v in groups.items()}


def hex_prism(af, z0, z1, xy, ang):
    r = af / math.sqrt(3)
    pts = [(xy[0] + r * math.cos(ang + k * math.pi / 3), xy[1] + r * math.sin(ang + k * math.pi / 3)) for k in range(6)]
    return poly_solid(Polygon(pts), z0, z1)


def make_adapter():
    """Printed L: plate the valve hangs from + wall bolted to the column's outer face.
    Print plate-down (the plate's top face on the bed): the wall grows straight up,
    nut pockets open to the bed, no supports."""
    ears = [Point(*teacher_xy(x, y)).buffer(5.1 + 1.5, 32) for x, y in T_BOLTS]
    puck = Point(*P_VALVE).buffer(15.1 + 1.5, 64)
    wall_top = Polygon([tuple(COL_C + DIR * a * WALL_W / 2 + PERP * b) for a, b in
                        ((-1, COL_W_PERP / 2), (1, COL_W_PERP / 2), (1, COL_W_PERP / 2 + WALL_T), (-1, COL_W_PERP / 2 + WALL_T))])
    outline = rounded(unary_union(ears + [puck, wall_top]).convex_hull, 2.0, 2.0)
    keep = Polygon([tuple(COL_C + DIR * a * 200 + PERP * b) for a, b in
                    ((-1, COL_W_PERP / 2), (1, COL_W_PERP / 2), (1, 200), (-1, 200))])
    plate = poly_solid(outline.intersection(keep).simplify(0.1), Z_PLATE_BOT, Z_PLATE_TOP)
    wall = box_along(WALL_W, WALL_T, WALL_BOT, Z_PLATE_TOP, COL_C + PERP * (COL_W_PERP / 2 + WALL_T / 2), ANG)
    a = plate.fuse(wall).clean()
    # Plate: tube/exhaust passage (the mount's boss pokes into it), washer relief, bolts, nut pockets.
    a = a.cut(cyl(8.0, Z_PLATE_BOT - 1, Z_PLATE_TOP + 1, P_VALVE))
    a = a.cut(cyl(12.2, Z_PLATE_BOT - 1, Z_PLATE_BOT + 0.7, P_VALVE))
    for x, y in T_BOLTS:
        xy = teacher_xy(x, y)
        a = a.cut(cyl(2.2, Z_PLATE_BOT - 1, Z_PLATE_TOP + 1, xy))
        a = a.cut(hex_prism(NUT_AF + 0.3, Z_PLATE_TOP - NUT_POCKET, Z_PLATE_TOP + 1, xy, PHI))
    # Wall: two M4 holes, nut pockets open on the face toward the valve (nuts go in first).
    for zz in WALL_BOLT_Z:
        a = a.cut(along_perp(2.2, COL_W_PERP / 2 - 1, COL_W_PERP / 2 + WALL_T + 1, zz))
        c = COL_C + PERP * (COL_W_PERP / 2 + WALL_T - NUT_POCKET)
        nut = cq.Workplane("XY").polygon(6, (NUT_AF + 0.3) * 2 / math.sqrt(3)).extrude(NUT_POCKET + 1).val()
        nut = nut.rotate((0, 0, 0), (0, 0, 1), 30).rotate((0, 0, 0), (0, 1, 0), 90)   # axis +X, vertex up
        nut = nut.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(PERP[1], PERP[0]))).translate((c[0], c[1], zz))
        a = a.cut(nut)
    return a.clean()


def make_hardware():
    nuts = []
    for x, y in T_BOLTS:
        nuts.append(hex_prism(NUT_AF, Z_PLATE_TOP - NUT_POCKET, Z_PLATE_TOP - NUT_POCKET + NUT_M, teacher_xy(x, y), PHI)
                    .cut(cyl(2.0, 0, 200, teacher_xy(x, y))))
    bolts = []
    for zz in WALL_BOLT_Z:
        s0 = -COL_W_PERP / 2 + CB_DEPTH
        head = along_perp(3.9, s0 - 3.1, s0, zz)
        bolts.append(head.fuse(along_perp(2.0, s0, s0 + 16.0, zz)))
        n = cq.Workplane("XY").polygon(6, NUT_AF * 2 / math.sqrt(3)).extrude(NUT_M).val()
        n = n.rotate((0, 0, 0), (0, 0, 1), 30).rotate((0, 0, 0), (0, 1, 0), 90)
        c = COL_C + PERP * (COL_W_PERP / 2 + WALL_T - NUT_POCKET)
        n = n.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(PERP[1], PERP[0]))).translate((c[0], c[1], zz))
        nuts.append(n.cut(along_perp(2.0, 0, 30, zz)))
    return {"Valve_nuts_M4": cq.Compound.makeCompound(nuts), "Adapter_bolts_M4x16": cq.Compound.makeCompound(bolts)}


def hose(points, r=2.0, z_in=None, z_out=None):
    """Hose along a spline through points (vertical tangent at the start, and at the end
    when it goes down), with straight runs before/after: z_in from below to points[0],
    z_out from points[-1] down (the part pushed into a bore)."""
    down = points[-1][2] < points[-2][2]
    tang = [cq.Vector(0, 0, 1), cq.Vector(0, 0, -1 if down else 1)]
    path = cq.Wire.assembleEdges([cq.Edge.makeSpline([cq.Vector(*p) for p in points], tangents=tang)])
    prof = cq.Wire.makeCircle(r, cq.Vector(*points[0]), cq.Vector(0, 0, 1))
    h = cq.Solid.sweep(prof, [], path, makeSolid=True, isFrenet=True)
    assert h.isValid() and h.Volume() > 0.9 * math.pi * r * r * path.Length(), "hose sweep failed"
    # Solid rod (the bore does not matter for clearance checks). Kept as a compound:
    # OCC drops the swept solid when it is fused with the straight runs.
    pieces = [h]
    if z_in is not None:
        pieces.append(cyl(r, z_in, points[0][2], points[0][:2]))
    if z_out is not None:
        pieces.append(cyl(r, z_out, points[-1][2], points[-1][:2]))
    return cq.Compound.makeCompound(pieces)


def make_hoses():
    """4/2.5 PU hoses as they would lie; rigid copies for the clearance checks."""
    z0 = Z_PLATE_BOT - 9.0                       # inside the mount's 4.2 mm hole
    out_xy = teacher_xy(*T_PORTS[0])
    sup_xy = teacher_xy(*T_PORTS[1])
    head = np.array((SX, SY))
    mid = (out_xy + head) / 2
    end_z = rel(BOSS_TOP - TUBE_DEPTH)
    # Straight out of the mount and straight into the head bore, one arc between: tightest bend 14.9 mm.
    to_head = hose([(*out_xy, Z_PLATE_TOP), (*mid, rel(BOSS_TOP) + 32), (*head, rel(BOSS_TOP))],
                   z_in=z0, z_out=end_z)
    supply = hose([(*sup_xy, Z_PLATE_TOP), (*sup_xy, Z_PLATE_TOP + 20), (*(sup_xy + (sup_xy - head) * 0.15), Z_PLATE_TOP + 45)],
                  z_in=z0)
    return {"Hose_valve_to_head": to_head, "Hose_supply_stub": supply}


def make_valve_unused():
    t, w, h = VALVE
    c = COL_C + PERP * (COL_W_PERP / 2 + t / 2)
    body = box_along(w, t, S_TOP - 8 - h, S_TOP - 8, c, ANG)
    coil = cq.Solid.makeCylinder(6.5, 14, cq.Vector(0, 0, 0), cq.Vector(0, 0, 1)).translate(
        (*(c + PERP * 2), S_TOP - 8))
    return body.fuse(coil).clean()


def fitting():
    z = rel(BOSS_TOP)
    f = cyl(4.6, z, z + 4, (SX, SY)).fuse(cyl(4.0, z + 4, z + 14, (SX, SY)))
    return f


def ov(a, b):
    return v1.volume(a, b)


def main():
    parts, direct, bare, report = v1.make_tool(SRC)
    holes = [np.array(p) for p in report["flange_hole_centers_mm"]]
    import build_v2 as v2p  # UV housing from v2
    print("Building v3", flush=True)
    bracket = make_bracket(holes)
    head = make_head()
    teacher = load_teacher()
    adapter = make_adapter()
    hardware = make_hardware()
    hoses = make_hoses()
    housing = make_lamp_holder()
    keeper = make_keeper()
    parts["LED_envelope"], parts["Heat_sink_envelope"] = lamp_envelopes()
    syr_locked = syringe_v3(ANG + math.pi / 2)
    syr_open = syringe_v3(ANG)
    for n in ("Adapter", "C_clip_v2", "UV_shroud_candidate", "Aperture_candidate", "Head_keepout",
              "Syringe_envelope"):
        parts.pop(n)
    parts.update({"Bracket_v3": bracket, "Head_v4": head,
                  "UV_lamp_holder_v3": housing, "UV_lamp_keeper": keeper, "Syringe_v4": syr_locked, "Valve_adapter": adapter})
    parts.update(teacher)
    parts.update(hardware)
    parts.update(hoses)
    for n in ("Bracket_v3", "Head_v4", "Valve_adapter", "UV_lamp_holder_v3", "UV_lamp_keeper"):
        assert parts[n].isValid() and len(parts[n].Solids()) == 1, n
    print("Checks", flush=True)
    VALVE_GROUP = ("Valve_mount_teacher", "Valve_clamp_teacher", "Washers_teacher", "Valve_bolts_M4x45", "Valve")
    printed = ("Bracket_v3", "Head_v4", "UV_lamp_holder_v3", "UV_lamp_keeper", "Valve_adapter", "Valve_nuts_M4", "Adapter_bolts_M4x16",
               "Hose_valve_to_head", "Hose_supply_stub") + VALVE_GROUP
    overlaps = {}
    names = list(parts)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a not in printed and b not in printed:
                continue
            if {a, b} == {"Bracket_v3", "Flange_reference"}:
                continue
            if a in VALVE_GROUP and b in VALVE_GROUP:
                continue                       # the teacher's own assembly (bolts through its holes)
            if {a, b} in ({"Valve_nuts_M4", "Valve_bolts_M4x45"}, {"Adapter_bolts_M4x16", "Valve_nuts_M4"},
                          {"Hose_valve_to_head", "Valve_mount_teacher"}, {"Hose_supply_stub", "Valve_mount_teacher"},
                          {"Hose_valve_to_head", "Hose_supply_stub"}):   # teacher's holes are 3.8 apart: hoses squeeze
                continue                       # threads / hoses pushed into the mount's tube holes
            v = ov(parts[a], parts[b])
            if v > 0.05:
                overlaps[f"{a}|{b}"] = round(v, 3)
    fov = fov_cone()
    lock_ring = parts["Head_v4"]
    checks = {
        "overlaps_mm3": overlaps,
        "camera_fov_overlap_mm3": {n: round(ov(fov, parts[n]), 2) for n in printed},
        "uv_direct_ray_overlap_mm3": {n: round(ov(direct, parts[n]), 3) for n in printed},
        "syringe_open_seated_vs_head_mm3": round(ov(syr_open, lock_ring), 3),
        "syringe_locked_seated_vs_head_mm3": round(ov(syr_locked, lock_ring), 3),
        "insertion_lift_mm": PLUG_LEN + 0.5,
        "syringe_locked_pull_down_1mm_catches_mm3": round(ov(syr_locked.translate((0, 0, -1.0)), lock_ring), 2),
        "syringe_open_pull_down_1mm_free_mm3": round(ov(syr_open.translate((0, 0, -1.0)), lock_ring), 3),
        "o_ring": f"{OR_ID} x {OR_CS}", "groove_root_d": round(ROOT_D, 2), "land_d": LAND_D,
        "solid_pla_g": {n: round(0.00124 * parts[n].Volume(), 1)
                        for n in ("Bracket_v3", "Head_v4", "UV_lamp_holder_v3", "UV_lamp_keeper", "Valve_adapter",
                                  "Valve_mount_teacher", "Valve_clamp_teacher")},
        "steel_g": {n: round(0.00785 * parts[n].Volume(), 1)
                    for n in ("Valve_bolts_M4x45", "Valve_nuts_M4", "Adapter_bolts_M4x16", "Washers_teacher")},
        "valve_g_datasheet": 35,
        "needle": {"tip_z": round(v1.TIP_Z, 2), "length_with_tip": v1.LENGTH_WITH_TIP,
                   "uv_exit_cone_to_tip_mm": round(direct.distance(parts["Tip_envelope"]), 2),
                   "uv_exit_cone_tip_overlap_mm3": round(ov(direct, parts["Tip_envelope"]), 3),
                   "led_to_tip_mm": round(math.dist((UX, UY, Z_BOARD), (SX, SY, v1.TIP_Z)), 1),
                   "tip_above_cup_bottom_mm": round(v1.TIP_Z - report["offsets_mm"]["cup"][2], 2),
                   "collar_to_syringe_model_overlap_mm3": round(ov(parts["Tip_envelope"], parts["Syringe_v4"]), 3)},
        "lamp": {"heatsink_to_holder_min_gap_mm": round(parts["Heat_sink_envelope"].distance(parts["UV_lamp_holder_v3"]), 2),
                 "heatsink_to_keeper_gap_mm": round(parts["Heat_sink_envelope"].distance(parts["UV_lamp_keeper"]), 2),
                 "heatsink_to_bracket_gap_mm": round(parts["Heat_sink_envelope"].distance(parts["Bracket_v3"]), 2),
                 "board_contact_ring_mm2": round(math.pi * (RING_OUT ** 2 - RING_IN ** 2), 1),
                 "fin_top_z": Z_FIN_TOP, "led_tip_z": round(Z_BOARD - LED_H, 2)},
        "valve_centre_xy": [round(float(v), 2) for v in P_VALVE], "coil_dir": [round(float(v), 3) for v in COIL_DIR],
        "valve_lowest_z": round(min(parts[n].BoundingBox().zmin for n in VALVE_GROUP), 2),
        "hose_highest_z": round(max(parts[n].BoundingBox().zmax for n in ("Hose_valve_to_head", "Hose_supply_stub")), 2),
        "valve_gap_to_adapter_wall_mm": round(min(parts[n].distance(parts["Valve_adapter"].intersect(
            box_along(WALL_W + 2, WALL_T + 0.5, WALL_BOT - 1, Z_PLATE_BOT - 0.01,
                      COL_C + PERP * (COL_W_PERP / 2 + WALL_T / 2), ANG)))
            for n in ("Valve_mount_teacher", "Valve_clamp_teacher", "Valve_bolts_M4x45", "Valve")), 2),
        "spade_gap_to_plate_mm": round(parts["Valve"].distance(parts["Valve_adapter"]), 2),
        "offsets_mm": report["offsets_mm"],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    # Motion-check meshes (names as check_motion.py expects; bracket = "Adapter").
    mdir = OUT / "motion-meshes"
    mdir.mkdir(exist_ok=True)
    for f in mdir.glob("*.stl"):
        f.unlink()
    rename = {"Bracket_v3": "Adapter"}
    for n, s in parts.items():
        if n in ("Flange_reference", "XIAO_camera"):
            continue
        v1.to_mesh(s).export(mdir / f"{rename.get(n, n)}.stl")
    v1.to_mesh(direct).export(mdir / "optical.stl")
    (mdir / "geometry-v1.json").write_text(json.dumps(report), encoding="utf-8")
    colors = {
        "Bracket_v3": (0.93, 0.45, 0.10), "Head_v4": (0.93, 0.45, 0.10), "Valve_adapter": (0.93, 0.45, 0.10),
        "UV_lamp_holder_v3": (0.10, 0.10, 0.11), "UV_lamp_keeper": (0.10, 0.10, 0.11), "Valve": (0.12, 0.12, 0.13),
        "Valve_mount_teacher": (0.25, 0.25, 0.27), "Valve_clamp_teacher": (0.25, 0.25, 0.27),
        "Washers_teacher": (0.7, 0.7, 0.72), "Valve_bolts_M4x45": (0.75, 0.75, 0.78),
        "Valve_nuts_M4": (0.75, 0.75, 0.78), "Adapter_bolts_M4x16": (0.75, 0.75, 0.78),
        "Hose_valve_to_head": (0.3, 0.55, 0.9), "Hose_supply_stub": (0.3, 0.55, 0.9),
        "Flange_reference": (0.55, 0.57, 0.6), "Cup_metal_envelope": (0.78, 0.79, 0.8),
        "Cup_rubber_envelope": (0.08, 0.08, 0.08), "Syringe_v4": (0.78, 0.86, 0.95),
        "Tip_envelope": (0.95, 0.4, 0.65), "LED_envelope": (0.95, 0.95, 0.8),
        "Heat_sink_envelope": (0.82, 0.83, 0.86), "XIAO_camera": (0.2, 0.45, 0.25),
    }
    asm = cq.Assembly(name="MG400_Lab3_v7")
    for n, s in parts.items():
        asm.add(s, name=n, color=cq.Color(*colors.get(n, (0.7, 0.7, 0.7))))
    asm.export(str(OUT / "mg400-tool-v7.step"))
    for n in ("Bracket_v3", "Head_v4", "UV_lamp_holder_v3", "UV_lamp_keeper", "Valve_adapter"):
        cq.exporters.export(parts[n], str(OUT / f"{n}.step"))
        cq.exporters.export(parts[n], str(OUT / f"{n}.stl"), tolerance=0.03, angularTolerance=0.1)
    (OUT / "geometry-v7.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in checks.items() if k != "offsets_mm"}, indent=2))


if __name__ == "__main__":
    main()
