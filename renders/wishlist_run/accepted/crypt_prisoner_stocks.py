"""Medieval wooden pillory stocks with split plank and three cutouts."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
STEEL = ("steel", "#383E46")


def build():
    parts = []
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 100, 100, 1160), *OAK), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 240, 580, 60), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbeam", 1280, 100, 100), *OAK), z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("brace", 100, 100, 1000), *OAK), y=220, z=0))
    plank = s3d.at(s3d.material(s3d.box("split_plank", 1080, 60, 120), *OAK), y=-80, z=900)
    cuts = [s3d.at(s3d.cylinder(f"cutout_{i}", 110, 100), x=x, y=-80, z=940) for i, x in enumerate((-360, 0, 360))]
    plank = s3d.cut(plank, *cuts)
    parts.append(plank)
    parts.append(s3d.at(s3d.material(s3d.box("hasp", 120, 20, 40), *STEEL), x=480, y=-115, z=940))
    return s3d.assembly("crypt_prisoner_stocks", *parts)
