"""Retro picnic cooler chest in watermelon-rind green painted metal with carved ice cavity, chrome latches, and hinged crimson lid."""
import sand3d as s3d

RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("painted_metal", "#E83B4E")
CHROME = ("chrome", "#C8CFD6")
RUBBER = ("rubber", "#2A2D30")

BODY_W = 580
BODY_D = 360
BODY_H = 340
WALL_T = 30
FOOT_H = 20
LID_H = 50


def build():
    parts = []
    for i, (fx, fy) in enumerate([(-240, -130), (240, -130), (-240, 130), (240, 130)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooler_foot_{i}", 44, 44, FOOT_H), *RUBBER), x=fx, y=fy, z=0))

    outer = s3d.at(s3d.material(s3d.box("cooler_body_outer", BODY_W, BODY_D, BODY_H), *RIND_DARK), z=FOOT_H)
    cavity = s3d.at(s3d.box("cooler_ice_cavity", BODY_W - 2 * WALL_T, BODY_D - 2 * WALL_T, BODY_H - WALL_T), z=FOOT_H + WALL_T)
    body = s3d.cut(outer, cavity)
    parts.append(body)

    for i, sx in enumerate([-180, 0, 180]):
        stripe_h = BODY_H - 110 if i == 1 else BODY_H - 40
        parts.append(s3d.at(s3d.material(s3d.box(f"rind_stripe_front_{i}", 64, 12, stripe_h), *RIND_LIGHT), x=sx, y=-(BODY_D // 2 + 6), z=FOOT_H + 20))
        parts.append(s3d.at(s3d.material(s3d.box(f"rind_stripe_back_{i}", 64, 12, BODY_H - 40), *RIND_LIGHT), x=sx, y=(BODY_D // 2 + 6), z=FOOT_H + 20))

    latch = s3d.at(s3d.material(s3d.box("front_chrome_latch", 64, 18, 52), *CHROME), y=-(BODY_D // 2 + 9), z=FOOT_H + BODY_H - 64)
    parts.append(latch)

    for side, sx in [("left", -(BODY_W // 2 + 14)), ("right", BODY_W // 2 + 14)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"side_handle_{side}", 28, 120, 26), *CHROME), x=sx, y=0, z=FOOT_H + BODY_H - 90))

    lid_base = s3d.at(s3d.material(s3d.box("lid_crimson_shell", BODY_W + 16, BODY_D + 16, LID_H), *FLESH_RED), z=FOOT_H + BODY_H)
    lid_cap = s3d.at(s3d.material(s3d.box("lid_rind_cap", BODY_W - 12, BODY_D - 12, 22), *RIND_DARK), z=FOOT_H + BODY_H + LID_H)
    lid_handle = s3d.at(s3d.material(s3d.box("lid_top_handle", 160, 32, 24), *CHROME), y=-90, z=FOOT_H + BODY_H + LID_H + 22)
    lid_group = s3d.group("cooler_lid_group", lid_base, lid_cap, lid_handle)
    s3d.joint("cooler_lid_hinge", lid_group, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_group)

    return s3d.assembly("wml_cooler_chest", *parts)
