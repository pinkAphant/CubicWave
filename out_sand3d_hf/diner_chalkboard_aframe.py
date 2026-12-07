"""Hinged sidewalk cafe pine-framed A-frame menu chalkboard with revolute aframe_hinge."""
import sand3d as s3d

PINE = ("pine", "#B8844A")
SLATE = ("painted_metal", "#24282C")
BRASS = ("brass", "#D8A84E")


def make_leaf(prefix, y_center, y_rail_top, y_rail_bot, tilt_rx, w_trim=0):
    parts = []
    sx = 285 - w_trim // 2
    iw = 520 - w_trim
    st_l = s3d.at(s3d.material(s3d.box(f"{prefix}_stile_l", 50, 32, 1104), *PINE), x=-sx, y=y_center, z=0, rx=tilt_rx)
    st_r = s3d.at(s3d.material(s3d.box(f"{prefix}_stile_r", 50, 32, 1104), *PINE), x=sx, y=y_center, z=0, rx=tilt_rx)
    rail_b = s3d.at(s3d.material(s3d.box(f"{prefix}_rail_b", iw, 32, 80), *PINE), y=y_rail_bot, z=80, rx=tilt_rx)
    rail_t = s3d.at(s3d.material(s3d.box(f"{prefix}_rail_t", iw, 32, 80), *PINE), y=y_rail_top, z=980, rx=tilt_rx)
    slate = s3d.at(s3d.material(s3d.box(f"{prefix}_slate", iw + 16, 16, 840), *SLATE), y=y_center + (20 if tilt_rx < 0 else -20), z=150, rx=tilt_rx)
    parts.extend([st_l, st_r, rail_b, rail_t, slate])
    return parts, rail_t


def build():
    # rx=-14 shifts y by +134 mm, so y_center=-254 puts front leaf at y=-270..+28
    front_parts, front_top = make_leaf("front", -254, -20, -240, -14, w_trim=0)
    back_parts, _ = make_leaf("back", 254, 20, 240, 14, w_trim=8)

    # Top brass hinge plates bridging front and back top rails
    hinge_l = s3d.at(s3d.material(s3d.box("brass_hinge_l", 36, 56, 24), *BRASS), x=-180, y=0, z=1044)
    hinge_r = s3d.at(s3d.material(s3d.box("brass_hinge_r", 36, 56, 24), *BRASS), x=180, y=0, z=1044)

    back_group = s3d.group("back_leaf", *back_parts)
    joint = s3d.joint("aframe_hinge", back_group, on=s3d.bbox(front_top, "+Z"), kind="revolute", axis="X", range=(0, 35))

    return s3d.assembly("diner_chalkboard_aframe", *front_parts, hinge_l, hinge_r, joint)
