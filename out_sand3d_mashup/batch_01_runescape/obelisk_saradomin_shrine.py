"""Saradomin white marble sanctuary obelisk with gold star (880x880x2380mm)."""
import sand3d as s3d

STONE_MAT = ('marble', '#E4E7EC')
GLOW_MAT = ('light', '#5A96FF')
TRIM_MAT = ('brass', '#E0BC4E')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 880, 880, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 668, 668, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 528, 1760, 316), z=300, rz=45)
        cap = s3d.at(s3d.cone("gilded_cap", 334, 320, 0), z=2060, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *GLOW_MAT)])
    collar = s3d.at(s3d.box("gold_collar", 334, 334, 54), z=2032)
    parts.append(s3d.material(collar, *TRIM_MAT))
    return s3d.assembly("obelisk_saradomin_shrine", *parts)
