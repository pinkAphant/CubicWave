"""Modular `steel` (#2a2e34) disco dancefloor tile seated at z=0 with `glass` (#d8eef4) top plate and `light` (#48e8ff) grid cells."""
import sand3d as s3d

STEEL = ("steel", "#2a2e34")
GLASS = ("glass", "#d8eef4")
LIGHT = ("light", "#48e8ff")


def build():
    parts = []
    # 600 x 600 x 64 mm tile: 12 mm steel base, 40 mm glass top, 12 mm light cells
    parts.append(s3d.material(s3d.box("tile_base", 600, 600, 12), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("tile_glass", 580, 580, 40), *GLASS), z=12))
    for i, (cx, cy) in enumerate(((-150, -150), (150, -150), (-150, 150), (150, 150))):
        parts.append(s3d.at(s3d.material(s3d.box(f"tile_cell_{i}", 120, 120, 12), *LIGHT), x=cx, y=cy, z=52))
    return s3d.assembly("fx_dancefloor_tile_led", *parts)
