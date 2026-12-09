"""Vintage steel-belted picnic ice chest with chrome corner guards and hinged lid."""
import sand3d as s3d

RED_ENAMEL = ("painted_metal", "#C82228")
CHROME = ("chrome", "#CFD8E0")
WHITE_LINER = ("plastic", "#F2F2EC")


def build():
    parts = []
    # Enamel steel body (580 x 380 x 340)
    body_outer = s3d.at(s3d.material(s3d.box("cooler_body", 580, 380, 340), *RED_ENAMEL), z=0)
    body_cav = s3d.at(s3d.box("cooler_cavity", 520, 320, 300), z=40)
    body = s3d.cut(body_outer, body_cav)
    parts.append(body)

    # Chrome corner guards (4 vertical corner posts)
    for i, (cx, cy) in enumerate(((-282, -182), (282, -182), (-282, 182), (282, 182))):
        guard = s3d.at(s3d.material(s3d.box(f"corner_guard_{i}", 16, 16, 340), *CHROME), x=cx, y=cy, z=0)
        parts.append(guard)

    # Side carry handles
    for i, sx in enumerate((-298, 298)):
        handle = s3d.at(s3d.material(s3d.box(f"side_handle_{i}", 16, 140, 24), *CHROME), x=sx, z=220)
        parts.append(handle)

    # Front chrome latch
    latch = s3d.at(s3d.material(s3d.box("front_latch", 48, 16, 64), *CHROME), y=-194, z=260)
    parts.append(latch)

    # Hinged lid (z=340..440)
    lid_outer = s3d.at(s3d.material(s3d.box("cooler_lid", 580, 380, 100), *RED_ENAMEL), z=340)
    lid_cav = s3d.at(s3d.box("lid_cavity", 520, 320, 70), z=330)
    lid = s3d.cut(lid_outer, lid_cav)
    lid_grp = s3d.group("cooler_lid_group", lid)
    parts.append(s3d.joint("cooler_lid_hinge", lid_grp, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("sd_ice_cooler_retro_belted_steel", *parts)
