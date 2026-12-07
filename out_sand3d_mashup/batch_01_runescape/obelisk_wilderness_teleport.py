"""Wilderness teleportation obelisk with glowing violet rune collar (920x920x2360mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#42404A')
GLOW_MAT = ('light', '#B34DFF')
TRIM_MAT = ('steel', '#2E2C34')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 920, 920, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 699, 699, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("obelisk_shaft", 552, 1600, 349), z=300, rz=45)
        cap = s3d.at(s3d.cone("floating_pyramidion", 349, 300, 0), z=2040, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *STONE_MAT)])
    with s3d.facets(16):
        orb = s3d.at(s3d.sphere("levitation_core", 140), z=1930)
        ring = s3d.at(s3d.torus("rune_halo", 460, 28), z=2000, rx=18)
        parts.extend([s3d.material(orb, *GLOW_MAT), s3d.material(ring, *GLOW_MAT)])
    return s3d.assembly("obelisk_wilderness_teleport", *parts)
