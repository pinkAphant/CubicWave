"""Cozy heather-grey fabric rocker recliner with birch skids, backrest, and footrest."""
import sand3d as s3d

BIRCH = ("birch", "#C8A97E")
STEEL = ("steel", "#464B52")
FABRIC = ("fabric", "#8A8E91")
BACK_FABRIC = ("fabric", "#969A9D")

W, D, H = 880, 920, 1000


def build():
    parts = []
    # Twin curved birch rocker skids on steel crossbars (z=0..100)
    for side, sx in (("left", -360), ("right", 360)):
        skid = s3d.at(s3d.material(s3d.box(f"birch_rocker_skid_{side}", 44, 920, 42), *BIRCH), x=sx, y=20, z=0)
        post_f = s3d.at(s3d.material(s3d.box(f"skid_riser_f_{side}", 36, 48, 68), *STEEL), x=sx, y=-240, z=40)
        post_b = s3d.at(s3d.material(s3d.box(f"skid_riser_b_{side}", 36, 48, 68), *STEEL), x=sx, y=240, z=40)
        parts.extend([skid, post_f, post_b])

    cross_f = s3d.at(s3d.material(s3d.box("steel_crossbar_front", 712, 40, 28), *STEEL), x=0, y=-240, z=68)
    cross_b = s3d.at(s3d.material(s3d.box("steel_crossbar_back", 712, 40, 28), *STEEL), x=0, y=240, z=68)
    parts.extend([cross_f, cross_b])

    # Upholstered seat base & sloped rounded arms (880 x 840 x 560 at z=100, seat top z=450)
    seat_base = s3d.at(s3d.material(s3d.box("upholstered_seat_base", 860, 760, 350), *FABRIC), x=0, y=40, z=100)
    arm_l = s3d.at(s3d.material(s3d.box("recliner_arm_left", 140, 820, 220), *FABRIC), x=-370, y=20, z=440)
    arm_r = s3d.at(s3d.material(s3d.box("recliner_arm_right", 140, 820, 220), *FABRIC), x=370, y=20, z=440)
    parts.extend([seat_base, arm_l, arm_r])

    # Separate winged lumbar backrest (640 x 200 x 580 at z=420..1000) hinged via `recline_back`
    back_main = s3d.at(s3d.material(s3d.box("lumbar_backrest", 600, 180, 580), *BACK_FABRIC), x=0, y=350, z=420)
    wing_l = s3d.at(s3d.material(s3d.box("backrest_wing_left", 60, 140, 340), *BACK_FABRIC), x=-290, y=310, z=640)
    wing_r = s3d.at(s3d.material(s3d.box("backrest_wing_right", 60, 140, 340), *BACK_FABRIC), x=290, y=310, z=640)
    back_grp = s3d.group("recliner_backrest_group", back_main, wing_l, wing_r)
    parts.append(s3d.joint("recline_back", back_grp, on=s3d.bbox(seat_base, "+Y+Z"), kind="revolute", axis="X", range=(0, 35)))

    # Separate front folding footrest board (580 x 70 x 300) hinged via `footrest_hinge`
    footrest = s3d.at(s3d.material(s3d.box("folding_footrest_board", 580, 70, 300), *FABRIC), x=0, y=-385, z=100)
    parts.append(s3d.joint("footrest_hinge", footrest, on=s3d.bbox(seat_base, "-Y"), kind="revolute", axis="-X", range=(0, 80)))

    return s3d.assembly("recliner_fabric_rocker", *parts)
