"""Fremennik standing rune stone with weathered Norse ring (820x640x2120mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#696E75')
GLOW_MAT = ('light', '#75B8FF')
TRIM_MAT = ('rock', '#51565E')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 820, 640, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 623, 486, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    slab = s3d.at(s3d.chamfer(s3d.box("rune_slab", 520, 240, 1500), 28), z=300)
    crown = s3d.at(s3d.wedge("slab_crown", 520, 240, 260), z=1800)
    parts.extend([s3d.material(slab, *STONE_MAT), s3d.material(crown, *STONE_MAT)])
    with s3d.facets(16):
        ring = s3d.at(s3d.torus("norse_rune_ring", 280, 26), y=-124, z=1050, rx=90)
        bar = s3d.at(s3d.box("norse_rune_bar", 36, 26, 460), y=-124, z=820)
        parts.extend([s3d.material(ring, *GLOW_MAT), s3d.material(bar, *GLOW_MAT)])
    return s3d.assembly("obelisk_fremennik_rune", *parts)
