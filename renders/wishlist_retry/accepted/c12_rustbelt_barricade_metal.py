"""Flaking oxide and galvanized spiked metal defensive barricade."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
STEEL = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#363B40")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 40), *DARK), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}", 80, 80, 1150), *OXIDE), x=sx * 780, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_0", 1800, 90, 90), *STEEL), z=650))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_1", 1800, 90, 90), *OXIDE), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_2", 1800, 90, 90), *STEEL), z=1150))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"spike_{sx}", 60, 60, 220), *STEEL), x=sx * 650, z=1240))
    return s3d.assembly("c12_rustbelt_barricade_metal", *parts)
