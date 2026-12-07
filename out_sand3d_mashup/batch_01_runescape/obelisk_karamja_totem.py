"""Karamja carved basalt jungle obelisk with jade inlays (840x840x2180mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#555852')
GLOW_MAT = ('light', '#3BE078')
TRIM_MAT = ('moss', '#486E3C')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 840, 840, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 638, 638, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 520, 1560, 319), z=300, rz=45)
        cap = s3d.at(s3d.cone("obelisk_cap", 319, 320, 0), z=1860, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *STONE_MAT)])
    for i, bz in enumerate((846, 1392)):
        band = s3d.at(s3d.box("rune_band_%d" % i, 369, 369, 64), z=bz)
        parts.append(s3d.material(band, *GLOW_MAT))
    return s3d.assembly("obelisk_karamja_totem", *parts)
