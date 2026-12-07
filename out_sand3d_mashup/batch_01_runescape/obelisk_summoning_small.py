"""Taverley small summoning obelisk with cyan spirit crystal (760x760x1880mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#70747C')
GLOW_MAT = ('light', '#54E0FF')
TRIM_MAT = ('brass', '#D1A948')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 760, 760, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 577, 577, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 471, 1260, 288), z=300, rz=45)
        cap = s3d.at(s3d.cone("obelisk_cap", 288, 320, 0), z=1560, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *STONE_MAT)])
    for i, bz in enumerate((741, 1182)):
        band = s3d.at(s3d.box("rune_band_%d" % i, 334, 334, 64), z=bz)
        parts.append(s3d.material(band, *GLOW_MAT))
    return s3d.assembly("obelisk_summoning_small", *parts)
