"""longdrive_first_aid_road_box — 260x210x95 mm hinged tin first-aid kit.

painted_metal (#eae8e0) tin box with a hinged lid carrying an embossed
painted_metal (#c82824) cross badge and twin chrome clasps.
"""
import sand3d as s3d

W, D, H = 260, 210, 95
TIN = ("painted_metal", "#eae8e0")
RED = ("painted_metal", "#c82824")
CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("tin_body", W, D, 62), *TIN), z=0)
    parts.append(body)

    lid = s3d.at(s3d.material(s3d.box("tin_lid", W, D, 20), *TIN), z=62)
    badge_v = s3d.at(s3d.material(s3d.box("cross_badge_v", 24, 90, 10), *RED), z=82)
    badge_h = s3d.at(s3d.material(s3d.box("cross_badge_h", 90, 24, 10), *RED), z=82)
    lid_grp = s3d.group("lid_hinge_group", lid, badge_v, badge_h)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 100))
    parts.append(lid_grp)

    for i, sx in enumerate((-1, 1)):
        clasp = s3d.at(s3d.material(s3d.box(f"clasp_{i}", 22, 12, 34), *CHROME),
                       x=sx * (W // 2 - 40), y=-D // 2 + 6, z=48)
        parts.append(clasp)
    return s3d.assembly("longdrive_first_aid_road_box", *parts)
