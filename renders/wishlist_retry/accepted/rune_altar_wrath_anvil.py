"""Volcanic Wrath rune altar with spiked steel collar and glowing rune slab."""
import sand3d as s3d

ROCK_MAT = ('rock', '#2C2224')
STEEL_MAT = ('steel', '#383234')
RUNE_MAT = ('light', '#FF4418')


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.cone("wrath_platform", 1360, 220, 1240), z=0)
        collar = s3d.at(s3d.cylinder("wrath_collar", 760, 180), z=220)
        slab = s3d.at(s3d.chamfer(s3d.box("wrath_rune_slab", 420, 260, 1090), 30), z=400)
        parts.extend([s3d.material(base, *ROCK_MAT), s3d.material(collar, *STEEL_MAT), s3d.material(slab, *RUNE_MAT)])
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            spike = s3d.at(s3d.cone(f"wrath_spike_{i}", 150, 420, 20), x=sx * 250, y=sy * 250, z=400)
            parts.append(s3d.material(spike, *STEEL_MAT))
    return s3d.assembly("rune_altar_wrath_anvil", *parts)
