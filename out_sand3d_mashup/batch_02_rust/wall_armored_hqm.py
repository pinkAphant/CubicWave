"""Heavy HQM armored base wall with bolted steel plates and flange studs 2600x300x2600 mm."""
import sand3d as s3d

ARMOR = ("steel", "#383D43")
PLATE = ("brushed_steel", "#5C646C")
BOLT = ("chrome", "#B2BAC2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("armor_core", 2600, 240, 2600), *ARMOR), z=0))
    for px in (-620, 620):
        for pz in (120, 1340):
            parts.append(s3d.at(s3d.material(s3d.box(f"plate_{px}_{pz}", 1160, 300, 1120), *PLATE), x=px, z=pz))
    for bx in (-1120, 0, 1120):
        for bz in (240, 1300, 2360):
            parts.append(s3d.at(s3d.material(s3d.box(f"bolt_{bx}_{bz}", 70, 324, 70), *BOLT), x=bx, z=bz))
    return s3d.assembly("wall_armored_hqm", *parts)
