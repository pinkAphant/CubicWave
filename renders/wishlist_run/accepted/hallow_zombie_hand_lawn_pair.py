"""Pair of decayed zombie arms clawing out of turf mounds (380x220x360 mm)."""
import sand3d as s3d

SOIL = ("oak", "#4A2C1A")
SKIN = ("plastic", "#65A30D")
CUFF = ("fabric", "#3B3B3B")


def build():
    parts = []
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            cx = sx * 105
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"turf_mound_{i}", 170, 40), *SOIL), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"forearm_{i}", 56, 220), *SKIN), x=cx, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tattered_cuff_{i}", 68, 36), *CUFF), x=cx, z=110))
            parts.append(s3d.at(s3d.material(s3d.box(f"palm_{i}", 76, 34, 70), *SKIN), x=cx, z=260))
            for j in range(4):
                fx = cx - 27 + j * 18
                parts.append(s3d.at(s3d.material(s3d.box(f"finger_{i}_{j}", 12, 14, 46), *SKIN), x=fx, y=-4, z=314))
    return s3d.assembly("hallow_zombie_hand_lawn_pair", *parts)
