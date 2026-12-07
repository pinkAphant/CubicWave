"""Blunt-faceted low-poly songbird caught mid-hop, half-flicked wings at z=0 (180x210x145mm)."""
import sand3d as s3d

BLUE = ("fabric", "#6E7E96")
CREAM = ("fabric", "#EDE2C8")
BEAK = ("glossy_plastic", "#E0B040")
LEG = ("plastic", "#C08A50")
EYE = ("glossy_plastic", "#141414")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"braced_foot_{sx}", 32, 44, 10), *LEG), x=sx * 30, y=30, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 13, 55), *LEG), x=sx * 30, y=28, z=4))
            parts.append(s3d.at(s3d.material(s3d.wedge(f"flared_wing_{sx}", 50, 70, 9), *BLUE), x=sx * 48, y=-5, z=78, rz=sx * 40))
            parts.append(s3d.at(s3d.material(s3d.box(f"bead_eye_{sx}", 9, 9, 9), *EYE), x=sx * 16, y=63, z=120))
        body = s3d.at(s3d.material(s3d.cylinder("pitched_torso", 104, 95), *BLUE), y=-5, z=50)
        belly = s3d.at(s3d.material(s3d.box("cream_belly", 60, 16, 55), *CREAM), y=42, z=75)
        head = s3d.at(s3d.material(s3d.cylinder("alert_head", 62, 48), *BLUE), x=-24, y=35, z=114, ry=90)
        beak = s3d.at(s3d.material(s3d.wedge("sharp_beak", 12, 12, 38), *BEAK), y=58, z=118, rx=-90)
        tail = s3d.at(s3d.material(s3d.box("cocked_tail", 50, 68, 9), *BLUE), y=-81, z=105, rx=35)
    parts += [body, belly, head, beak, tail]
    return s3d.assembly("wild_songbird_hopping", *parts)
