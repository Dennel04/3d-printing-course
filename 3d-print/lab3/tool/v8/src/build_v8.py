"""MG400 Lab 3 tool v8 (05.12.2026): Head_v5 = Head_v4 for M4x12 screws without heat-set inserts.

Why: on 05.12 only M4x12 screws were available, no M3 inserts. Bracket_v3 is already
printed and installed, so v8 changes only the head and keeps the bracket's column-top
holes (2 x d4.0 x 6 deep at +-5.5 mm, made for M3 inserts). The M4 cuts its own
thread into those holes.

Changes against Head_v4 (everything else is the v7 code, imported):
  - screw clamp length 17.5 -> 6.5 mm (counterbore from the ear top 3.5 -> 14.5 mm deep),
    so an M4x12 goes 5.5 mm into the 6 mm deep bracket hole without bottoming;
  - through hole d3.4 -> d4.5, counterbore d6.2 -> d8.2 (fits socket and button heads);
  - ear width along the column 18 -> 22 mm, so the d8.2 counterbores at +-5.5 keep a 1.4 mm wall.

Usage: python build_v8.py <repo>/3d-print <out>
"""
import json
import math
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.path.insert(0, str(SRC / "lab3/tool/v7/src"))
sys.argv = [sys.argv[0], str(SRC), str(OUT)]          # build_v7 reads its own argv at import
import build_v7 as v7  # noqa: E402
import cadquery as cq  # noqa: E402

SCREW_L = 12.0          # M4x12, length under the head
HOLE_DEPTH = 6.0        # Bracket_v3 column-top hole depth (v7: S_TOP - 6)
ENGAGE = 5.5            # screw length inside the bracket, 0.5 mm short of the hole bottom
CLAMP = SCREW_L - ENGAGE
CLEAR_D, CB_D = 4.5, 8.2
EAR_W = 22.0
HOLE_OFF = 5.5          # unchanged: must match the printed bracket


def make_head_v5():
    old_w = v7.COL_W_DIR
    v7.COL_W_DIR = EAR_W                 # only the head's ear uses it here; the bracket is not rebuilt
    try:
        h = v7.make_head()
    finally:
        v7.COL_W_DIR = old_w
    top = v7.rel(v7.BOSS_TOP)
    for s in (-1, 1):
        c = v7.COL_C + v7.DIR * s * HOLE_OFF
        h = h.cut(v7.cyl(CLEAR_D / 2, v7.rel(-1), top + 1, c))
        h = h.cut(v7.cyl(CB_D / 2, v7.rel(CLAMP), top + 1, c))
    return h.clean()


def main():
    parts, direct, bare, report = v7.v1.make_tool(SRC)
    holes = [v7.np.array(p) for p in report["flange_hole_centers_mm"]]
    head = make_head_v5()
    assert head.isValid() and len(head.Solids()) == 1
    bracket = v7.make_bracket(holes)
    housing, keeper = v7.make_lamp_holder(), v7.make_keeper()
    adapter, hoses = v7.make_adapter(), v7.make_hoses()
    led, sink = v7.lamp_envelopes()
    syr_locked, syr_open = v7.syringe_v3(v7.ANG + math.pi / 2), v7.syringe_v3(v7.ANG)
    # Teacher's valve bolts (heads on the adapter plate): positions from v7, envelope d8 x 6 above the plate.
    bolt_heads = [v7.cyl(4.0, v7.Z_PLATE_TOP, v7.Z_PLATE_TOP + 6, v7.teacher_xy(x, y)) for x, y in v7.T_BOLTS]
    # M4x12 in the head: shank from the counterbore floor 12 mm down, head d7.6 x 4 above it.
    screws = []
    for s in (-1, 1):
        c = v7.COL_C + v7.DIR * s * HOLE_OFF
        screws.append(v7.cyl(2.0, v7.rel(CLAMP) - SCREW_L, v7.rel(CLAMP), c).fuse(
            v7.cyl(3.8, v7.rel(CLAMP), v7.rel(CLAMP) + 4.0, c)))
    others = {"Bracket_v3": bracket, "UV_lamp_holder_v3": housing, "UV_lamp_keeper": keeper,
              "Valve_adapter": adapter, "LED_envelope": led, "Heat_sink_envelope": sink,
              **{f"Valve_bolt_head_{i}": b for i, b in enumerate(bolt_heads)},
              **{n: s for n, s in hoses.items() if n != "Hose_valve_to_head"},
              **{n: s for n, s in parts.items() if n in ("Cup_metal_envelope", "Cup_rubber_envelope",
                                                          "Tip_envelope", "XIAO_camera")}}
    ov = v7.ov
    screw_bottom = v7.rel(CLAMP) - SCREW_L
    hole_bottom = v7.S_TOP - HOLE_DEPTH
    checks = {
        "date": "2026-12-05",
        "screw": "M4x12, self-tapping into Bracket_v3 column-top holes d4.0 x 6 (no inserts)",
        "clamp_mm": CLAMP, "engagement_mm": round(v7.S_TOP - screw_bottom, 2),
        "screw_tip_above_hole_bottom_mm": round(screw_bottom - hole_bottom, 2),
        "counterbore_depth_from_ear_top_mm": round(v7.BOSS_TOP - CLAMP, 2),
        "counterbore_wall_to_ear_side_mm": round(EAR_W / 2 - HOLE_OFF - CB_D / 2, 2),
        "between_counterbores_mm": round(2 * HOLE_OFF - CB_D, 2),
        "head_v5_overlaps_mm3": {n: round(ov(head, s), 3) for n, s in others.items()},
        "screws_vs_bracket_outside_holes_mm3": round(sum(ov(sc, bracket) for sc in screws), 3),
        "screws_vs_head_mm3": round(sum(ov(sc, head) for sc in screws), 3),
        "hose_valve_to_head_vs_head_mm3": round(ov(head, hoses["Hose_valve_to_head"]), 3),
        "camera_fov_overlap_mm3": round(ov(v7.fov_cone(), head), 3),
        "uv_direct_ray_overlap_mm3": round(ov(direct, head), 3),
        "syringe_open_seated_vs_head_mm3": round(ov(syr_open, head), 3),
        "syringe_locked_seated_vs_head_mm3": round(ov(syr_locked, head), 3),
        "syringe_locked_pull_down_1mm_catches_mm3": round(ov(syr_locked.translate((0, 0, -1.0)), head), 2),
        "syringe_open_pull_down_1mm_free_mm3": round(ov(syr_open.translate((0, 0, -1.0)), head), 3),
        "solid_pla_g": {"Head_v4": round(0.00124 * v7.make_head().Volume(), 1),
                        "Head_v5": round(0.00124 * head.Volume(), 1)},
        "not_checked": "teacher valve mount/clamp/valve bodies (Solenoid setup v4 STEP not on this PC); "
                       "bolt heads approximated as d8 x 6 cylinders",
    }
    (OUT / "step").mkdir(parents=True, exist_ok=True)
    (OUT / "stl").mkdir(parents=True, exist_ok=True)
    cq.exporters.export(head, str(OUT / "step/Head_v5.step"))
    # Print orientation as v7 Head_v4.stl: flipped 180 deg about X, tube boss on the bed.
    p = head.rotate((0, 0, 0), (1, 0, 0), 180)
    bb = p.BoundingBox()
    p = p.translate((200 - (bb.xmin + bb.xmax) / 2, 45 - (bb.ymin + bb.ymax) / 2, -bb.zmin))
    cq.exporters.export(p, str(OUT / "stl/Head_v5.stl"), tolerance=0.03, angularTolerance=0.1)
    (OUT / "geometry-v8.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
