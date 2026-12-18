"""Metal automotive first-aid kit with hinged lid and twin clasps."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE8E0")
RED = ("painted_metal", "#C82824")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("tin_body", 252, 202, 76), *CREAM), z=0)
    parts.append(body)
    lid = s3d.at(s3d.material(s3d.box("tin_lid", 260, 210, 14), *CREAM), z=76)
    cross_v = s3d.at(s3d.material(s3d.box("cross_vertical", 22, 68, 10), *RED), z=85)
    cross_h = s3d.at(s3d.material(s3d.box("cross_horizontal", 68, 22, 10), *RED), z=85)
    lid_group = s3d.group("first_aid_lid_group", lid, cross_v, cross_h)
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 105))
    parts.append(lid_group)
    for i, x in enumerate((-82, 82)):
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 22, 12, 32), *CHROME), x=x, y=-104, z=60))
    return s3d.assembly("longdrive_first_aid_road_box", *parts)
