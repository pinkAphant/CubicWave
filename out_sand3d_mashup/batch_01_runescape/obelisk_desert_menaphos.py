"""Menaphos sandstone sun obelisk with gilded pyramidion cap (880x880x2420mm)."""
import sand3d as s3d

STONE_MAT = ('sand', '#C9A874')
GLOW_MAT = ('brass', '#E8C14C')
TRIM_MAT = ('rock', '#9C7E52')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 880, 880, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 668, 668, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 528, 1800, 316), z=300, rz=45)
        cap = s3d.at(s3d.cone("gilded_cap", 334, 320, 0), z=2100, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *GLOW_MAT)])
    collar = s3d.at(s3d.box("gold_collar", 334, 334, 54), z=2072)
    parts.append(s3d.material(collar, *TRIM_MAT))
    return s3d.assembly("obelisk_desert_menaphos", *parts)
