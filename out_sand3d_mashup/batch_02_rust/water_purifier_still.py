"""Saltwater purifier boiler drum over stone campfire hearth 1080x1080x1560 mm."""
import sand3d as s3d

STONE = ("rock", "#6C6A66")
BOILER = ("painted_metal", "#58646C")
COIL = ("copper", "#BC7642")
FIRE = ("light", "#FF641C")
JUG = ("plastic", "#C4CFD4")


def build():
    parts = []
    with s3d.facets(10):
        for ang in range(0, 360, 45):
            parts.append(s3d.at(s3d.material(s3d.box(f"stone_{ang}", 180, 140, 160), *STONE), y=-320, z=0, rz=ang))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fire_coals", 480, 90), *FIRE), z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_drum", 560, 740), *BOILER), z=240))
        parts.append(s3d.at(s3d.material(s3d.cone("still_cap", 560, 260, d2=140), *BOILER), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("catch_jug", 280, 420), *JUG), x=440, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("condenser_pipe", 520, 46, 46), *COIL), x=220, z=1240, ry=24))
    parts.append(s3d.at(s3d.material(s3d.box("drip_pipe", 46, 46, 720), *COIL), x=440, z=420))
    return s3d.assembly("water_purifier_still", *parts)
