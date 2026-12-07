"""Zarosian ancient dark-marble obelisk with floating rings (900x900x2440mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#302B3A')
GLOW_MAT = ('light', '#C864FF')
TRIM_MAT = ('brass', '#C99F42')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 900, 900, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 684, 684, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 540, 1680, 342), z=300, rz=45)
        cap = s3d.at(s3d.cone("floating_pyramidion", 342, 300, 0), z=2120, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *STONE_MAT)])
    with s3d.facets(16):
        orb = s3d.at(s3d.sphere("levitation_core", 140), z=2010)
        ring = s3d.at(s3d.torus("rune_halo", 460, 28), z=2080, rx=18)
        parts.extend([s3d.material(orb, *GLOW_MAT), s3d.material(ring, *GLOW_MAT)])
    return s3d.assembly("obelisk_zaros_ancient", *parts)
