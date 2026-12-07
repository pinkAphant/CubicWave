"""Low stacked quarry-stone chest-high cover wall with flat firing top 2100x680x1140 mm."""
import sand3d as s3d

STONE = ("rock", "#747370")
DARK = ("rock", "#5A5956")
CAP = ("concrete", "#888680")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("stone_base", 2100, 680, 260), *DARK), z=0))
    for row in range(3):
        rz = 260 + row * 260
        for bx in (-760, -260, 260, 760):
            parts.append(s3d.at(s3d.material(s3d.box(f"rock_{row}_{bx}", 480, 620, 248), *(STONE if (row+bx)%3 else DARK)), x=bx, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("top_slab", 2120, 700, 100), *CAP), z=1040))
    return s3d.assembly("barricade_stone_low", *parts)
