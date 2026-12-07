"""Zamorak jagged crimson-veined obsidian spire obelisk (900x900x2340mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#33292C')
GLOW_MAT = ('light', '#FF3344')
TRIM_MAT = ('steel', '#4A3236')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 900, 900, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 684, 684, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(8):
        shaft = s3d.at(s3d.cone("oct_shaft", 522, 1720, 324), z=300)
        cap = s3d.at(s3d.cone("oct_cap", 342, 320, 0), z=2020)
        heart = s3d.at(s3d.sphere("obelisk_heart", 190), y=-160, z=1160)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *TRIM_MAT), s3d.material(heart, *GLOW_MAT)])
    return s3d.assembly("obelisk_zamorak_chaos", *parts)
