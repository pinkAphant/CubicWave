"""Rust C12 forest skin garage door seated at z=0: olive drab and dark oak sectional roll-up garage door with horizontal ribs and side tracks."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#7A8088")


def build():
    parts = []
    # Side track rails (180 x 120 x 2400)
    for sx in (-1010, 1010):
        parts.append(s3d.at(s3d.material(s3d.box(f"track_rail_{sx}", 180, 120, 2400), *STEEL), x=sx, y=0, z=0))

    # Sectional garage door panels (1840 x 60 x 2280)
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 1840, 60, 2280), *OLIVE), x=0, y=0, z=0))

    # Horizontal ribs (1840 x 24 x 40)
    for rz in (240, 640, 1040, 1440, 1840):
        parts.append(s3d.at(s3d.material(s3d.box(f"door_rib_{rz}", 1840, 24, 40), *OAK), x=0, y=-42, z=rz))

    # Top weather hood (1840 x 120 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("top_hood", 1840, 120, 120), *OAK), x=0, y=-30, z=2280))

    return s3d.assembly("c12_forest_garage_door", *parts)
