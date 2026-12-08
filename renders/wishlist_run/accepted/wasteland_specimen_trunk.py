"""Riveted stainless-steel field specimen trunk with hinged lid."""
import sand3d as s3d

STEEL = ("brushed_steel", "#969CA2")
BRASS = ("brass", "#C49A42")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    # Four corner feet at z=0
    for i, (fx, fy) in enumerate(((-390, -210), (390, -210), (-390, 210), (390, 210))):
        parts.append(s3d.at(s3d.material(s3d.box(f"trunk_foot_{i}", 60, 60, 40), *DARK), x=fx, y=fy, z=0))

    # Hollowed brushed_steel trunk body (z=40..400)
    body_outer = s3d.at(s3d.material(s3d.box("trunk_body", 880, 520, 360), *STEEL), z=40)
    body_cav = s3d.at(s3d.box("trunk_cavity", 820, 460, 320), z=80)
    parts.append(s3d.cut(body_outer, body_cav))

    # Brass corner gussets (4 vertical corner straps)
    for i, (gx, gy) in enumerate(((-428, -248), (428, -248), (-428, 248), (428, 248))):
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_gusset_{i}", 24, 24, 360), *BRASS), x=gx, y=gy, z=40))

    # Side spring handles
    with s3d.facets(8):
        for i, hx in enumerate((-450, 450)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"side_handle_{i}", 24, 160), *BRASS), x=hx, y=-80, z=220, rx=-90))

    # Hinged lid on trunk_lid_hinge (z=400..480)
    lid_plate = s3d.at(s3d.material(s3d.box("trunk_lid_plate", 880, 520, 50), *STEEL), z=400)
    lid_rim = s3d.at(s3d.material(s3d.box("trunk_lid_rim", 840, 480, 30), *BRASS), z=450)
    lid_grp = s3d.group("trunk_lid_group", lid_plate, lid_rim)
    parts.append(s3d.joint("trunk_lid_hinge", lid_grp, on=s3d.bbox(body_outer, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("wasteland_specimen_trunk", *parts)
