"""Coursed stone block base wall with mortar joints and capstone sill 2600x280x2600 mm."""
import sand3d as s3d

STONE = ("rock", "#767572")
DARK = ("rock", "#5C5B58")
CAP = ("concrete", "#8C8A84")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 2600, 320, 180), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stone_core", 2560, 260, 2280), *STONE), z=180))
    for row, rz in enumerate(range(220, 2320, 420)):
        off = 160 if row % 2 else 0
        for bx in range(-1000, 1001, 500):
            parts.append(s3d.at(s3d.material(s3d.box(f"blk_{row}_{bx}", 440, 296, 360), *(DARK if (row+bx)%3==0 else STONE)), x=bx + off//2, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("capstone", 2620, 320, 140), *CAP), z=2460))
    return s3d.assembly("wall_stone_block", *parts)
