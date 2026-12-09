"""Runite Ore Mining Boulder 1040x960x880 mm seated at z=0: faceted dark rock quarry boulder studded with protruding cyan-teal metallic ore veins."""
import sand3d as s3d

ROCK = ("rock", "#4E545C")
ORE = ("painted_metal", "#38A8B8")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("boulder_base", 1040, 520, d2=760), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("boulder_peak", 760, 360, d2=120), *ROCK), z=520))
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate((
        (-240, -220, 260, 150, 18, -22),
        (220, -200, 320, 140, 14, 24),
        (0, 240, 380, 160, -20, 10),
        (-180, 120, 520, 130, 10, -18),
        (160, 80, 560, 120, -12, 16),
        (0, -140, 640, 110, 8, -8),
    )):
        parts.append(s3d.at(s3d.material(s3d.box(f"ore_vein_{i}", s, s, int(s * 1.4)), *ORE), x=ox, y=oy, z=oz, rx=rx, ry=ry))
    return s3d.assembly("crystal_node_runite_boulder", *parts)
