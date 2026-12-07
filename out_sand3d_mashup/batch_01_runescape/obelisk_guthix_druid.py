"""Guthixian druid mossy stone monolith with emerald heart (860x860x2160mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#61685C')
GLOW_MAT = ('light', '#4CE86A')
TRIM_MAT = ('moss', '#4A753D')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 860, 860, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 653, 653, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(8):
        shaft = s3d.at(s3d.cone("oct_shaft", 498, 1540, 309), z=300)
        cap = s3d.at(s3d.cone("oct_cap", 326, 320, 0), z=1840)
        heart = s3d.at(s3d.sphere("obelisk_heart", 190), y=-160, z=1070)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *TRIM_MAT), s3d.material(heart, *GLOW_MAT)])
    return s3d.assembly("obelisk_guthix_druid", *parts)
